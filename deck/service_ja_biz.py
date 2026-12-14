#!/usr/bin/env python3
"""General business version of the service deck, v02 (6 pages), in design A (see service_ja_pages.py):
profile, services, support for the entertainment industry, approach (PDCA balance), how I work, availability.

  python3 service_ja_biz.py          # writes service_ja_biz_a.html
  python3 service_ja_biz.py --font   # also rebuilds the font subset (see service_ja.py)

Page 1 shows the contact address from the profile page. No page names a client.
"""
import sys
import service_ja as s
import service_ja_pages as p

LABEL = 'サービス紹介資料'
TITLE = '辰巳 貴廣 — サービス紹介資料'
TOTAL = 6


def build():
    p.build('service_ja_biz', TITLE, s.own_contact(), [
        p.page_services(2, TOTAL, LABEL),
        p.page_ent(3, TOTAL, LABEL, 'FOR ENTERTAINMENT', 'エンタメ業界向け', 'アーティストのタイ展開を、現地から支えます。'),
        p.page_approach(4, TOTAL, LABEL), p.page_flow(5, TOTAL, LABEL),
        p.page_hours(6, TOTAL, LABEL, ['現地視察・代理訪問', '展示会・イベントの現場'])], designs=('a',))


if __name__ == '__main__':
    build()
    if '--font' in sys.argv:
        s.build_font()
