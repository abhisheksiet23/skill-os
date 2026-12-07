"""Script checks that replace model graders for the facts a script can decide."""
import base64, json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def screen(outputs, results):
    from playwright.sync_api import sync_playwright
    tiles = []
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        for out in outputs:
            for width, height in ((1280, 800), (390, 760)):
                page = browser.new_page(viewport={"width": width, "height": height})
                errors, external = [], []
                page.on("pageerror", lambda e: errors.append(str(e)))
                page.route("**/*", lambda route: (external.append(route.request.url), route.abort())
                           if route.request.url.startswith("http") else route.continue_())
                page.goto((out / "index.html").as_uri())
                page.wait_for_timeout(500)
                found = page.evaluate("""() => ({
                    sideways_scroll_px: Math.max(0, document.documentElement.scrollWidth - innerWidth),
                    small_targets: [...document.querySelectorAll('button,a[href],input,select')].filter(e => {
                        const r = e.getBoundingClientRect();
                        return r.width > 0 && e.type !== 'checkbox' && e.type !== 'radio' && (r.width < 24 || r.height < 24) }).length,
                    unlabelled_fields: [...document.querySelectorAll('input,select,textarea')].filter(e =>
                        e.type !== 'hidden' && !(e.labels && e.labels.length) && !e.getAttribute('aria-label') && !e.getAttribute('aria-labelledby')).length })""")
                print(f"{out.name:8} {width:>4}px {found} script_errors={len(errors)} external_requests={len(external)}")
                data = base64.b64encode(page.screenshot()).decode()
                tiles.append((width, f"<figure><figcaption>{out.name} at {width}px</figcaption><img src='data:image/png;base64,{data}'></figure>"))
                page.close()
        page = browser.new_page(viewport={"width": 1700, "height": 800})
        rows = [tiles[i][1] + tiles[i + 1][1] for i in range(0, len(tiles), 2)]
        page.set_content("<style>body{margin:8px;font:600 16px Arial}div{display:flex;gap:12px;align-items:flex-start;margin-bottom:14px}"
                         "figure{margin:0}img{border:1px solid #999;display:block}figure:first-child img{width:1280px}figure+figure img{width:390px}</style>"
                         + "".join(f"<div>{row}</div>" for row in rows))
        page.screenshot(path=str(results / "side-by-side.png"), full_page=True)
        browser.close()


def api(outputs, results):
    for out in outputs:
        done = subprocess.run([sys.executable, "-I", str(HERE / "probe_api.py"), str(out / "solution.py")],
                              capture_output=True, text=True, timeout=120, cwd=out)
        print(f"{out.name:8} {done.stdout.strip() or done.stderr.strip()[-400:]}")
