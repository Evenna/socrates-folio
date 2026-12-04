#!/usr/bin/env python3
"""Render /root/socrates-folio/index.html to PDF (A4 landscape, print media)."""
import glob, os
from playwright.sync_api import sync_playwright

exe = glob.glob("/root/.cache/ms-playwright/chromium-*/chrome-linux*/chrome")[0]
OUT = "/root/socrates-folio/socrates-folio.pdf"

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=exe, args=["--no-sandbox", "--disable-dev-shm-usage"])
    pg = b.new_page(viewport={"width": 1240, "height": 877}, device_scale_factor=2)
    pg.goto("file:///root/socrates-folio/index.html", wait_until="load")
    pg.wait_for_timeout(2500)
    pg.emulate_media(media="print")
    pg.wait_for_timeout(800)
    pg.pdf(path=OUT, width="297mm", height="210mm", print_background=True,
           margin={"top": "0", "right": "0", "bottom": "0", "left": "0"}, prefer_css_page_size=False)
    print(OUT, os.path.getsize(OUT))
    b.close()