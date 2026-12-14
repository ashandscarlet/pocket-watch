import functools
import http.server
import os
import threading

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "screenshots")
os.makedirs(OUT, exist_ok=True)

handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{server.server_port}/"

try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        # Desktop
        pg = b.new_page(viewport={"width": 1280, "height": 800})
        pg.goto(url, wait_until="networkidle")
        pg.wait_for_timeout(1200)
        pg.screenshot(path=f"{OUT}/watch-desktop.png")
        pg.close()
        # Charm 480x480, Ivory finish
        pg = b.new_page(viewport={"width": 480, "height": 480})
        pg.goto(url, wait_until="networkidle")
        pg.wait_for_timeout(1200)
        pg.screenshot(path=f"{OUT}/watch-charm.png")
        # Charm Midnight finish, after a double-tap
        pg.mouse.click(240, 240)
        pg.wait_for_timeout(90)
        pg.mouse.click(240, 240)
        pg.wait_for_timeout(700)
        pg.screenshot(path=f"{OUT}/watch-charm-midnight.png")
        pg.close()
        b.close()
finally:
    server.shutdown()
print("done:", sorted(os.listdir(OUT)))
