#!/usr/bin/env python3
"""Service deck for entertainment clients (5 pages) in Man City sky blue, black and white:
profile, business services, entertainment services, approach (PDCA balance), process.

  python3 service_ja_ent.py          # writes service_ja_ent.html
  python3 service_ja_ent.py --font   # also rebuilds the font subset (see service_ja.py)

Page 1 is the light profile page from service_ja.py; only its colours change here.
The business page follows the Thai business support menu already in use with clients.
"""
import sys
import service_ja as s

LABEL = 'サービス紹介資料'
icon, foot = s.icon, s.foot

CSS = """
  /* ---- Man City sky blue, black and white ---- */
  .slide.light { --blue: #6CABDD; --sky: #6CABDD; --ink: #121315; --panel: #EFF4F8; --chip: #EAF3FA; }
  .main, .sv .hd { top: 40px; }
  .kicker { display: inline-block; background: var(--ink); color: var(--sky); padding: 6px 11px 5px; }
  .side .cr i { color: var(--tx); }
  .side .ct { left: 0; right: 0; bottom: 0; padding: 16px 28px; border-top: 0; align-items: center; background: var(--ink); color: #A9B1BA; }
  .side .ct b { color: #fff; }
  .sv .ttl { margin-top: 16px; }

  /* business: three cards with a black head */
  .bz { position: absolute; left: 64px; top: 204px; width: 1152px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; }
  .bzc { background: var(--panel); }
  .bzh { background: var(--ink); color: #fff; padding: 22px 24px 20px; }
  .bzt { display: flex; justify-content: space-between; align-items: flex-start; }
  .bzi { width: 48px; height: 48px; background: var(--sky); color: var(--ink); padding: 11px; }
  .bzn { font: 200 40px/1 'Sarabun', sans-serif; color: var(--sky); }
  .bzl { margin-top: 16px; font: 700 11.5px/1 'Sarabun', sans-serif; letter-spacing: .22em; color: var(--sky); }
  .bzname { margin-top: 8px; font-weight: 800; font-size: 23px; line-height: 1.25; }
  .bzsub { margin-top: 5px; font-size: 13px; color: #A9B1BA; }
  .bzc ul { list-style: none; padding: 4px 24px 8px; }
  .bzc li { display: flex; align-items: center; gap: 12px; padding: 12px 0; border-bottom: 1px solid #D8E0E7; font-weight: 600; font-size: 15px; line-height: 1.35; }
  .bzc li:last-child { border-bottom: 0; }
  .bzc .li { width: 21px; height: 21px; flex: none; color: var(--ink); }

  /* entertainment: three columns of tiles under a black head */
  .et { position: absolute; left: 64px; top: 204px; width: 1152px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; }
  .eth { display: flex; align-items: center; gap: 14px; background: var(--ink); padding: 14px 18px; }
  .eth .gi { width: 44px; height: 44px; flex: none; background: var(--sky); color: var(--ink); padding: 10px; }
  .eth .tx i { display: block; font: 700 11px/1 'Sarabun', sans-serif; font-style: normal; letter-spacing: .22em; color: var(--sky); }
  .eth .tx b { display: block; margin-top: 6px; font-weight: 800; font-size: 18px; color: #fff; }
  .ett { display: flex; align-items: center; gap: 16px; background: var(--panel); padding: 20px 18px; margin-top: 10px; }
  .ett .bi { width: 44px; height: 44px; flex: none; background: #fff; color: var(--ink); padding: 10px; }
  .ett .tx b { display: block; font-weight: 700; font-size: 16px; line-height: 1.3; }
  .ett .tx span { display: block; margin-top: 3px; font-size: 12.5px; line-height: 1.4; color: var(--g2); }

  /* how I work */
  .flow { top: 214px; }
  .sico { color: var(--ink); }
  .step.key .sico { background: var(--ink); color: var(--sky); }
  .step .sn { color: var(--g2); }
  .step.key .sn { color: var(--ink); }
  .step:not(:last-child)::after, .step:not(:last-child)::before { border-color: var(--sky); }
  .band { position: absolute; left: 64px; top: 466px; width: 1152px; display: grid; grid-template-columns: repeat(3, 1fr); padding: 24px 0; background: var(--ink); }
  .band > div { display: flex; align-items: center; gap: 16px; padding: 0 28px; }
  .band > div + div { border-left: 1px solid #2C3137; }
  .band .ki { width: 48px; height: 48px; flex: none; background: var(--sky); color: var(--ink); padding: 11px; }
  .band .tx b { display: block; font-weight: 800; font-size: 17px; color: #fff; }
  .band .tx span { display: block; margin-top: 4px; font-size: 13px; color: #A9B1BA; }

  /* approach: PDCA balance, three illustrative mini charts */
  .sty3 { position: absolute; left: 64px; top: 204px; width: 1152px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; }
  .sty { background: var(--panel); padding: 26px 28px; }
  .sty.me { background: var(--ink); color: #fff; }
  .sty i { display: block; font: 700 11px/1 'Sarabun', sans-serif; font-style: normal; letter-spacing: .22em; color: var(--g2); }
  .sty.me i { color: var(--sky); }
  .sty .stn { margin-top: 8px; font-weight: 800; font-size: 19px; line-height: 1.3; }
  .pdca { margin-top: 24px; }
  .bars { height: 132px; display: grid; grid-template-columns: repeat(4, 1fr); align-items: end; justify-items: center; border-bottom: 1.5px solid #B8C3CD; }
  .bars span { display: block; width: 40px; background: #CDD6DF; }
  .bars span.em { background: var(--ink); }
  .lbls { display: grid; grid-template-columns: repeat(4, 1fr); justify-items: center; margin-top: 9px; }
  .lbls b { font: 700 15px/1 'Sarabun', sans-serif; color: var(--g2); }
  .lbls b.em { color: var(--tx); }
  .sty.me .bars { border-bottom-color: #3A4047; }
  .sty.me .bars span { background: #3A4047; }
  .sty.me .bars span.em { background: var(--sky); }
  .sty.me .lbls b { color: #7D8690; }
  .sty.me .lbls b.em { color: #fff; }
  .sty .cap { margin-top: 22px; font-weight: 700; font-size: 16px; line-height: 1.4; }
  .sty .cap2 { margin-top: 4px; font-size: 13px; line-height: 1.5; color: var(--g2); }
  .sty.me .cap2 { color: #A9B1BA; }
"""


def page_business(n, total):
    def card(num, ic, lab, name, sub, items):
        lis = ''.join(f'<li>{icon(a, "ic li")}<span>{b}</span></li>' for a, b in items)
        return (f'<div class="bzc"><div class="bzh"><div class="bzt"><span class="bzi">{icon(ic)}</span>'
                f'<span class="bzn">{num}</span></div><div class="bzl">{lab}</div>'
                f'<div class="bzname">{name}</div><div class="bzsub">{sub}</div></div><ul>{lis}</ul></div>')
    return f'''<section class="slide light sv">
  <div class="hd">
    <div class="kicker">FOR BUSINESS · <span>企業向け</span></div>
    <h1 class="ttl">タイでの事業展開を、現地から支援します。</h1>
    <p class="lead">市場調査から商談、事業開始後のフォローまで、日本語で一貫して対応します。</p>
  </div>
  <div class="bz">
    {card('01', 'target', 'SALES', '営業支援', '市場リサーチから商談まで', [
        ('search', '市場リサーチ・ヒアリング'),
        ('list-checks', 'アポイント候補のリストアップ'),
        ('calendar-check', 'アポイント取得・営業代行<sup>※</sup>'),
        ('handshake', '打ち合わせ同席・交渉')])}
    {card('02', 'heart-handshake', 'CRM', '関係づくり・フォロー', '事業開始後も、長く続く関係へ', [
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
  <div class="note">{icon('info', 'ic ni')}<span>※ 営業代行は、当方で市場リサーチを実施した案件に限り承ります。</span></div>
  {foot(n, total, LABEL)}
</section>'''


def page_ent(n, total):
    def col(ic, lab, name, tiles):
        ts = ''.join(f'<div class="ett"><span class="bi">{icon(a)}</span><div class="tx"><b>{b}</b><span>{c}</span></div></div>'
                     for a, b, c in tiles)
        return (f'<div><div class="eth"><span class="gi">{icon(ic)}</span>'
                f'<div class="tx"><i>{lab}</i><b>{name}</b></div></div>{ts}</div>')
    return f'''<section class="slide light sv">
  <div class="hd">
    <div class="kicker">FOR ENTERTAINMENT · <span>エンタメ業界向け</span></div>
    <h1 class="ttl">タイでのファン拡大と、収益化を支援します。</h1>
    <p class="lead">市場調査から現地パートナーとの連携まで、アーティストのタイ展開に伴走します。</p>
  </div>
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
        ('megaphone', 'インフルエンサー起用', 'タイ人インフルエンサーの選定・管理'),
        ('clapperboard', 'イベント運営・撮影', 'タイのパートナー・撮影クルーと'),
        ('scale', '契約まわりのサポート', '法律事務所のご紹介・書類の確認')])}
  </div>
  <div class="note">{icon('info', 'ic ni')}<span>※ 出演・スポンサーの営業は、市場リサーチ後に進めます。</span>{icon('info', 'ic ni')}<span>契約書の作成・法的判断は、法律事務所が担当します。</span></div>
  {foot(n, total, LABEL)}
</section>'''


def page_approach(n, total):
    em = lambda k: ' class="em"' if k in 'PA' else ''

    def style(cls, en, ja, vals, cap, sub):
        bars = ''.join(f'<span{em(k)} style="height:{round(v * 132)}px"></span>' for k, v in zip('PDCA', vals))
        lbls = ''.join(f'<b{em(k)}>{k}</b>' for k in 'PDCA')
        return (f'<div class="sty{cls}"><i>{en}</i><div class="stn">{ja}</div>'
                f'<div class="pdca"><div class="bars">{bars}</div><div class="lbls">{lbls}</div></div>'
                f'<div class="cap">{cap}</div><div class="cap2">{sub}</div></div>')
    return f'''<section class="slide light sv">
  <div class="hd">
    <div class="kicker">APPROACH · <span>仕事の考え方</span></div>
    <h1 class="ttl">日本の確実さと、タイのスピードを両立します。</h1>
    <p class="lead">PDCAのうち、P（計画）とA（改善）のバランスを重視しています。</p>
  </div>
  <div class="sty3">
    {style('', 'THAI STYLE', 'タイ企業に多い進め方', (.2, .55, .55, .95), 'まず動いて、走りながら直す', 'スピードは速いが、方針がブレやすい')}
    {style('', 'JAPANESE STYLE', '日本企業に多い進め方', (.95, .55, .55, .2), '綿密に計画し、計画どおり進める', '確実だが、軌道修正に時間がかかる')}
    {style(' me', 'MY STYLE', '私の進め方', (.75, .55, .55, .75), '必要な計画を立て、素早く修正する', '日本側は安心でき、タイ側は動きやすい')}
  </div>
  <div class="note">{icon('info', 'ic ni')}<span>※ 一般的な傾向を簡略化したイメージです。</span></div>
  {foot(n, total, LABEL)}
</section>'''


def page_flow(n, total):
    feats = [('languages', '日本語・タイ語', 'どちらでも対応'),
             ('video', 'オンライン・対面', '日本からのご相談もOK'),
             ('map-pin', 'バンコク拠点', '現地ですぐに動けます')]
    band = ''.join(f'<div><span class="ki">{icon(a)}</span><div class="tx"><b>{b}</b><span>{c}</span></div></div>'
                   for a, b, c in feats)
    return f'''<section class="slide light sv">
  <div class="hd">
    <div class="kicker">PROCESS · <span>進め方</span></div>
    <h1 class="ttl">市場調査を起点に、段階的に進めます。</h1>
    <p class="lead">現地の情報をもとに、適切な相手と進め方を選びます。</p>
  </div>
  <div class="flow">
    {s.step('messages-square', '01', 'ヒアリング', 'ご要望・目標の確認')}
    {s.step('search', '02', '市場リサーチ', '現地での聞き取り・調査', key=True)}
    {s.step('handshake', '03', '営業・商談', 'アポイント・同席・交渉')}
    {s.step('heart-handshake', '04', 'フォロー', '関係維持・期待値の調整')}
    {s.step('file-text', '05', 'ご報告', '日本語で定期的に報告')}
  </div>
  <div class="band">{band}</div>
  <div class="note">{icon('info', 'ic ni')}<span>※ 内容は、ご相談のうえ調整します。</span></div>
  {foot(n, total, LABEL)}
</section>'''


def build():
    s.write('service_ja_ent.html', s.document('辰巳 貴廣 — サービス紹介資料', s.own_contact(), [
        page_business(2, 5), page_ent(3, 5), page_approach(4, 5), page_flow(5, 5)], CSS))


if __name__ == '__main__':
    build()
    if '--font' in sys.argv:
        s.build_font()
