import glob, os
from playwright.sync_api import sync_playwright
exe = glob.glob("/root/.cache/ms-playwright/chromium-*/chrome-linux*/chrome")[0]
os.makedirs('/root/socrates-folio/pv',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=exe,args=["--no-sandbox","--disable-dev-shm-usage"])
    pg=b.new_page(viewport={"width":1240,"height":877},device_scale_factor=1)
    pg.goto("file:///root/socrates-folio/index.html",wait_until="load"); pg.wait_for_timeout(2500)
    pages=pg.query_selector_all(".page")
    print("pages",len(pages))
    for i,el in enumerate(pages,1):
        el.screenshot(path=f"/root/socrates-folio/pv/p{i}.png")
        print(i, os.path.getsize(f"/root/socrates-folio/pv/p{i}.png")//1024,"KB")
    b.close()
