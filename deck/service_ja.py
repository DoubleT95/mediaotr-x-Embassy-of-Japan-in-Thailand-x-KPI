#!/usr/bin/env python3
"""Build the Japanese service deck (サービス紹介資料) in the light tone.

  python3 service_ja.py          # writes service_ja.html (general version, 4 pages)
  python3 service_ja.py --font   # also rebuilds fonts/service-ja.woff2 from the characters
                                 # used in service_ja*.html

Page 1 is the light profile page, copied from profile_ja.html so both stay in sync.
Client-specific versions import this module (see service_ja_*.py).
Icons are Lucide (ISC license, see icons/LICENSE), inlined as SVG.
"""
import pathlib, re, subprocess, sys, urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
ICONS = HERE / 'icons'
FONT = 'NSJP Service'


def icon(name, cls='ic'):
    svg = (ICONS / f'{name}.svg').read_text(encoding='utf-8')
    inner = re.search(r'<svg[^>]*>(.*)</svg>', svg, re.S).group(1)
    inner = re.sub(r'\s+', ' ', inner).strip()
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">{inner}</svg>')


# ---- page 1: the light profile page, taken from profile_ja.html ----
_profile_src = (HERE / 'profile_ja.html').read_text(encoding='utf-8')
PROFILE_CSS = re.search(r'<style>(.*?)</style>', _profile_src, re.S).group(1).replace('NSJP Profile', FONT)
_profile_page = re.search(r'<section class="slide light">.*?</section>', _profile_src, re.S).group(0)
_CONTACT_RE = r'(<div class="ct"><b>)([^<]*)(</b>)'


def own_contact():
    """The contact address printed on the profile page (used by the general version only)."""
    return re.search(_CONTACT_RE, _profile_page).group(2)


def profile_page(contact):
    """Page 1. contact=None leaves the address off (the name is shown instead)."""
    return re.sub(_CONTACT_RE, lambda m: m.group(1) + (contact or 'TAKAHIRO TATSUMI') + m.group(3), _profile_page)


CSS = PROFILE_CSS + """
  /* ---- service pages ---- */
  .ic { display: block; width: 100%; height: 100%; }
  .sv .hd { position: absolute; left: 64px; top: 46px; width: 1152px; }
  .sv .ttl { margin-top: 18px; font-weight: 800; font-size: 36px; line-height: 1.25; letter-spacing: .02em; }
  .sv .lead { margin-top: 10px; font-size: 15px; line-height: 1.6; color: var(--g1); }
  .sv .foot { position: absolute; left: 64px; right: 64px; bottom: 24px; display: flex; justify-content: space-between;
              padding-top: 10px; border-top: 1px solid var(--line); font: 600 10.5px/1 'Sarabun', sans-serif; letter-spacing: .18em; color: var(--g2); }
  .sv .foot em { font-style: normal; font-family: '""" + FONT + """', sans-serif; font-weight: 500; letter-spacing: .08em; }
  .sv .note { position: absolute; left: 64px; right: 64px; bottom: 66px; display: flex; align-items: center; gap: 8px; font-size: 12.5px; color: var(--g2); }
  .sv .note .ni { width: 16px; height: 16px; flex: none; color: var(--blue); }
  .sv .note span + .ni { margin-left: 22px; }

  /* services */
  .cards { position: absolute; left: 64px; top: 196px; width: 1152px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; }
  .card { background: var(--panel); border-top: 4px solid var(--blue); padding: 30px 30px 20px; }
  .ctop { display: flex; justify-content: space-between; align-items: flex-start; }
  .cico { width: 58px; height: 58px; background: var(--blue); color: #fff; padding: 14px; }
  .cnum { font: 200 46px/1 'Sarabun', sans-serif; color: #B3C6D4; }
  .clab { margin-top: 22px; font: 700 12px/1 'Sarabun', sans-serif; letter-spacing: .22em; color: var(--blue); }
  .cname { margin-top: 8px; font-weight: 800; font-size: 25px; line-height: 1.25; }
  .csub { margin-top: 6px; font-size: 13.5px; color: var(--g2); }
  .citems { list-style: none; margin-top: 20px; border-top: 1px solid #D3DFE8; }
  .citems li { display: flex; align-items: center; gap: 12px; padding: 15px 0; border-bottom: 1px solid #D3DFE8; font-weight: 600; font-size: 15.5px; line-height: 1.35; }
  .citems li:last-child { border-bottom: 0; }
  .citems .li { width: 22px; height: 22px; flex: none; color: var(--blue); }
  .sv sup { font-size: 11px; color: var(--blue); margin-left: 1px; }

  /* flow + results */
  .flow { position: absolute; left: 64px; top: 202px; width: 1152px; display: grid; grid-template-columns: repeat(5, 1fr); gap: 38px; }
  .step { position: relative; text-align: center; }
  .sico { width: 84px; height: 84px; margin: 0 auto; background: var(--panel); color: var(--blue); padding: 22px; }
  .step.key .sico { background: var(--blue); color: #fff; }
  .step .sn { margin-top: 16px; font: 700 11px/1 'Sarabun', sans-serif; letter-spacing: .2em; color: var(--blue); }
  .step b { display: block; margin-top: 8px; font-weight: 800; font-size: 18px; }
  .step span { display: block; margin-top: 6px; font-size: 13px; color: var(--g2); }
  .step:not(:last-child)::after { content: ""; position: absolute; top: 42px; left: 154px; width: 128px; border-top: 1.5px solid #B3C6D4; }
  .step:not(:last-child)::before { content: ""; position: absolute; top: 38px; left: 273px; width: 8px; height: 8px;
                                   border-top: 1.5px solid #B3C6D4; border-right: 1.5px solid #B3C6D4; transform: rotate(45deg); }
  .res { position: absolute; left: 64px; top: 446px; width: 1152px; }
  .rh { display: flex; justify-content: space-between; align-items: baseline; padding-bottom: 8px; border-bottom: 2px solid var(--tx); }
  .rh b { font-weight: 800; font-size: 17px; }
  .rh span { font: 700 10.5px/1 'Sarabun', sans-serif; letter-spacing: .16em; color: var(--blue); }
  .rgrid { display: grid; grid-template-columns: repeat(3, 1fr); border-bottom: 1px solid var(--line); }
  .rgrid > div { display: grid; grid-template-columns: 52px 1fr; column-gap: 18px; align-items: center; padding: 22px 0 20px 26px; }
  .rgrid > div:first-child { padding-left: 0; }
  .rgrid > div + div { border-left: 1px solid var(--line); }
  .rgrid .ri { grid-row: span 2; width: 52px; height: 52px; background: var(--panel); color: var(--blue); padding: 13px; }
  .rgrid b { font: 200 44px/1 'Sarabun', sans-serif; }
  .rgrid b small { font: 500 16px/1 '""" + FONT + """', sans-serif; color: var(--g2); margin-left: 3px; }
  .rgrid b small.pre { margin: 0 3px 0 0; }
  .rgrid span { margin-top: 6px; font-size: 13px; line-height: 1.4; color: var(--g2); }

  /* contact */
  .sv.ct .hd { width: 760px; }
  .tiles { position: absolute; left: 64px; top: 292px; width: 776px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
  .tile { background: var(--panel); padding: 22px 22px 20px; }
  .tile .ti { width: 48px; height: 48px; background: var(--blue); color: #fff; padding: 12px; }
  .tile b { display: block; margin-top: 16px; font-weight: 800; font-size: 17px; }
  .tile span { display: block; margin-top: 4px; font-size: 13px; color: var(--g2); }
  .mailrow { position: absolute; left: 64px; top: 490px; width: 776px; display: flex; align-items: center; gap: 16px;
             padding: 18px 0; border-top: 2px solid var(--tx); border-bottom: 1px solid var(--line); }
  .mailrow .mi { width: 28px; height: 28px; flex: none; color: var(--blue); }
  .mailrow b { font: 600 26px/1 'Sarabun', sans-serif; letter-spacing: .02em; }
  .mailrow b.jp { font: 700 19px/1.3 '""" + FONT + """', sans-serif; letter-spacing: .02em; }
  .mailrow span { margin-left: auto; font-size: 13px; color: var(--g2); }
  .cside { position: absolute; right: 0; top: 0; bottom: 0; width: 376px; background: var(--panel); }
  .cside .cph { height: 452px; background: #5F6B76; overflow: hidden; }
  .cside .cph img { width: 100%; height: 100%; object-fit: cover; object-position: 50% 12%; display: block; }
  .cside .cnm { padding: 28px 32px 0; }
  .cside .cnm b { display: block; font-weight: 700; font-size: 30px; letter-spacing: .06em; }
  .cside .cnm i { display: block; margin-top: 8px; font: 600 13px/1 'Sarabun', sans-serif; font-style: normal; letter-spacing: .16em; color: var(--g2); }
  .cside .cnm em { display: block; margin-top: 14px; font-style: normal; font-weight: 700; font-size: 16px; color: var(--blue); }
  .cside .loc { position: absolute; left: 32px; right: 32px; bottom: 24px; display: flex; align-items: center; gap: 8px;
                padding-top: 12px; border-top: 1px solid var(--line); font-size: 13px; color: var(--g1); }
  .cside .loc .pi { width: 16px; height: 16px; color: var(--blue); }
  .sv.ct .foot { right: 440px; }

  /* client page: three columns of icon tiles */
  .g3 { position: absolute; left: 64px; top: 196px; width: 1152px; display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; }
  .gh { display: flex; align-items: center; gap: 14px; padding-bottom: 12px; border-bottom: 2px solid var(--tx); margin-bottom: 2px; }
  .gico { width: 46px; height: 46px; flex: none; background: var(--blue); color: #fff; padding: 11px; }
  .gh i { display: block; font: 700 11px/1 'Sarabun', sans-serif; font-style: normal; letter-spacing: .22em; color: var(--blue); }
  .gh b { display: block; margin-top: 6px; font-weight: 800; font-size: 19px; }
  .bt { display: flex; align-items: center; gap: 16px; background: var(--panel); padding: 22px 20px; margin-top: 12px; }
  .bt .bi { width: 46px; height: 46px; flex: none; background: #fff; color: var(--blue); padding: 11px; }
  .bt b { display: block; font-weight: 700; font-size: 16px; line-height: 1.3; }
  .bt span { display: block; margin-top: 3px; font-size: 12.5px; line-height: 1.4; color: var(--g2); }
"""


def foot(n, total, label):
    return (f'<div class="foot"><span>TAKAHIRO TATSUMI · <em>{label}</em></span>'
            f'<span>{n:02d} / {total:02d}</span></div>')


def card(num, ic, lab, name, sub, items):
    lis = ''.join(f'<li>{icon(a, "ic li")}<span>{b}</span></li>' for a, b in items)
    return (f'<div class="card"><div class="ctop"><span class="cico">{icon(ic)}</span><span class="cnum">{num}</span></div>'
            f'<div class="clab">{lab}</div><div class="cname">{name}</div><div class="csub">{sub}</div>'
            f'<ul class="citems">{lis}</ul></div>')


def page_services(n, total, label):
    return f'''<section class="slide light sv">
  <div class="hd">
    <div class="kicker">SERVICES · <span>できること</span></div>
    <h1 class="ttl">御社の「タイ現地担当」になります。</h1>
    <p class="lead">市場リサーチから営業、フォロー、現地パートナーの管理まで。日本語でまとめて対応します。</p>
  </div>
  <div class="cards">
    {card('01', 'target', 'SALES', '営業支援', '市場リサーチから商談まで', [
        ('search', '市場リサーチ・ヒアリング'),
        ('calendar-check', 'アポイント取得・営業代行<sup>※</sup>'),
        ('handshake', '商談同席・交渉')])}
    {card('02', 'heart-handshake', 'CRM', '関係づくり・フォロー', '契約後も、長く続く関係へ', [
        ('message-circle', '商談後のフォロー窓口'),
        ('scale', '日タイ間の期待値調整'),
        ('file-text', '定期的な進捗報告')])}
    {card('03', 'network', 'PARTNER', '現地パートナー・外注管理', 'タイ側の実務を、まとめて管理', [
        ('users', '協力会社・外注先の選定・手配'),
        ('map-pin', '現地視察・代理訪問'),
        ('clipboard-check', '進行管理・タイ語書類の確認')])}
  </div>
  <div class="note">{icon('info', 'ic ni')}<span>※ 営業代行は、当方で市場リサーチを実施した案件に限り承ります。</span></div>
  {foot(n, total, label)}
</section>'''


def step(ic, num, title, sub, key=False):
    cls = 'step key' if key else 'step'
    return f'<div class="{cls}"><div class="sico">{icon(ic)}</div><div class="sn">STEP {num}</div><b>{title}</b><span>{sub}</span></div>'


def page_flow(n, total, label):
    return f'''<section class="slide light sv">
  <div class="hd">
    <div class="kicker">HOW I WORK · <span>進め方</span></div>
    <h1 class="ttl">調べてから、売る。</h1>
    <p class="lead">まず現地の声を集めてから、確度の高い相手にアプローチします。</p>
  </div>
  <div class="flow">
    {step('messages-square', '01', 'ヒアリング', 'ご要望・目標の確認')}
    {step('search', '02', '市場リサーチ', '現地での聞き取り・調査', key=True)}
    {step('handshake', '03', '営業・商談', 'アポイント・同席・交渉')}
    {step('heart-handshake', '04', 'フォロー', '関係維持・期待値の調整')}
    {step('file-text', '05', 'ご報告', '日本語で定期的に報告')}
  </div>
  <div class="res">
    <div class="rh"><b>実績</b><span>TRACK RECORD</span></div>
    <div class="rgrid">
      <div><span class="ri">{icon('calendar')}</span><b>7<small>年</small></b><span>日タイ間の実務経験</span></div>
      <div><span class="ri">{icon('folder-check')}</span><b><small class="pre">約</small>150<small>件</small></b><span>案件の進行管理（2024年）</span></div>
      <div><span class="ri">{icon('trending-up')}</span><b>114<small>%</small></b><span>チームの売上目標達成率（2024年）</span></div>
    </div>
  </div>
  {foot(n, total, label)}
</section>'''


def tile(ic, title, sub):
    return f'<div class="tile"><div class="ti">{icon(ic)}</div><b>{title}</b><span>{sub}</span></div>'


def page_contact(n, total, label, contact):
    if contact:
        row = f'{icon("mail", "ic mi")}<b>{contact}</b><span>メールでお気軽にどうぞ</span>'
    else:
        row = f'{icon("mail", "ic mi")}<b class="jp">本資料の送付元まで、お気軽にご連絡ください。</b>'
    return f'''<section class="slide light sv ct">
  <div class="hd">
    <div class="kicker">CONTACT · <span>お問い合わせ</span></div>
    <h1 class="ttl">まずは30分、<br>無料でご相談ください。</h1>
    <p class="lead">タイでの営業やパートナー探しのお悩みを、お気軽にお聞かせください。</p>
  </div>
  <div class="tiles">
    {tile('video', 'オンライン', '日本からでもOK')}
    {tile('gift', '初回30分 無料', '費用はかかりません')}
    {tile('languages', '日本語・タイ語', 'どちらでも対応')}
  </div>
  <div class="mailrow">{row}</div>
  <div class="cside">
    <div class="cph"><img src="assets/proposer.png" alt="辰巳 貴廣"></div>
    <div class="cnm"><b>辰巳 貴廣</b><i>TAKAHIRO TATSUMI</i><em>日タイ事業コーディネーター</em></div>
    <div class="loc">{icon('map-pin', 'ic pi')}<span>タイ・バンコク</span></div>
  </div>
  {foot(n, total, label)}
</section>'''


def document(title, contact, pages, css_extra=''):
    return f'''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<title>{title}</title>
<link rel="stylesheet" href="fonts/fonts.css">
<link rel="stylesheet" href="fonts/service-ja.css">
<style>{CSS}{css_extra}</style>
</head>
<body>
{profile_page(contact)}
{chr(10).join(pages)}
</body>
</html>
'''


def write(name, html):
    (HERE / name).write_text(html, encoding='utf-8')
    print('wrote', name)


def build_general():
    label, contact = 'サービス紹介資料', own_contact()
    write('service_ja.html', document('辰巳 貴廣 — サービス紹介資料', contact, [
        page_services(2, 4, label), page_flow(3, 4, label), page_contact(4, 4, label, contact)]))


def build_font():
    """Subset Noto Sans JP (200-800) to the characters used in every service_ja*.html, plus ASCII."""
    text = ''
    for f in sorted(HERE.glob('service_ja*.html')):
        body = f.read_text(encoding='utf-8')
        body = re.sub(r'<(style|svg)\b.*?</\1>', ' ', body, flags=re.S)
        text += re.sub(r'<[^>]+>', ' ', body)
    # printable ASCII too, as in profile-ja.woff2, so Latin in Japanese text uses the same font as page 1
    chars = ''.join(sorted({c for c in text if ord(c) > 127} | {chr(i) for i in range(0x21, 0x7f)}))
    url = ('https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@200..800&text='
           + urllib.parse.quote(chars))
    ua = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36'
    css = subprocess.run(['curl', '-sSf', '-A', ua, url], capture_output=True, text=True, check=True).stdout
    src = re.search(r'url\((https://[^)]+)\)', css).group(1)
    subprocess.run(['curl', '-sSf', '-A', ua, '-o', str(HERE / 'fonts' / 'service-ja.woff2'), src], check=True)
    (HERE / 'fonts' / 'service-ja.css').write_text(
        "@font-face {\n  font-family: '" + FONT + "';\n  font-style: normal;\n  font-weight: 200 800;\n"
        "  src: url(service-ja.woff2) format('woff2');\n}\n", encoding='utf-8')
    print(f'font subset: {len(chars)} characters')


if __name__ == '__main__':
    build_general()
    if '--font' in sys.argv:
        build_font()
