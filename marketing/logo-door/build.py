# -*- coding: utf-8 -*-
"""Evea ロゴ提案書（扉モチーフ案・A4 3ページ）"""
import pathlib, base64
HERE = pathlib.Path(__file__).resolve().parent
def img(n): return "data:image/jpeg;base64," + base64.b64encode((HERE/"img"/f"{n}.jpg").read_bytes()).decode()

ITEMS = [
 ("A", "重なるアーチ", "「今の私」と「これからの私」",
  "二重に重なったアーチは、今の自分と、これから出会う自分。ふたつは別々ではなく、少しずれて重なっています。"
  "変わるというより、もうひとりの自分が一歩前に現れる。その瞬間を形にしました。"
  "足もとの小さな金色の線は、扉のすき間からこぼれる光です。",
  "線だけで構成されており、小さくしても形が残ります。"),
 ("B", "ひるがえる扉", "やわらかく開く、変化のはじまり",
  "硬い扉ではなく、布がふわりとめくれるような曲線で入口を描きました。"
  "変わることは怖いことではなく、カーテンを開けるくらい自然なこと。"
  "右に添えた細い扉は、すでに開かれて待っている場所を表しています。",
  "もっともやわらかく、女性らしい印象の案です。"),
 ("C", "開け放たれた扉", "一歩を踏み出した、その瞬間",
  "扉がはっきりと開いている、いちばん分かりやすい案です。"
  "アーチの向こうに浮かぶ金色のきらめきは、扉の先で見つかる「自分に似合うもの」。"
  "迷っている人の背中を押す、前向きで明るい印象のロゴです。",
  "「扉」であることが一目で伝わります。"),
 ("D", "光のさす入口", "扉の向こうは、もう明るい",
  "奥行きのあるアーチの中で、扉が内側へ開いています。"
  "すき間から差し込む金色の光は、まだ見ていない自分の可能性。"
  "建物の入口のような安定感があり、「通う場所」「学ぶ場所」としての印象を持たせています。",
  "スクールらしさがもっとも出る案です。"),
 ("E", "地平線の扉", "ここから、新しい景色へ",
  "左右に伸びる一本の線は地平線。その上に立つ扉は、日常の延長にある入口を表しています。"
  "特別な人だけの場所ではなく、今いる場所からそのまま歩いて入れる。"
  "余白を広くとり、静かで上品な佇まいにしました。",
  "線が少なく、名刺や看板で小さく使っても崩れません。"),
 ("F", "ふたつの扉", "両開きの扉が、あなたを迎える",
  "左右のアーチが、内側へ開いた両開きの扉になっています。色の違う2枚は、外見の美しさと内面の自信。"
  "その両方がそろって開いたとき、中央に金色の入口が現れます。",
  "「トータルビューティー」という名前にもっとも合う案です。"),
]
def row(t, name, theme, desc, pt):
    return (f'<div class="row"><img src="{img(t)}" alt=""><div>'
            f'<span class="tag">案{t}</span><div class="name">{name}</div>'
            f'<div class="theme"><span>{theme}</span></div>'
            f'<div class="desc">{desc}</div><div class="pt"><b>ポイント</b>　{pt}</div></div></div>')
def page(k, title, sub, body, n):
    return (f'<div class="page"><header class="head"><div class="head__k">{k}</div><h1>{title}</h1>'
            f'<div class="head__s">{sub}</div></header>{body}'
            f'<footer class="foot"><span>Total Beauty School Evea ／ ロゴのご提案</span><span>{n} / 3</span></footer></div>')

p1 = page("Logo Proposal", "ロゴのご提案 ― 扉のモチーフ",
  "「新しい自分に出会う」という想いを、言葉ではなく<b>扉</b>のかたちに込めました。<br>6つの方向性をご用意しています。直感で「これが好き」と感じるものをお選びください。",
  '<div class="rows">' + "".join(row(*i) for i in ITEMS[:3]) + '</div>', 1)
p2 = page("Logo Proposal", "ロゴのご提案 ― 扉のモチーフ",
  "後半の3案です。",
  '<div class="rows">' + "".join(row(*i) for i in ITEMS[3:]) + '</div>', 2)
p3 = page("Variations &amp; Next Steps", "展開例と、このあとの流れ",
  "案Eをもとにした展開例です。同じ考え方のまま、印象を変えることができます。",
  f'''<img class="sheet-img" src="{img("sheet")}" alt="">
  <section class="sec"><div class="sec__t">展開例について</div>
  <p>左上から、きらめきを添えたもの／頭文字の E を扉に見立てたもの／筆記体でやわらかく組んだもの／横長に組んだもの。
  「形はこの案が好きだけれど、もう少し華やかに」「横長の看板にも使いたい」といったご希望に合わせて、どの案でも同じように展開できます。</p></section>
  <section class="sec"><div class="sec__t">このあとの流れ</div>
  <div class="steps">
   <div class="step"><span>STEP 1</span><b>案をお選びいただく</b><p>気になる案を1〜2つお知らせください。「AのマークにEの文字」といった組み合わせも可能です。</p></div>
   <div class="step"><span>STEP 2</span><b>清書・調整</b><p>現在はイメージ画像の段階です。選ばれた案を、線と文字を整えた正式なデータとして描き起こします。</p></div>
   <div class="step"><span>STEP 3</span><b>データ納品</b><p>カラー・モノクロ・白抜きの3種類を、Web用と印刷用の形式でお渡しします。</p></div>
  </div></section>''', 3)

body = p1 + p2 + p3
(HERE/"body.html").write_text(body, encoding="utf-8")
f = HERE/"fonts.css"
(HERE/"logo.html").write_text(f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><title>Evea ロゴのご提案（扉）</title><style>{f.read_text(encoding="utf-8") if f.exists() else ""}</style><style>{(HERE/"style.css").read_text(encoding="utf-8")}</style></head><body>{body}</body></html>', encoding="utf-8")
print("built")
