#!/usr/bin/env python3
"""BMSG version of the service deck, v03 (6 pages), in designs A and B (see service_ja_pages.py):
profile, services, support for BMSG, approach (PDCA balance), how I work, availability.

  python3 service_ja_bmsg.py          # writes service_ja_bmsg_a.html and service_ja_bmsg_b.html
  python3 service_ja_bmsg.py --font   # also rebuilds the font subset (see service_ja.py)

This version carries no contact address: page 1 shows the name instead.
"""
import sys
import service_ja as s
import service_ja_pages as p

LABEL = 'サービス紹介資料（BMSG様向け）'
TITLE = '辰巳 貴廣 — サービス紹介資料（BMSG様向け）'
TOTAL = 6
icon, foot = s.icon, s.foot


def page_bmsg(n):
    def col(ic, lab, name, tiles):
        ts = ''.join(f'<div class="ett"><span class="bi">{icon(a)}</span><div class="tx"><b>{b}</b><span>{c}</span></div></div>'
                     for a, b, c in tiles)
        return (f'<div><div class="eth"><span class="gi">{icon(ic)}</span>'
                f'<div class="tx"><i>{lab}</i><b>{name}</b></div></div>{ts}</div>')
    return f'''<section class="slide light sv">
  {p.head('FOR BMSG', 'ご支援内容', 'タイでのファン拡大を、売上につなげる。', 'HANAのタイ展開を、現地から支えます。')}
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
  {p.note('※ 出演・スポンサーの営業は、市場リサーチ後に進めます。', '契約書の作成・法的判断は、法律事務所が担当します。')}
  {foot(n, TOTAL, LABEL)}
</section>'''


def build():
    p.build('service_ja_bmsg', TITLE, None, [
        p.page_services(2, TOTAL, LABEL), page_bmsg(3), p.page_approach(4, TOTAL, LABEL), p.page_flow(5, TOTAL, LABEL),
        p.page_hours(6, TOTAL, LABEL, ['現地視察・代理訪問', 'イベント・公演の現場'])])


if __name__ == '__main__':
    build()
    if '--font' in sys.argv:
        s.build_font()
