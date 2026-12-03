# -*- coding: utf-8 -*-
"""Evea ロゴ提案書（12案・A4 5ページ）"""
import pathlib, base64, sys
# 引数なし＝案の3ページだけ／ --full ＝コンセプトと比較表も含めた5ページ
FULL = "--full" in sys.argv
TOTAL = 5 if FULL else 3
HERE = pathlib.Path(__file__).resolve().parent
def img(n): return "data:image/jpeg;base64," + base64.b64encode((HERE/"img"/f"{n:02d}.jpg").read_bytes()).decode()

# (番号, 系統, 名前, テーマ, 説明, ポイント, 扉の伝わりやすさ, やわらかさ, 小さいサイズ, 向いている場面)
L = [
 (1, "扉", "地平線の扉", "ここから、新しい景色へ",
  "左右に伸びる一本の線は地平線。その上に立つ扉は、日常の延長にある入口です。特別な人だけの場所ではなく、今いる場所からそのまま歩いて入れる。横に添えた星は、扉の先で見つかる自分らしい輝きを表しています。",
  "もっとも基本になる形。迷ったときの基準になります。", 3, 1, 3, "名刺・看板・サイト全般"),
 (2, "頭文字", "Eの紋章", "名前そのものが、入口になる",
  "二重のアーチの中に、頭文字の E を大きく置きました。E を横切る一本の線は、扉を通り抜ける光のすじ。Evea という名前自体が、新しい自分への入口であることを示しています。",
  "紋章のような格調があり、ショップカードや封筒の封に映えます。", 1, 2, 2, "ショップカード・シール・スタンプ"),
 (3, "筆記体", "夜明けのアーチ", "扉の向こうに、朝がくる",
  "アーチの下に引いたゆるやかな弧は、のぼり始めた朝日の輪郭。扉そのものは描かず、「この先が明るい」という気配だけを残しました。手書きのような筆記体が、あたたかく迎える印象をつくります。",
  "12案の中でもっとも親しみやすく、やさしい印象です。", 1, 3, 1, "Instagram・ギフト券・メッセージカード"),
 (4, "扉", "名前の先の扉", "Evea の先に、扉がある",
  "名前を読み進めた先に扉が現れる、横長の組み方です。Evea を知ることが、そのまま扉の前に立つことにつながる。名前と扉を、ひと続きの物語として読めるようにしました。",
  "横に長い場所で収まりがよい形です。", 3, 1, 2, "サイトのヘッダー・横長の看板"),
 (5, "流れ", "風にのる扉", "追い風にのって、扉をくぐる",
  "扉の足もとを流れるリボンのような曲線は、背中を押す追い風。変わることを頑張るのではなく、自然な流れにのって進んでいく姿を表しました。文字にも同じ流れをつなげ、全体をひとつの動きにまとめています。",
  "動きがあり、華やか。女性らしさを強く出したい場合に。", 2, 3, 1, "チラシ・パンフレットの表紙"),
 (6, "流れ", "包みこむ円", "あなたを、まるごと包む",
  "名前をやわらかな円で包みました。円は、外見も内面もまとめて受けとめる「トータル」の意味。閉じきらずに少し開いているのは、いつでも入ってこられる入口を残しているからです。",
  "扉を描かずに「入口」を表した案。丸い形はアイコンに向きます。", 1, 3, 3, "Instagramのアイコン・丸いシール"),
 (7, "流れ", "ひとすじの光", "内側から、立ちのぼるもの",
  "下から上へ立ちのぼる曲線は、その人の中にもともとある魅力が外へ現れていく様子。扉を開けるのは外からの力ではなく、自分自身の中にある光だ、という考えを形にしました。",
  "美容・ウェルネスの印象が強く出ます。", 1, 3, 2, "コスメ関連の案内・店内サイン"),
 (8, "筆記体", "ひと筆の旅", "一本の線で、つながっていく",
  "名前のまわりを、途切れない一本の線がめぐっています。診断から、選ぶこと、身につけることまで。Evea で過ごす時間が、すべてひと続きであることを表しました。",
  "サインのような軽やかさ。上品でさりげない印象です。", 1, 3, 1, "ギフト券・包装紙・SNSの署名"),
 (9, "扉", "丘の上の扉", "のぼった先で、扉が待っている",
  "ゆるやかな曲線は、歩いてきた道のり。その丘の上に、扉が立っています。これまでの自分を否定するのではなく、積み重ねてきた先に新しい入口がある、という意味を込めました。",
  "扉の分かりやすさと、やわらかさのバランスがよい案です。", 3, 2, 2, "サイト・チラシ・名刺"),
 (10, "流れ", "めぐる扉", "何度でも、新しい私に",
  "扉のまわりを、軌道のように線がめぐっています。変化は一度きりではなく、年齢を重ねるたびに何度でも訪れるもの。10代から60代まで寄り添う Evea の姿勢を表しました。",
  "印象に残る個性的な形。記憶されやすいロゴです。", 2, 2, 1, "ポスター・イベントの告知"),
 (11, "扉", "遠くに見える扉", "あの扉まで、歩いていこう",
  "長く伸びる曲線の先に、小さな扉を置きました。扉を大きく見せるのではなく、道のりの広がりを主役にした案です。文字の間隔を広くとり、ゆったりとした余裕を持たせています。",
  "余白が広く、落ち着いた上質さがあります。", 2, 2, 1, "サイトのトップ・封筒・便箋"),
 (12, "頭文字", "扉を結ぶE", "E が、扉をひらく鍵になる",
  "流れるような E の文字を、扉に重ねて結びました。頭文字そのものが、扉を開く鍵やリボンのように見える案です。贈りものを開けるときの、少し特別な気持ちを重ねています。",
  "装飾性が高く、記念品やギフトに映えます。", 2, 3, 1, "ギフト券・ショッパー・リボンシール"),
]
def page(k, title, sub, body, n):
    return (f'<div class="page"><header class="head"><div class="head__k">{k}</div><h1>{title}</h1>'
            f'<div class="head__s">{sub}</div></header>{body}'
            f'<footer class="foot"><span>Total Beauty School Evea ／ ロゴのご提案</span><span>{n} / {TOTAL}</span></footer></div>')
def card(x):
    n, g, name, th, d, pt = x[:6]
    return (f'<div class="vcard"><img src="{img(n)}" alt=""><div class="vcard__b">'
            f'<span class="tag">案 {n:02d}</span><span class="grp">{g}の系統</span>'
            f'<div class="name">{name}</div><div class="theme">{th}</div>'
            f'<div class="desc">{d}</div><div class="pt"><b>ポイント</b>　{pt}</div></div></div>')
def dots(v): return "●"*v + "○"*(3-v)

thumbs = "".join(f'<div><img src="{img(x[0])}" alt=""><i>{x[0]:02d}</i></div>' for x in L)
p1 = page("Logo Proposal", "ロゴのご提案 ― 12の方向性",
  "「新しい自分に出会う」という想いを、言葉ではなくかたちに込めました。",
  f'''<section class="sec"><div class="sec__t">コンセプト</div>
  <p>Evea は、パーソナルカラーや骨格の診断をとおして、その人に本当に似合うものを一緒に見つける場所です。
  それは外見を変えることではなく、<b>まだ知らなかった自分に出会う</b>こと。
  ロゴではその瞬間を「扉」にたとえました。扉は、押しつけるものではなく、自分の手で開けるものです。</p></section>
  <section class="sec"><div class="sec__t">4つの系統</div>
  <div class="three" style="grid-template-columns:repeat(4,1fr)">
   <div class="box"><span>DOOR</span><b>扉の系統</b><p>扉をはっきり描いた案。意味がまっすぐ伝わります。<br>案 01・04・09・11</p></div>
   <div class="box"><span>FLOW</span><b>流れの系統</b><p>曲線で動きややわらかさを表した案。<br>案 05・06・07・10</p></div>
   <div class="box"><span>SCRIPT</span><b>筆記体の系統</b><p>手書きのような文字で、親しみを出した案。<br>案 03・08</p></div>
   <div class="box"><span>INITIAL</span><b>頭文字の系統</b><p>E の文字を主役にした、紋章のような案。<br>案 02・12</p></div>
  </div></section>
  <section class="sec"><div class="sec__t">12案の一覧</div><div class="thumbs">{thumbs}</div></section>
  <section class="sec"><div class="sec__t">共通している要素</div>
  <div class="three">
   <div class="box"><span>COLOR</span><b>ローズベージュと金</b><p>肌になじむやわらかな色。サイトやチラシと同じ色合いでそろえています。</p></div>
   <div class="box"><span>STAR</span><b>小さな星</b><p>扉の先で見つかる、その人らしい輝き。どの案にもひとつだけ添えています。</p></div>
   <div class="box"><span>TYPE</span><b>細身の文字</b><p>上品で読みやすい書体。Evea は頭文字だけ大文字にしています。</p></div>
  </div></section>''', 1)
pages = [page("Logo Proposal", f"ロゴのご提案 ― 案 {a:02d}〜{a+3:02d}", s,
              '<div class="vgrid">' + "".join(card(x) for x in L[a-1:a+3]) + '</div>', i)
         for a, s, i in ((1, "扉をはっきり描いた基本の形と、その展開です。", 2 if FULL else 1),
                         (5, "曲線を使って、やわらかさと動きを出した案です。", 3 if FULL else 2),
                         (9, "扉と曲線を組み合わせた案です。", 4 if FULL else 3))]
rows = "".join(f'<tr><td>{x[0]:02d}</td><td class="n">{x[2]}</td><td>{x[1]}</td>'
               f'<td class="c">{dots(x[6])}</td><td class="c">{dots(x[7])}</td><td class="c">{dots(x[8])}</td><td>{x[9]}</td></tr>' for x in L)
p5 = page("Comparison &amp; Next Steps", "くらべて選ぶ",
  "12案を同じものさしで並べました。お選びいただくときの参考にしてください。",
  f'''<table><tr><th>案</th><th>名前</th><th>系統</th><th class="c">扉の伝わり方</th><th class="c">やわらかさ</th><th class="c">小さいサイズ</th><th>向いている場面</th></tr>{rows}</table>
  <div class="legend">●が多いほど、その特徴が強いことを表します。「小さいサイズ」は、名刺やアイコンの大きさでも形が保てるかどうかの目安です。</div>
  <section class="sec"><div class="sec__t">選び方のヒント</div>
  <div class="three">
   <div class="box"><span>01</span><b>意味をまっすぐ伝えたい</b><p>扉がはっきり見える 案01・04・09。はじめて見る人にも「入口」だと伝わります。</p></div>
   <div class="box"><span>02</span><b>やさしい印象にしたい</b><p>曲線や筆記体の 案03・05・06・08。親しみやすく、SNSとの相性もよい系統です。</p></div>
   <div class="box"><span>03</span><b>小さくても使いたい</b><p>形が単純な 案01・06。アイコンやスタンプにしても崩れません。</p></div>
  </div></section>
  <section class="sec"><div class="sec__t">このあとの流れ</div>
  <div class="three">
   <div class="box"><span>STEP 1</span><b>案をお選びいただく</b><p>気になる案を1〜3つお知らせください。「09の形に03の文字」のような組み合わせも可能です。</p></div>
   <div class="box"><span>STEP 2</span><b>清書・調整</b><p>現在はイメージ画像の段階です。選ばれた案を、線と文字を整えた正式なデータに描き起こします。</p></div>
   <div class="box"><span>STEP 3</span><b>データ納品</b><p>カラー・モノクロ・白抜きの3種類を、Web用と印刷用の形式でお渡しします。</p></div>
  </div></section>''', 5)

body = (p1 + "".join(pages) + p5) if FULL else "".join(pages)
(HERE/"body.html").write_text(body, encoding="utf-8")
f = HERE/"fonts.css"
(HERE/"logo.html").write_text(f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><title>Evea ロゴのご提案（12案）</title><style>{f.read_text(encoding="utf-8") if f.exists() else ""}</style><style>{(HERE/"style.css").read_text(encoding="utf-8")}</style></head><body>{body}</body></html>', encoding="utf-8")
print("built")
