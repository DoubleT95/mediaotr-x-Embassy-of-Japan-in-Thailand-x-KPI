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


def build():
    p.build('service_ja_bmsg', TITLE, None, [
        p.page_services(2, TOTAL, LABEL),
        p.page_ent(3, TOTAL, LABEL, 'FOR BMSG', 'ご支援内容', 'HANAのタイ展開を、現地から支えます。'),
        p.page_approach(4, TOTAL, LABEL), p.page_flow(5, TOTAL, LABEL),
        p.page_hours(6, TOTAL, LABEL, ['現地視察・代理訪問', 'イベント・公演の現場'])])


if __name__ == '__main__':
    build()
    if '--font' in sys.argv:
        s.build_font()
