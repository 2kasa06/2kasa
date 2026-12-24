#!/usr/bin/env python3
"""塗り込まれた「透過チェック柄」の背景を消して透過PNGにする。

ChatGPT が書き出したシートには、透過を表す市松模様がそのまま画素として
焼き込まれているものがある。格子は一定ではなく(1枚の中で一辺が 5.2〜5.6px
の間で揺れる)、マス目ごとに色ムラもあるため、直交復調で模様の位相を追い、
「周囲に対して市松の交替を保っているか」で背景かどうかを判定する。

使い方:
    python3 scripts/remove_checker_bg.py <入力画像> <出力画像> [<マスク画像>]
"""

import sys
import numpy as np
from PIL import Image

sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
from split_line_stamps import label_components

GRAY_TOL = 16      # RGBの幅がこれ以下なら無彩色(市松の色)とみなす
TINT_TOL = 60      # 隣の絵の色がかぶった市松として許すRGBの幅
MIN_BRIGHT = 120   # 市松の2色はどちらも明るい
DEMOD_SIGMA = 4.0  # 市松の位相を追うときの窓の広さ
EDGE_FRAC = 0.30   # マスの境目に近い画素は判定に使わない
BAND = (0.45, 1.9) # 隣のマスとの差として許す範囲(白と灰の差に対する比)
SAME_TOL = 0.35    # 同じ色のマスとの差として許す範囲(同上)
NEED = 0.45        # 周囲のうち何割が一致すれば背景とみなすか
LEVEL_TOL = 0.40   # その場所の背景色とのずれとして許す範囲(同上)
FILL_SIGMA = 1.2   # 判定できない画素を周囲から埋めるときの半径
MIN_BLOB = 300     # これ以下の孤立した点は消す
MIN_HOLE = 24      # これ以下の穴は埋める
PASSES = 3         # 絵を除いて測り直す回数
SQUARE = [6.0]     # 市松の一辺(px)。実測した値をここに入れてから使う


def box(a, r):
    pad = np.pad(a, ((r + 1, r), (0, 0)), mode='constant')
    c = np.cumsum(pad, axis=0)
    out = (c[2 * r + 1:] - c[:-(2 * r + 1)]) / (2 * r + 1)
    pad = np.pad(out, ((0, 0), (r + 1, r)), mode='constant')
    c = np.cumsum(pad, axis=1)
    return (c[:, 2 * r + 1:] - c[:, :-(2 * r + 1)]) / (2 * r + 1)


def blur(a, sigma):
    r = max(1, int(round(sigma * 1.4)))
    out = a.astype(complex) if np.iscomplexobj(a) else a.astype(float)
    for _ in range(3):
        out = box(out, r)
    return out


def blur_nc(a, sigma):
    """画像の外を作り出さず、ある画素だけで平均する。"""
    return blur(a, sigma) / blur(np.ones(a.shape[:2]), sigma)


def square_size(g, cand):
    """背景が大半を占めるタイルで測った、市松の一辺(px)の中央値。"""
    out = []
    h, w = g.shape
    for y0 in range(0, max(1, h - 96), 96):
        for x0 in range(0, max(1, w - 96), 96):
            cp = cand[y0:y0 + 96, x0:x0 + 96]
            if cp.mean() < 0.85:
                continue
            gp = g[y0:y0 + 96, x0:x0 + 96]
            ys, xs = np.nonzero(cp)
            v = gp[ys, xs] - gp[ys, xs].mean()
            best = None
            for s in np.arange(4.0, 9.0, 0.01):
                sc = (abs(np.sum(v * np.exp(-1j * np.pi * (xs + ys) / s)))
                      + abs(np.sum(v * np.exp(-1j * np.pi * (xs - ys) / s))))
                if best is None or sc > best[0]:
                    best = (sc, s)
            out.append(best[1])
    if not out:
        raise SystemExit('背景が大半のタイルが見つかりませんでした')
    return float(np.median(out))


def checker_field(g, s):
    h, w = g.shape
    yy, xx = np.mgrid[0:h, 0:w]
    u = np.pi * (xx + yy) / s
    v = np.pi * (xx - yy) / s
    gc = g - g.mean()
    a = blur_nc(gc * np.exp(-1j * u), DEMOD_SIGMA)
    b = blur_nc(gc * np.exp(-1j * v), DEMOD_SIGMA)
    f = 2 * (a * np.exp(1j * u) + b * np.exp(1j * v)).real
    return f, 2 * (np.abs(a) + np.abs(b))


def shift(a, dy, dx, fill):
    out = np.full_like(a, fill)
    ys = slice(max(0, dy), a.shape[0] + min(0, dy))
    yd = slice(max(0, -dy), a.shape[0] + min(0, -dy))
    xs = slice(max(0, dx), a.shape[1] + min(0, dx))
    xd = slice(max(0, -dx), a.shape[1] + min(0, -dx))
    out[yd, xd] = a[ys, xs]
    return out


def offsets(s):
    r = int(round(s * 1.3))
    out = []
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            d = (dx * dx + dy * dy) ** 0.5
            if s * 0.6 <= d <= s * 1.35:
                out.append((dy, dx))
    return out


def alternation(g, white_sq, target, usable, delta):
    """周囲のマスに対して市松の交替を保っている画素(=手つかずの背景)を拾う。

    比べる相手(usable)から絵と判定済みの画素を外して呼び直すと、絵のきわや
    絵と絵の隙間でも背景どうしだけを見比べられる。判定する側(target)は毎回
    元のままにして、前の回で絵と見なした画素も拾い直せるようにしておく。
    """
    sign = np.where(white_sq, 1.0, -1.0)
    opp_ok = np.zeros(g.shape)
    opp_n = np.zeros(g.shape)
    same_ok = np.zeros(g.shape)
    same_n = np.zeros(g.shape)
    for dy, dx in offsets(SQUARE[0]):
        gn = shift(g, dy, dx, np.nan)
        wn = shift(white_sq, dy, dx, False)
        use = shift(usable, dy, dx, False) & ~np.isnan(gn)
        d = (g - gn) * sign
        opp = use & (wn != white_sq)
        sam = use & (wn == white_sq)
        opp_n += opp
        same_n += sam
        opp_ok += opp & (d >= BAND[0] * delta) & (d <= BAND[1] * delta)
        same_ok += sam & (np.abs(g - gn) <= SAME_TOL * delta)
    return (target & (opp_n > 1) & (opp_ok >= NEED * opp_n)
            & (same_n > 1) & (same_ok >= NEED * same_n))


def level(g, w, fallback):
    """w の画素だけで測った g の局所平均。乏しい場所は広い窓で補う。"""
    f = w.astype(float)
    out = np.full(g.shape, float(fallback))
    for sigma in (24.0, 6.0):
        num, den = blur(g * f, sigma), blur(f, sigma)
        out = np.where(den > 0.02, num / np.maximum(den, 1e-9), out)
    return out


def despeckle(mask, limit):
    """limit 画素以下の連結成分を落とす。"""
    labels = label_components(mask)
    if labels.max() == 0:
        return mask
    counts = np.bincount(labels.ravel())
    keep = counts > limit
    keep[0] = False
    return keep[labels]


def run(path, out, debug=None):
    im = Image.open(path).convert('RGB')
    raw = np.array(im)
    rgb = raw.astype(float)
    g = rgb.mean(2)
    spread = rgb.max(2) - rgb.min(2)
    cand = (spread <= GRAY_TOL) & (g > MIN_BRIGHT)
    # 隣の絵の色が市松にかぶっていることがあるので、判定の対象は
    # 無彩色に限らず「明るくて色の偏りが強すぎない画素」まで広げる
    plausible = (spread <= TINT_TOL) & (g > MIN_BRIGHT)

    s = SQUARE[0] = square_size(g, cand)
    recon, amp = checker_field(g, s)
    pos = recon > 0
    white_sq = pos if g[cand & pos].mean() > g[cand & ~pos].mean() else ~pos
    solid = np.abs(recon) >= EDGE_FRAC * np.maximum(amp, 1e-6)
    delta = (np.median(g[cand & solid & white_sq])
             - np.median(g[cand & solid & ~white_sq]))
    print('%-44s 一辺=%.2fpx  白と灰の差=%.0f' % (path.split('/')[-1], s, delta))

    fg = np.zeros(g.shape, bool)
    target = solid & plausible
    for _ in range(PASSES):
        seed = alternation(g, white_sq, target, target & ~fg, delta)
        # 確実に背景とわかった画素だけから、その場所の白と灰の色を
        # チャンネルごとに測る（色がかぶった市松もそのまま扱える）
        match = np.ones(g.shape, bool)
        for c in range(3):
            chan = rgb[:, :, c]
            wl = level(chan, seed & white_sq, np.median(chan[cand & solid & white_sq]))
            gl = level(chan, seed & ~white_sq, np.median(chan[cand & solid & ~white_sq]))
            match &= np.abs(chan - np.where(white_sq, wl, gl)) <= LEVEL_TOL * delta

        # 白いマスの上に白い絵があると背景と見分けがつかないので、灰色のマス
        # だけに背景票を入れ、残りは周囲から埋める
        vote = (solid & ~match).astype(float) - (solid & ~white_sq & match)
        fg = blur_nc(vote, FILL_SIGMA) > 0.0
        fg = despeckle(fg, MIN_BLOB)
        fg = ~despeckle(~fg, MIN_HOLE)

    alpha = np.where(fg, 255, 0).astype(np.uint8)
    Image.fromarray(np.dstack([raw, alpha]), 'RGBA').save(out)
    if debug:
        Image.fromarray(np.dstack([alpha] * 3)).save(debug)


if __name__ == '__main__':
    run(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
