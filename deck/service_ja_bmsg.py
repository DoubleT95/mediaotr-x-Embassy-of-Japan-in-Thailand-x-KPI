#!/usr/bin/env python3
"""BMSG version of the service deck, v02 (6 pages), in the light blue tone of v01:
profile, services, support for BMSG, approach (PDCA balance), how I work, availability.

  python3 service_ja_bmsg.py          # writes service_ja_bmsg.html
  python3 service_ja_bmsg.py --font   # also rebuilds the font subset (see service_ja.py)

This version carries no contact address: page 1 shows the name instead.
Compared with v01: the dated track record and the free-consultation page are gone; partner price
negotiation and budget management, the PDCA page and the availability page are new.
"""
import sys
import service_ja as s

LABEL = 'サービス紹介資料（BMSG様向け）'
TOTAL = 6
icon, foot = s.icon, s.foot

CSS = """
  /* services: four items per card */
  .citems { margin-top: 18px; }
  .citems li { padding: 12px 0; font-size: 15px; }

  /* approach: PDCA balance, three illustrative mini charts (not data) */
  .sty3 { position: absolute; left: 64px; top: 196px; width: 1152px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; }
  .sty { background: var(--panel); border-top: 4px solid var(--blue); padding: 26px 28px 28px; }
  .sty.me { background: var(--blue); color: #fff; }
  .sty i { display: block; font: 700 11px/1 'Sarabun', sans-serif; font-style: normal; letter-spacing: .22em; color: var(--blue); }
  .sty.me i { color: #fff; }
  .sty .stn { margin-top: 8px; font-weight: 800; font-size: 19px; line-height: 1.3; }
  .pdca { margin-top: 24px; }
  .bars { height: 150px; display: grid; grid-template-columns: repeat(4, 1fr); align-items: end; justify-items: center; border-bottom: 1.5px solid #B4C5D2; }
  .bars span { display: block; width: 40px; background: #C9D8E3; }
  .bars span.em { background: var(--blue); }
  .lbls { display: grid; grid-template-columns: repeat(4, 1fr); justify-items: center; margin-top: 9px; }
  .lbls b { font: 600 15px/1 'Sarabun', sans-serif; color: var(--g2); }
  .lbls b.em { font-weight: 800; color: var(--tx); }
  .sty.me .bars { border-bottom-color: rgba(255,255,255,.5); }
  .sty.me .bars span { background: rgba(255,255,255,.3); }
  .sty.me .bars span.em { background: #fff; }
  .sty.me .lbls b { color: #fff; }
  .sty .cap { margin-top: 22px; font-weight: 700; font-size: 16px; line-height: 1.4; }
  .sty .cap2 { margin-top: 4px; font-size: 13px; line-height: 1.5; color: var(--g2); }
  .sty.me .cap2 { color: #fff; }

  /* a heading row and three icon cells (how I work, availability) */
  .sup { position: absolute; left: 64px; top: 446px; width: 1152px; }
  .dlv { position: absolute; left: 64px; top: 490px; width: 1152px; }
  .sgrid { display: grid; grid-template-columns: repeat(3, 1fr); border-bottom: 1px solid var(--line); }
  .sgrid > div { display: flex; align-items: center; gap: 18px; padding: 22px 0 22px 26px; }
  .sgrid > div:first-child { padding-left: 0; }
  .sgrid > div + div { border-left: 1px solid var(--line); }
  .sgrid .si { width: 52px; height: 52px; flex: none; background: var(--panel); color: var(--blue); padding: 13px; }
  .sgrid .tx b { display: block; font-weight: 800; font-size: 16.5px; }
  .sgrid .tx span { display: block; margin-top: 4px; font-size: 13px; color: var(--g2); }

  /* availability: a week, Thai time */
  .cal { position: absolute; left: 64px; top: 192px; width: 1152px; display: grid;
         grid-template-columns: 170px repeat(7, 1fr); grid-template-rows: 30px 112px 112px; gap: 8px; }
  .cal .tz { grid-column: 1; grid-row: 1; align-self: end; padding-bottom: 8px; font-size: 12px; font-weight: 700; color: var(--g2); }
  .cal .dh { grid-row: 1; align-self: end; padding-bottom: 7px; border-bottom: 2px solid var(--tx); text-align: center; font-weight: 700; font-size: 14px; }
  .cal .dh.we { color: var(--blue); border-bottom-color: var(--blue); }
  .cal .rl { grid-column: 1; display: flex; flex-direction: column; justify-content: center; }
  .cal .rl.r2 { grid-row: 2; }
  .cal .rl.r3 { grid-row: 3; }
  .cal .rl b { display: flex; align-items: center; gap: 8px; font-weight: 800; font-size: 16px; }
  .cal .rl b .ic { width: 19px; height: 19px; flex: none; color: var(--blue); }
  .cal .rl .tm { margin-top: 9px; font: 600 20px/1 'Sarabun', sans-serif; letter-spacing: .02em; }
  .cal .rl .jt { margin-top: 7px; font-size: 12px; color: var(--g2); }
  .blk { display: flex; flex-direction: column; justify-content: center; padding: 0 24px; }
  .blk.day { grid-column: 2 / 7; grid-row: 2; background: var(--panel); }
  .blk.night { grid-column: 2 / 7; grid-row: 3; background: #DDEBF6; }
  .blk.we { grid-column: 7 / 9; grid-row: 2 / 4; justify-content: flex-start; padding: 22px 22px 18px; background: var(--blue); color: #fff; }
  .blk .bh { display: flex; align-items: center; gap: 14px; }
  .blk .bi { width: 44px; height: 44px; flex: none; background: #fff; color: var(--blue); padding: 10px; }
  .blk .bh b { font-weight: 800; font-size: 19px; }
  .blk .chips { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 14px; }
  .blk .chips span { background: #fff; padding: 6px 12px 5px; font-size: 13px; font-weight: 600; color: var(--g1); }
  .blk.we .chips { flex-direction: column; align-items: flex-start; }
  .blk.we .chips span { font-weight: 700; color: var(--blue); }
  .blk.we .wd { margin-top: auto; padding-top: 11px; border-top: 1px solid rgba(255,255,255,.45); font-size: 12.5px; line-height: 1.45; }
"""


def head(kicker_en, kicker_ja, title, lead):
    return (f'<div class="hd"><div class="kicker">{kicker_en} · <span>{kicker_ja}</span></div>'
            f'<h1 class="ttl">{title}</h1><p class="lead">{lead}</p></div>')


def note(*texts):
    return '<div class="note">' + ''.join(f'{icon("info", "ic ni")}<span>{t}</span>' for t in texts) + '</div>'


def icon_cells(items):
    return ''.join(f'<div><span class="si">{icon(a)}</span><div class="tx"><b>{b}</b><span>{c}</span></div></div>'
                   for a, b, c in items)


def page_services(n):
    return f'''<section class="slide light sv">
  {head('SERVICES', 'できること', '御社の「タイ現地担当」になります。',
        '市場リサーチから営業、フォロー、現地パートナーの管理まで。日本語でまとめて対応します。')}
  <div class="cards">
    {s.card('01', 'target', 'SALES', '営業支援', '市場リサーチから商談まで', [
        ('search', '市場リサーチ・ヒアリング'),
        ('list-checks', 'アポイント候補のリストアップ'),
        ('calendar-check', 'アポイント取得・営業代行<sup>※</sup>'),
        ('handshake', '打ち合わせ同席・交渉')])}
    {s.card('02', 'heart-handshake', 'CRM', '関係づくり・フォロー', '契約後も、長く続く関係へ', [
        ('message-circle', '商談後のフォローアップ'),
        ('scale', '双方の期待値のすり合わせ'),
        ('headset', 'タイ側とのやりとりの窓口'),
        ('file-text', '訪問結果・進捗のご報告')])}
    {s.card('03', 'network', 'PARTNER', '現地パートナー・外注管理', 'タイ側の実務を、まとめて管理', [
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
        ts = ''.join(f'<div class="bt"><span class="bi">{icon(a)}</span><div><b>{b}</b><span>{c}</span></div></div>'
                     for a, b, c in tiles)
        return (f'<div><div class="gh"><span class="gico">{icon(ic)}</span>'
                f'<div><i>{lab}</i><b>{name}</b></div></div>{ts}</div>')
    return f'''<section class="slide light sv">
  {head('FOR BMSG', 'ご支援内容', 'タイでのファン拡大を、売上につなげる。', 'HANAのタイ展開を、現地から支えます。')}
  <div class="g3">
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
  <div class="sup">
    <div class="rh"><b>対応体制</b><span>SUPPORT</span></div>
    <div class="sgrid">{icon_cells([
        ('languages', '日本語・タイ語', 'どちらでも対応'),
        ('video', 'オンライン・対面', '日本からのご相談もOK'),
        ('map-pin', 'バンコク拠点', '現地で直接動けます')])}</div>
  </div>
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
    {blk('day', 'messages-square', '連絡・ご相談', ['ご質問への回答', 'ご依頼の受付', '必要に応じて打ち合わせ'])}
    {blk('night', 'laptop', '資料作成・リサーチ', ['資料・レポートの作成', '市場リサーチ'])}
    {blk('we', 'map-pin', '終日対応', ['現地視察・代理訪問', 'イベント・公演の現場'],
         '<div class="wd">平日も、事前のご連絡で対応できます</div>')}
  </div>
  <div class="dlv">
    <div class="rh"><b>納品について</b><span>DELIVERY</span></div>
    <div class="sgrid">{icon_cells([
        ('calendar-check', '締切の2〜3日前の提出が目標', '次の工程に、余裕をもって進められます'),
        ('sunrise', '資料の送付は夜間が中心', '日本の翌朝にご確認いただけます'),
        ('pencil-line', '日中の修正にも対応', '朝のご確認後、日中に修正できます')])}</div>
  </div>
  {foot(n, TOTAL, LABEL)}
</section>'''


def build():
    s.write('service_ja_bmsg.html', s.document('辰巳 貴廣 — サービス紹介資料（BMSG様向け）', None, [
        page_services(2), page_bmsg(3), page_approach(4), page_flow(5), page_hours(6)], CSS))


if __name__ == '__main__':
    build()
    if '--font' in sys.argv:
        s.build_font()
