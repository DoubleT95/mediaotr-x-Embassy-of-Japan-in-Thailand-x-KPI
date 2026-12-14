#!/usr/bin/env python3
"""General business version of the service deck (5 pages), in designs A and B (see service_ja_pages.py):
profile, services, approach (PDCA balance), how I work, availability.

  python3 service_ja_biz.py          # writes service_ja_biz_a.html and service_ja_biz_b.html
  python3 service_ja_biz.py --font   # also rebuilds the font subset (see service_ja.py)

Page 1 shows the contact address from the profile page.
"""
import sys
import service_ja as s
import service_ja_pages as p

LABEL = 'サービス紹介資料'
TITLE = '辰巳 貴廣 — サービス紹介資料'
TOTAL = 5


def build():
    p.build('service_ja_biz', TITLE, s.own_contact(), [
        p.page_services(2, TOTAL, LABEL), p.page_approach(3, TOTAL, LABEL), p.page_flow(4, TOTAL, LABEL),
        p.page_hours(5, TOTAL, LABEL, ['現地視察・代理訪問', '展示会・イベントの現場'])])


if __name__ == '__main__':
    build()
    if '--font' in sys.argv:
        s.build_font()
