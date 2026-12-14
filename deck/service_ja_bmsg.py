#!/usr/bin/env python3
"""BMSG version of the service deck, v03 (6 pages) in two designs:
profile, services, support for BMSG, approach (PDCA balance), how I work, availability.

  python3 service_ja_bmsg.py          # writes service_ja_bmsg_a.html and service_ja_bmsg_b.html
  python3 service_ja_bmsg.py --font   # also rebuilds the font subset (see service_ja.py)

Design A: white, Man City sky blue and black (as in the entertainment deck).
Design B: white, black, dark grey, with sky blue only as an accent (darker).
The pages are the same in both; only the colour variables and a few overrides differ.
This version carries no contact address: page 1 shows the name instead.
"""
import sys
import service_ja as s

LABEL = 'サービス紹介資料（BMSG様向け）'
TITLE = '辰巳 貴廣 — サービス紹介資料（BMSG様向け）'
TOTAL = 6
icon, foot = s.icon, s.foot

# Layout shared by both designs. Colours come from the variables set in THEMES:
#   --sf surfaces (cards, tiles), --sf-tx / --sf-g / --sf-line / --sf-ic text, lines and icons on them,
#   --sbox / --sbox-ic icon boxes on surfaces, --hbox / --hbox-ic icon boxes on black heads and bands.
CSS = """
  .main, .sv .hd { top: 40px; }
  .kicker { display: inline-block; background: var(--ink); color: var(--sky); padding: 6px 11px 5px; }
  .sv .ttl { margin-top: 16px; }
  .side .ct { left: 0; right: 0; bottom: 0; padding: 16px 28px; border-top: 0; align-items: center; background: var(--ink); color: #A9B1BA; }
  .side .ct b { color: #fff; }

  /* services: three cards with a black head */
  .bz { position: absolute; left: 64px; top: 204px; width: 1152px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; }
  .bzc { background: var(--sf); }
  .bzh { background: var(--ink); color: #fff; padding: 22px 24px 20px; }
  .bzt { display: flex; justify-content: space-between; align-items: flex-start; }
  .bzi { width: 48px; height: 48px; background: var(--hbox); color: var(--hbox-ic); padding: 11px; }
  .bzn { font: 200 40px/1 'Sarabun', sans-serif; color: var(--sky); }
  .bzl { margin-top: 16px; font: 700 11.5px/1 'Sarabun', sans-serif; letter-spacing: .22em; color: var(--sky); }
  .bzname { margin-top: 8px; font-weight: 800; font-size: 23px; line-height: 1.25; }
  .bzsub { margin-top: 5px; font-size: 13px; color: #A9B1BA; }
  .bzc ul { list-style: none; padding: 4px 24px 8px; }
  .bzc li { display: flex; align-items: center; gap: 12px; padding: 12px 0; border-bottom: 1px solid var(--sf-line);
            font-weight: 600; font-size: 15px; line-height: 1.35; color: var(--sf-tx); }
  .bzc li:last-child { border-bottom: 0; }
  .bzc .li { width: 21px; height: 21px; flex: none; color: var(--sf-ic); }

  /* support for BMSG: three columns of tiles under a black head */
  .et { position: absolute; left: 64px; top: 204px; width: 1152px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; }
  .eth { display: flex; align-items: center; gap: 14px; background: var(--ink); padding: 14px 18px; }
  .eth .gi { width: 44px; height: 44px; flex: none; background: var(--hbox); color: var(--hbox-ic); padding: 10px; }
  .eth .tx i { display: block; font: 700 11px/1 'Sarabun', sans-serif; font-style: normal; letter-spacing: .22em; color: var(--sky); }
  .eth .tx b { display: block; margin-top: 6px; font-weight: 800; font-size: 18px; color: #fff; }
  .ett { display: flex; align-items: center; gap: 16px; background: var(--sf); padding: 20px 18px; margin-top: 10px; }
  .ett .bi { width: 44px; height: 44px; flex: none; background: var(--sbox); color: var(--sbox-ic); padding: 10px; }
  .ett .tx b { display: block; font-weight: 700; font-size: 16px; line-height: 1.3; color: var(--sf-tx); }
  .ett .tx span { display: block; margin-top: 3px; font-size: 12.5px; line-height: 1.4; color: var(--sf-g); }

  /* approach: PDCA balance, three illustrative mini charts (not data) */
  .sty3 { position: absolute; left: 64px; top: 204px; width: 1152px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; }
  .sty { background: var(--sf); color: var(--sf-tx); padding: 26px 28px; }
  .sty.me { background: var(--ink); color: #fff; }
  .sty i { display: block; font: 700 11px/1 'Sarabun', sans-serif; font-style: normal; letter-spacing: .22em; color: var(--sf-g); }
  .sty.me i { color: var(--sky); }
  .sty .stn { margin-top: 8px; font-weight: 800; font-size: 19px; line-height: 1.3; }
  .pdca { margin-top: 24px; }
  .bars { height: 150px; display: grid; grid-template-columns: repeat(4, 1fr); align-items: end; justify-items: center; border-bottom: 1.5px solid var(--bar-base); }
  .bars span { display: block; width: 40px; background: var(--bar-dim); }
  .bars span.em { background: var(--bar-em); }
  .lbls { display: grid; grid-template-columns: repeat(4, 1fr); justify-items: center; margin-top: 9px; }
  .lbls b { font: 600 15px/1 'Sarabun', sans-serif; color: var(--sf-g); }
  .lbls b.em { font-weight: 800; color: var(--sf-tx); }
  .sty.me .bars { border-bottom-color: #3A4047; }
  .sty.me .bars span { background: #3A4047; }
  .sty.me .bars span.em { background: var(--sky); }
  .sty.me .lbls b { color: #8D96A0; }
  .sty.me .lbls b.em { color: #fff; }
  .sty .cap { margin-top: 22px; font-weight: 700; font-size: 16px; line-height: 1.4; }
  .sty .cap2 { margin-top: 4px; font-size: 13px; line-height: 1.5; color: var(--sf-g); }
  .sty.me .cap2 { color: #A9B1BA; }

  /* how I work */
  .flow { top: 214px; }
  .sico { background: var(--sf); color: var(--sf-ic); }
  .step.key .sico { background: var(--ink); color: var(--sky); }
  .step .sn { color: var(--g2); }
  .step.key .sn { color: var(--tx); }
  .step:not(:last-child)::after, .step:not(:last-child)::before { border-color: var(--sky); }

  /* black band of three items (how I work, availability) */
  .band { position: absolute; left: 64px; width: 1152px; display: grid; grid-template-columns: repeat(3, 1fr); padding: 24px 0; background: var(--ink); }
  .band.b5 { top: 466px; }
  .band.b6 { top: 498px; }
  .band > div { display: flex; align-items: center; gap: 16px; padding: 0 28px; }
  .band > div + div { border-left: 1px solid #2C3137; }
  .band .ki { width: 48px; height: 48px; flex: none; background: var(--hbox); color: var(--hbox-ic); padding: 11px; }
  .band .tx b { display: block; font-weight: 800; font-size: 17px; color: #fff; }
  .band .tx span { display: block; margin-top: 4px; font-size: 13px; color: #A9B1BA; }

  /* availability: a week in Thai time */
  .cal { position: absolute; left: 64px; top: 200px; width: 1152px; display: grid;
         grid-template-columns: 170px repeat(7, 1fr); grid-template-rows: 30px 112px 112px; gap: 8px; }
  .cal .tz { grid-column: 1; grid-row: 1; align-self: end; padding-bottom: 8px; font-size: 12px; font-weight: 700; color: var(--g2); }
  .cal .dh { grid-row: 1; align-self: end; padding-bottom: 7px; border-bottom: 2px solid var(--tx); text-align: center; font-weight: 700; font-size: 14px; }
  .cal .dh.we { padding-bottom: 6px; border-bottom: 3px solid var(--sky); }
  .cal .rl { grid-column: 1; display: flex; flex-direction: column; justify-content: center; }
  .cal .rl.r2 { grid-row: 2; }
  .cal .rl.r3 { grid-row: 3; }
  .cal .rl b { display: flex; align-items: center; gap: 8px; font-weight: 800; font-size: 16px; }
  .cal .rl b .ic { width: 19px; height: 19px; flex: none; color: var(--tx); }
  .cal .rl .tm { margin-top: 9px; font: 600 20px/1 'Sarabun', sans-serif; letter-spacing: .02em; }
  .cal .rl .jt { margin-top: 7px; font-size: 12px; color: var(--g2); }
  .blk { display: flex; flex-direction: column; justify-content: center; padding: 0 24px; color: var(--sf-tx); }
  .blk.day { grid-column: 2 / 7; grid-row: 2; background: var(--cal-day); }
  .blk.night { grid-column: 2 / 7; grid-row: 3; background: var(--cal-night); }
  .blk.we { grid-column: 7 / 9; grid-row: 2 / 4; justify-content: flex-start; padding: 22px 22px 18px; background: var(--ink); color: #fff; }
  .blk .bh { display: flex; align-items: center; gap: 14px; }
  .blk .bi { width: 44px; height: 44px; flex: none; background: var(--sbox); color: var(--sbox-ic); padding: 10px; }
  .blk.we .bi { background: var(--hbox); color: var(--hbox-ic); }
  .blk .bh b { font-weight: 800; font-size: 19px; }
  .blk .chips { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 14px; }
  .blk .chips span { background: var(--chip-bg); border-left: 3px solid var(--sky); padding: 6px 12px 5px; font-size: 13px; font-weight: 600; color: var(--chip-tx); }
  .blk.we .chips { flex-direction: column; align-items: flex-start; }
  .blk.we .chips span { background: rgba(255,255,255,.09); color: #fff; }
  .blk.we .wd { margin-top: auto; padding-top: 11px; border-top: 1px solid #2C3137; font-size: 12.5px; line-height: 1.45; color: #A9B1BA; }
"""

THEMES = {
    # A: white, sky blue and black; light panels, sky boxes on black
    'a': """
  .slide.light { --blue: #6CABDD; --sky: #6CABDD; --ink: #121315; --panel: #EFF4F8; --chip: #EAF3FA;
                 --sf: #EFF4F8; --sf-tx: var(--tx); --sf-g: var(--g2); --sf-line: #D8E0E7; --sf-ic: var(--ink);
                 --sbox: #fff; --sbox-ic: var(--ink); --hbox: var(--sky); --hbox-ic: var(--ink);
                 --bar-em: var(--ink); --bar-dim: #CDD6DF; --bar-base: #B8C3CD;
                 --cal-day: #EFF4F8; --cal-night: #DCE5EC; --chip-bg: #fff; --chip-tx: var(--tx); }
  .side .cr i { color: var(--tx); }
""",
    # B: white, black, dark grey; sky blue only for icons, numbers and one highlight per page
    'b': """
  .slide.light { --blue: #6CABDD; --sky: #6CABDD; --ink: #121315; --dg: #2E3238; --panel: #2E3238; --chip: #2E3238;
                 --sf: var(--dg); --sf-tx: #fff; --sf-g: #A9B1BA; --sf-line: #464C54; --sf-ic: var(--sky);
                 --sbox: var(--ink); --sbox-ic: var(--sky); --hbox: var(--dg); --hbox-ic: var(--sky);
                 --bar-em: var(--sky); --bar-dim: #4A5058; --bar-base: #5A616A;
                 --cal-day: #41464E; --cal-night: var(--dg); --chip-bg: rgba(0,0,0,.25); --chip-tx: #fff; }
  .side { color: #fff; }
  .side .h2 { border-bottom-color: #464C54; }
  .side .cr i { color: var(--sky); }
  .side .cr i small, .side .cr span { color: #A9B1BA; }
  .chips span { color: #fff; }
  .sty.me { box-shadow: inset 0 4px 0 var(--sky); }
  .step.key .sico { background: var(--sky); color: var(--ink); }
""",
}


def head(kicker_en, kicker_ja, title, lead):
    return (f'<div class="hd"><div class="kicker">{kicker_en} · <span>{kicker_ja}</span></div>'
            f'<h1 class="ttl">{title}</h1><p class="lead">{lead}</p></div>')


def note(*texts):
    return '<div class="note">' + ''.join(f'{icon("info", "ic ni")}<span>{t}</span>' for t in texts) + '</div>'


def band(cls, items):
    cells = ''.join(f'<div><span class="ki">{icon(a)}</span><div class="tx"><b>{b}</b><span>{c}</span></div></div>'
                    for a, b, c in items)
    return f'<div class="band {cls}">{cells}</div>'


def page_services(n):
    def card(num, ic, lab, name, sub, items):
        lis = ''.join(f'<li>{icon(a, "ic li")}<span>{b}</span></li>' for a, b in items)
        return (f'<div class="bzc"><div class="bzh"><div class="bzt"><span class="bzi">{icon(ic)}</span>'
                f'<span class="bzn">{num}</span></div><div class="bzl">{lab}</div>'
                f'<div class="bzname">{name}</div><div class="bzsub">{sub}</div></div><ul>{lis}</ul></div>')
    return f'''<section class="slide light sv">
  {head('SERVICES', 'できること', '御社の「タイ現地担当」になります。',
        '市場リサーチから営業、フォロー、現地パートナーの管理まで。日本語でまとめて対応します。')}
  <div class="bz">
    {card('01', 'target', 'SALES', '営業支援', '市場リサーチから商談まで', [
        ('search', '市場リサーチ・ヒアリング'),
        ('list-checks', 'アポイント候補のリストアップ'),
        ('calendar-check', 'アポイント取得・営業代行<sup>※</sup>'),
        ('handshake', '打ち合わせ同席・交渉')])}
    {card('02', 'heart-handshake', 'CRM', '関係づくり・フォロー', '契約後も、長く続く関係へ', [
        ('message-circle', '商談後のフォローアップ'),
        ('scale', '双方の期待値のすり合わせ'),
        ('headset', 'タイ側とのやりとりの窓口'),
        ('file-text', '訪問結果・進捗のご報告')])}
    {card('03', 'network', 'PARTNER', '現地パートナー・外注管理', 'タイ側の実務を、まとめて管理', [
        ('users', '協力会社・外注先の手配・管理'),
        ('hand-coins', 'パートナーとの価格交渉・予算管理'),
        ('map-pin', '現地視察・代理訪問'),
        ('file-check', 'タイ語書類の確認・資料準備')])}
  </div>
  {note('※ 営業代行は、当方で市場リサーチを実施した案件に限り承ります。')}
  {foot(n, TOTAL, LABEL)}
</section>'''


def page_bmsg(n):
    def col(ic, lab, name, tiles):
        ts = ''.join(f'<div class="ett"><span class="bi">{icon(a)}</span><div class="tx"><b>{b}</b><span>{c}</span></div></div>'
                     for a, b, c in tiles)
        return (f'<div><div class="eth"><span class="gi">{icon(ic)}</span>'
                f'<div class="tx"><i>{lab}</i><b>{name}</b></div></div>{ts}</div>')
    return f'''<section class="slide light sv">
  {head('FOR BMSG', 'ご支援内容', 'タイでのファン拡大を、売上につなげる。', 'HANAのタイ展開を、現地から支えます。')}
  <div class="et">
    {col('target', 'SALES', '営業支援', [
        ('search', 'タイ市場・ニーズ調査', 'ファン層・需要を現地で確認'),
        ('mic-vocal', '出演先の開拓<sup>※</sup>', 'タイのイベント・企画へ提案'),
        ('handshake', 'スポンサー探し<sup>※</sup>', '候補のリストアップ・ご紹介')])}
    {col('heart-handshake', 'CRM', '関係づくり・フォロー', [
        ('heart', 'ファンクラブ拡大の企画', 'タイで定番の施策で'),
        ('party-popper', 'ファンイベントの企画', 'ファンが集まる場づくり'),
        ('file-text', '視察代行・レポート', '現地の様子を日本語で報告')])}
    {col('network', 'PARTNER', '現地パートナー・外注管理', [
        ('megaphone', 'インフルエンサー起用', 'タイ人インフルエンサーの選定・費用交渉'),
        ('clapperboard', 'イベント運営・撮影', '現地パートナーの手配・予算管理'),
        ('scale', '契約まわりのサポート', '法律事務所のご紹介・書類の確認')])}
  </div>
  {note('※ 出演・スポンサーの営業は、市場リサーチ後に進めます。', '契約書の作成・法的判断は、法律事務所が担当します。')}
  {foot(n, TOTAL, LABEL)}
</section>'''


def page_approach(n):
    em = lambda k: ' class="em"' if k in 'PA' else ''

    def style(cls, en, ja, vals, cap, sub):
        bars = ''.join(f'<span{em(k)} style="height:{round(v * 150)}px"></span>' for k, v in zip('PDCA', vals))
        lbls = ''.join(f'<b{em(k)}>{k}</b>' for k in 'PDCA')
        return (f'<div class="sty{cls}"><i>{en}</i><div class="stn">{ja}</div>'
                f'<div class="pdca"><div class="bars">{bars}</div><div class="lbls">{lbls}</div></div>'
                f'<div class="cap">{cap}</div><div class="cap2">{sub}</div></div>')
    return f'''<section class="slide light sv">
  {head('APPROACH', '仕事の考え方', '日本の確実さと、タイのスピードを両立します。',
        'PDCAのうち、P（計画）とA（改善）のバランスを重視しています。')}
  <div class="sty3">
    {style('', 'THAI STYLE', 'タイ企業に多い進め方', (.2, .55, .55, .95), 'まず動いて、走りながら直す', 'スピードは速いが、方針がブレやすい')}
    {style('', 'JAPANESE STYLE', '日本企業に多い進め方', (.95, .55, .55, .2), '綿密に計画し、計画どおり進める', '確実だが、軌道修正に時間がかかる')}
    {style(' me', 'MY STYLE', '私の進め方', (.75, .55, .55, .75), '必要な計画を立て、素早く修正する', '日本側は安心でき、タイ側は動きやすい')}
  </div>
  {note('※ 一般的な傾向を簡略化したイメージです。')}
  {foot(n, TOTAL, LABEL)}
</section>'''


def page_flow(n):
    return f'''<section class="slide light sv">
  {head('HOW I WORK', '進め方', '調べてから、売る。', 'まず現地の声を集めてから、確度の高い相手にアプローチします。')}
  <div class="flow">
    {s.step('messages-square', '01', 'ヒアリング', 'ご要望・目標の確認')}
    {s.step('search', '02', '市場リサーチ', '現地での聞き取り・調査', key=True)}
    {s.step('handshake', '03', '営業・商談', 'アポイント・同席・交渉')}
    {s.step('heart-handshake', '04', 'フォロー', '関係維持・期待値の調整')}
    {s.step('file-text', '05', 'ご報告', '日本語で定期的に報告')}
  </div>
  {band('b5', [('languages', '日本語・タイ語', 'どちらでも対応'),
               ('video', 'オンライン・対面', '日本からのご相談もOK'),
               ('map-pin', 'バンコク拠点', '現地で直接動けます')])}
  {foot(n, TOTAL, LABEL)}
</section>'''


def page_hours(n):
    days = ''.join(f'<div class="dh{" we" if d in "土日" else ""}">{d}</div>' for d in '月火水木金土日')

    def blk(cls, ic, title, chips, extra=''):
        cs = ''.join(f'<span>{c}</span>' for c in chips)
        return (f'<div class="blk {cls}"><div class="bh"><span class="bi">{icon(ic)}</span><b>{title}</b></div>'
                f'<div class="chips">{cs}</div>{extra}</div>')
    return f'''<section class="slide light sv">
  {head('AVAILABILITY', '対応時間', '日中は相談、夜は資料づくり、週末は現場へ。',
        '本業と両立しながら、時間帯ごとに役割を分けて、無理なく確実に進めます。')}
  <div class="cal">
    <div class="tz">タイ時間</div>{days}
    <div class="rl r2"><b>{icon('sun')}日中</b><span class="tm">9:00–18:00</span><span class="jt">日本時間 11:00–20:00</span></div>
    <div class="rl r3"><b>{icon('moon')}夜</b><span class="tm">18:00〜</span><span class="jt">日本時間 20:00〜</span></div>
    {blk('day', 'messages-square', '連絡・ご相談', ['ご質問への回答', 'ご依頼の受付', 'お急ぎの修正', '必要に応じて打ち合わせ'])}
    {blk('night', 'laptop', '資料作成・リサーチ', ['資料・レポートの作成', '市場リサーチ'])}
    {blk('we', 'map-pin', '終日対応', ['現地視察・代理訪問', 'イベント・公演の現場'],
         '<div class="wd">平日も、事前のご連絡で対応できます</div>')}
  </div>
  {band('b6', [('calendar-check', '締切の2〜3日前の提出が目標', '次の工程に、余裕をもって進められます'),
               ('sunrise', '資料の送付は夜間が中心', '日本の翌朝にご確認いただけます'),
               ('pencil-line', '日中の修正にも対応', 'お急ぎの修正も、日中に対応できます')])}
  {foot(n, TOTAL, LABEL)}
</section>'''


def build():
    for key, theme in THEMES.items():
        pages = [page_services(2), page_bmsg(3), page_approach(4), page_flow(5), page_hours(6)]
        s.write(f'service_ja_bmsg_{key}.html', s.document(TITLE, None, pages, CSS + theme))


if __name__ == '__main__':
    build()
    if '--font' in sys.argv:
        s.build_font()
