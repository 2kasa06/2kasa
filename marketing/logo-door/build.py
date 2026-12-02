# -*- coding: utf-8 -*-
"""Evea ロゴ提案書（扉モチーフ案・A4 4ページ）"""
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
            f'<footer class="foot"><span>Total Beauty School Evea ／ ロゴのご提案</span><span>{n} / 4</span></footer></div>')

p1 = page("Logo Proposal", "ロゴのご提案 ― 扉のモチーフ",
  "「新しい自分に出会う」という想いを、言葉ではなく<b>扉</b>のかたちに込めました。<br>扉そのものを描いた6案と、その展開4案の、あわせて10案をご用意しています。直感で「これが好き」と感じるものをお選びください。",
  '<div class="rows">' + "".join(row(*i) for i in ITEMS[:3]) + '</div>', 1)
p2 = page("Logo Proposal", "ロゴのご提案 ― 扉のモチーフ",
  "後半の3案です。",
  '<div class="rows">' + "".join(row(*i) for i in ITEMS[3:]) + '</div>', 2)
VARS = [
 ("G", "きらめく扉", "扉の先で、輝きに出会う",
  "地平線に立つ扉の横に、小さな星をひとつ添えました。星は、扉をくぐった先で見つかる自分らしい輝き。案Eの静けさはそのままに、華やかさを少し足した形です。"),
 ("H", "Eの扉", "名前そのものが、入口になる",
  "頭文字の E の中に、開いた扉を重ねました。Evea という名前自体が、新しい自分への入口であることを表しています。二重のアーチで囲むことで、紋章のような格調が生まれます。"),
 ("I", "軽やかな筆記体", "扉をくぐったあとの、私",
  "扉そのものは描かず、アーチの名残りを一本の弧として残しました。流れるような筆記体は、変化のあとの軽やかな気持ち。もっとも優雅で、やわらかい印象の案です。"),
 ("J", "名前の先の扉", "Evea の先に、扉がある",
  "名前を読み進めた先に扉が現れる、横長の組み方です。看板やサイトのヘッダーなど、横に長い場所で収まりがよく、名前と扉がひと続きの物語として読めます。"),
]
cards = "".join(
  f'<div class="vcard"><img src="{img(t)}" alt=""><div class="vcard__b"><span class="tag">案{t}</span>'
  f'<div class="name">{n}</div><div class="theme"><span>{th}</span></div><div class="desc">{d}</div></div></div>'
  for t, n, th, d in VARS)
p3 = page("Logo Proposal", "ロゴのご提案 ― 展開の4案",
  "案E「地平線の扉」の考え方をもとに、印象を変えた4つの案です。こちらも単独でお選びいただけます。",
  f'<div class="vgrid">{cards}</div>', 3)
p4 = page("Next Steps", "このあとの流れ",
  "全10案の中から、気になるものをお知らせください。",
  '''<section class="sec"><div class="sec__t">お選びいただくときに</div>
  <p>ひとつに絞らなくても大丈夫です。「AとFで迷っている」「Gの星をCに付けたい」「マークはA、文字はIの筆記体で」といった
  組み合わせのご希望にも対応できます。直感で「好き」と感じたものを、そのままお聞かせください。</p></section>
  <section class="sec"><div class="sec__t">このあとの流れ</div>
  <div class="steps">
   <div class="step"><span>STEP 1</span><b>案をお選びいただく</b><p>気になる案を1〜2つお知らせください。組み合わせのご希望もあわせてどうぞ。</p></div>
   <div class="step"><span>STEP 2</span><b>清書・調整</b><p>現在はイメージ画像の段階です。選ばれた案を、線と文字を整えた正式なデータとして描き起こします。</p></div>
   <div class="step"><span>STEP 3</span><b>データ納品</b><p>カラー・モノクロ・白抜きの3種類を、Web用と印刷用の形式でお渡しします。</p></div>
  </div></section>''', 4)

body = p1 + p2 + p3 + p4
(HERE/"body.html").write_text(body, encoding="utf-8")
f = HERE/"fonts.css"
(HERE/"logo.html").write_text(f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><title>Evea ロゴのご提案（扉）</title><style>{f.read_text(encoding="utf-8") if f.exists() else ""}</style><style>{(HERE/"style.css").read_text(encoding="utf-8")}</style></head><body>{body}</body></html>', encoding="utf-8")
print("built")
