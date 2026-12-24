#!/usr/bin/env python3
"""スタンプ画像から main.png (240x240) と tab.png (96x74) を作る。

main はセリフ込みの全体、tab は 96x74 と小さくて文字が潰れるため、
文字とイラストの間の透過帯を検出してイラスト部分だけを使う。

絵文字はセリフが入らないので、--no-caption を付けると切り出しをせず
画像全体から作る。

使い方:
    python3 scripts/make_main_tab.py <元にする画像> [<出力ディレクトリ>] [--no-caption]
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from split_line_stamps import label_components

MAIN_SIZE = (240, 240)
TAB_SIZE = (96, 74)
MAIN_MARGIN = 10
TAB_MARGIN = 3
ALPHA_THRESHOLD = 10
MIN_GAP = 1          # 文字とイラストを分ける帯の最小の高さ(px)
SPARSE_RATIO = 0.05  # 幅のこの割合以下しか埋まっていない行は「帯」とみなす
SEARCH_RATIO = 0.45  # 上から何割の範囲で帯を探すか
FALLBACK_RATIO = 0.15  # 空の帯で見つからないときに使うゆるい閾値
WHOLE_RATIO = 0.9    # 一番大きなかたまりがこの割合を超えるなら絵全体が一続き


def band_cut(density, width, ratio):
    """埋まり具合が閾値以下の行が続く帯のうち、一番下のものの終わりを返す。

    セリフが2行に分かれている場合に行間で切ってしまわないよう、一番下を採る。
    画像の先頭から続く帯（セリフの上の余白）は境目ではないので除く。
    """
    thin = density <= width * ratio
    cut, start = None, None
    for y in range(len(thin)):
        if thin[y] and start is None:
            start = y
        elif not thin[y] and start is not None:
            if start > 0 and y - start >= MIN_GAP:
                cut = y
            start = None
    return cut


def largest_part(image):
    """一番大きなかたまり（＝イラスト本体）の高さに切り詰める。

    セリフとイラストの間に帯がなくても、両者が離れていれば別のかたまりに
    なる。かたまりが1つしかない（セリフが絵に繋がっている）絵では、
    切りようがないので全体を返す。
    """
    mask = np.array(image)[:, :, 3] > ALPHA_THRESHOLD
    labels = label_components(mask)
    counts = np.bincount(labels.ravel())
    counts[0] = 0
    biggest = int(counts.argmax())
    if counts[biggest] > mask.sum() * WHOLE_RATIO:
        return image
    rows = np.flatnonzero((labels == biggest).any(axis=1))
    return image.crop((0, int(rows[0]), image.width, int(rows[-1]) + 1))


def illustration(image):
    """セリフを除いたイラスト部分を返す（境目が見つからなければ全体）。

    セリフとイラストの間には、装飾（ハートや効果線）がわずかに掛かるだけの
    薄い行が並ぶ。まず完全に近い空白で探し、装飾が濃く掛かっていて
    見つからない場合はゆるい閾値でもう一度探し、それでも駄目なら
    かたまりの大きさで分ける。
    """
    density = (np.array(image)[:, :, 3] > ALPHA_THRESHOLD).sum(axis=1)
    band = density[: int(len(density) * SEARCH_RATIO)]

    cut = band_cut(band, image.width, SPARSE_RATIO)
    if cut is None:
        cut = band_cut(band, image.width, FALLBACK_RATIO)
    if cut:
        return image.crop((0, cut, image.width, image.height))
    return largest_part(image)


def contain(image, size, margin):
    """透過を除いた中身を size 内に最大まで収め、中央に配置する。"""
    content = image.crop(image.getbbox() or (0, 0, image.width, image.height))
    scale = min((size[0] - margin * 2) / content.width, (size[1] - margin * 2) / content.height)
    content = content.resize(
        (max(1, round(content.width * scale)), max(1, round(content.height * scale))), Image.LANCZOS
    )
    canvas = Image.new("RGBA", size, (255, 255, 255, 0))
    canvas.paste(content, ((size[0] - content.width) // 2, (size[1] - content.height) // 2), content)
    return canvas


def main():
    args = [a for a in sys.argv[1:] if a != "--no-caption"]
    captioned = "--no-caption" not in sys.argv[1:]
    if not 1 <= len(args) <= 2:
        raise SystemExit(__doc__)
    source = Path(args[0])
    out_dir = Path(args[1]) if len(args) == 2 else source.parent
    out_dir.mkdir(parents=True, exist_ok=True)

    image = Image.open(source).convert("RGBA")
    contain(image, MAIN_SIZE, MAIN_MARGIN).save(out_dir / "main.png")
    contain(illustration(image) if captioned else image, TAB_SIZE, TAB_MARGIN).save(out_dir / "tab.png")
    print(f"{out_dir}/main.png\t240x240")
    print(f"{out_dir}/tab.png\t96x74")


if __name__ == "__main__":
    main()
