#!/usr/bin/env python3
"""BMSG version of the service deck (5 pages): the general pages plus one page on
growing HANA's fan base in Thailand.

  python3 service_ja_bmsg.py          # writes service_ja_bmsg.html
  python3 service_ja_bmsg.py --font   # also rebuilds the font subset (see service_ja.py)

This version carries no contact address unless SERVICE_CONTACT is set in the environment.
Without it, page 1 shows the name and the contact page asks readers to reply to the sender.
"""
import os, sys
import service_ja as s

LABEL = 'サービス紹介資料（BMSG様向け）'


def col(ic, lab, name, tiles):
    ts = ''.join(f'<div class="bt"><span class="bi">{s.icon(a)}</span><div><b>{b}</b><span>{c}</span></div></div>'
                 for a, b, c in tiles)
    return (f'<div><div class="gh"><span class="gico">{s.icon(ic)}</span>'
            f'<div><i>{lab}</i><b>{name}</b></div></div>{ts}</div>')


def page_bmsg(n, total):
    return f'''<section class="slide light sv">
  <div class="hd">
    <div class="kicker">FOR BMSG · <span>ご支援内容</span></div>
    <h1 class="ttl">タイでのファン拡大を、売上につなげる。</h1>
    <p class="lead">HANAのタイ展開を、現地から支えます。</p>
  </div>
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
        ('megaphone', 'インフルエンサー起用', 'タイ人インフルエンサーの選定・管理'),
        ('clapperboard', 'イベント運営・撮影', 'タイのパートナー・撮影クルーと'),
        ('scale', '契約まわりのサポート', '法律事務所のご紹介・書類の確認')])}
  </div>
  <div class="note">{s.icon('info', 'ic ni')}<span>※ 出演・スポンサーの営業は、市場リサーチ後に進めます。</span>{s.icon('info', 'ic ni')}<span>契約書の作成・法的判断は、法律事務所が担当します。</span></div>
  {s.foot(n, total, LABEL)}
</section>'''


def build():
    contact = os.environ.get('SERVICE_CONTACT') or None
    s.write('service_ja_bmsg.html', s.document('辰巳 貴廣 — サービス紹介資料（BMSG様向け）', contact, [
        s.page_services(2, 5, LABEL), page_bmsg(3, 5), s.page_flow(4, 5, LABEL), s.page_contact(5, 5, LABEL, contact)]))


if __name__ == '__main__':
    build()
    if '--font' in sys.argv:
        s.build_font()
