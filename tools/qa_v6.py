# -*- coding: utf-8 -*-
import os, sys, re, threading, http.server, socketserver
from playwright.sync_api import sync_playwright

os.chdir("/workspace/bcsite")
PAGES = ["index.html","bible.html","hist.html","atlas.html","topics.html","compare.html",
         "westminster.html","bct.html","hct.html","dtt.html","creedsx.html","memory.html","guide.html","sources.html"]
THEMES = ["night","dawn","forest","ocean","grape","parch"]

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

httpd = socketserver.TCPServer(("127.0.0.1", 0), QuietHandler)
port = httpd.server_address[1]
threading.Thread(target=httpd.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{port}/"

fails = []
def chk(ok, msg):
    if not ok:
        fails.append(msg)
        print("FAIL:", msg)

os.makedirs("/tmp/v6shots", exist_ok=True)

def parse_rgb(s):
    if not s or s == "transparent": return None
    m = re.match(r"rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?\)", s)
    if not m: return None
    a = float(m.group(4)) if m.group(4) is not None else 1.0
    return (int(m.group(1)), int(m.group(2)), int(m.group(3)), a)

def lum(rgb):
    def ch(v):
        v /= 255.0
        return v/12.92 if v <= 0.03928 else ((v+0.055)/1.055)**2.4
    return 0.2126*ch(rgb[0]) + 0.7152*ch(rgb[1]) + 0.0722*ch(rgb[2])

def cr(fg, bg):
    l1, l2 = lum(fg), lum(bg)
    return (max(l1,l2)+0.05)/(min(l1,l2)+0.05)

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(viewport={"width": 1366, "height": 900})
    pg = ctx.new_page()
    js_errs = []
    pg.on("pageerror", lambda e: js_errs.append(str(e)))

    for f in PAGES:
        pg.goto(BASE + f, wait_until="domcontentloaded")
        pg.wait_for_timeout(120)
        res = pg.evaluate("""() => {
          const nb = document.getElementById("notes-bottom");
          const outside = [];
          for (const sel of [".mklegend", ".secbar", ".pdfnote"]) {
            for (const el of document.querySelectorAll(sel)) {
              if (!nb || !nb.contains(el)) outside.push(sel);
            }
          }
          const topLinks = [...document.querySelectorAll("header.top .ndd a")].map(a => a.getAttribute("href"));
          const tocL1 = document.querySelectorAll("#toc .tk1").length;
          return { hasNb: !!nb, outside, topCount: topLinks.length, tocL1 };
        }""")
        chk(res["hasNb"], f"{f}: missing #notes-bottom")
        chk(len(res["outside"]) == 0, f"{f}: notes/legends outside #notes-bottom: {res['outside']}")
        chk(res["topCount"] == 14 and res["tocL1"] == 14, f"{f}: topbar({res['topCount']}) vs tocL1({res['tocL1']}) mismatch")

    pg.goto(BASE + "index.html", wait_until="domcontentloaded")
    pg.wait_for_timeout(180)
    ng_count = pg.locator("header.top .ngb").count()
    chk(ng_count == 6, f"Expected 6 topbar groups, got {ng_count}")
    for i in range(ng_count):
        pg.locator("header.top .ngb").nth(i).click()
        pg.wait_for_timeout(60)
        ov = pg.evaluate("""(i) => {
          const g = document.querySelectorAll("header.top .ng")[i];
          const m = g.querySelector(".ndd");
          const r = m.getBoundingClientRect();
          return { open: g.classList.contains("open"), left: r.left, right: r.right, iw: innerWidth };
        }""", i)
        chk(ov["open"] and ov["left"] >= 0 and ov["right"] <= ov["iw"] + 1, f"Topbar group {i} overflow/not open: {ov}")
    pg.keyboard.press("Escape")

    for lv in ["1", "2", "3", "9"]:
        pg.locator(f'.toclv button[data-lv="{lv}"]').click()
        pg.wait_for_timeout(60)
        st = pg.evaluate("""() => ({
          l1open: document.querySelectorAll("#toc .tk1.open").length,
          l2open: document.querySelectorAll("#toc .tk2.open").length
        })""")
        if lv == "1": chk(st["l1open"] == 0 and st["l2open"] == 0, f"TOC lv1 failed: {st}")
        elif lv == "2": chk(st["l1open"] == 14 and st["l2open"] == 0, f"TOC lv2 failed: {st}")
        elif lv in ("3", "9"): chk(st["l1open"] == 14 and st["l2open"] > 0, f"TOC lv{lv} failed: {st}")

    for f, mmid in [("index.html","mm-bc37"),("hct.html","mm-hc52"),("dtt.html","mm-dort"),("creedsx.html","mm-creeds")]:
        pg.goto(BASE + f, wait_until="domcontentloaded")
        pg.wait_for_timeout(120)
        for m in ["grid","full","bands","thread","quiz"]:
            pg.locator(f"#{mmid} .mm-tab[data-mm-mode=\"{m}\"]").click()
            pg.wait_for_timeout(40)
            vis = pg.evaluate("""([id, m]) => {
              const p = document.querySelector('#' + id + ' .mm-p[data-mm-p=' + m + ']');
              return p && !p.hidden && p.getBoundingClientRect().height > 20;
            }""", [mmid, m])
            chk(vis, f"{f} #{mmid} mode {m} not visible")
        pg.locator(f"#{mmid} .mk").first.click()
        pg.wait_for_timeout(40)
        rev = pg.evaluate(f"() => document.querySelector('#{mmid} .mk').classList.contains('rev')")
        chk(rev, f"{f} #{mmid} mode quiz card did not reveal")
        pg.locator(f"#{mmid} .mm-tab[data-mm-mode=\"grid\"]").click()
        pg.wait_for_timeout(40)

    pg.goto(BASE + "topics.html", wait_until="domcontentloaded")
    pg.wait_for_timeout(180)
    for tid in ["tp-twobooks","tp-marks","tp-art36","tp-daily"]:
        chk(pg.locator(f"#{tid}").count() == 1, f"topics.html missing new topic #{tid}")
    sv = pg.locator("#tp-twobooks .sv").first
    chk(sv.count() == 1, "tp-twobooks has no clickable .sv scripture ref")
    if sv.count() == 1:
        sv.scroll_into_view_if_needed()
        sv.click()
        pg.wait_for_timeout(150)
        pop_ok = pg.evaluate("() => { const p = document.getElementById('svpop'); return p && !p.hidden && p.textContent.length > 20; }")
        chk(pop_ok, "tp-twobooks scripture popover failed to open")
        sv.click()

    contrast_issues = []
    for th in THEMES:
        for f in ["index.html", "topics.html"]:
            pg.goto(BASE + f, wait_until="domcontentloaded")
            pg.evaluate(f"() => document.documentElement.setAttribute('data-theme', '{th}')")
            pg.wait_for_timeout(80)
            samples = pg.evaluate("""() => {
              const bodyBg = getComputedStyle(document.body).backgroundColor;
              const sels = ["h1","h2","p",".card p",".mt span",".mm-tab.on","header.top .brand b","header.top .ng.on .ngb",".sv",".tp-svg text"];
              const out = [];
              for (const s of sels) {
                const el = document.querySelector(s);
                if (!el) continue;
                const cs = getComputedStyle(el);
                let bg = cs.backgroundColor;
                let cur = el.parentElement;
                while ((!bg || bg === "rgba(0, 0, 0, 0)" || bg === "transparent") && cur) {
                  bg = getComputedStyle(cur).backgroundColor;
                  cur = cur.parentElement;
                }
                const fg = el.tagName.toLowerCase() === "text" ? cs.fill : cs.color;
                out.push({s, fg, bg: bg || bodyBg, bodyBg});
              }
              return out;
            }""")
            for sm in samples:
                fg = parse_rgb(sm["fg"])
                bg = parse_rgb(sm["bg"]) or parse_rgb(sm["bodyBg"])
                bb = parse_rgb(sm["bodyBg"])
                if not fg or not bg: continue
                if bg[3] < 0.95 and bb:
                    a = bg[3]
                    bg = (int(bg[0]*a + bb[0]*(1-a)), int(bg[1]*a + bb[1]*(1-a)), int(bg[2]*a + bb[2]*(1-a)), 1.0)
                ratio = cr(fg, bg)
                if ratio < 4.2:
                    contrast_issues.append(f"{th}/{f} {sm['s']}: ratio={ratio:.2f} fg={sm['fg']} bg={sm['bg']}")
    print(f"Contrast audit across 6 themes: {len(contrast_issues)} low-contrast samples")
    for ci in contrast_issues[:15]:
        print("  LOW CONTRAST:", ci)
    chk(len(contrast_issues) == 0, f"Contrast issues: {len(contrast_issues)}")

    pg.goto(BASE + "index.html", wait_until="domcontentloaded")
    pg.evaluate("() => document.documentElement.setAttribute('data-theme', 'night')")
    pg.wait_for_timeout(150)
    pg.screenshot(path="/tmp/v6shots/index-1366-night.png")
    pg.evaluate("() => document.documentElement.setAttribute('data-theme', 'dawn')")
    pg.wait_for_timeout(120)
    pg.screenshot(path="/tmp/v6shots/index-1366-dawn.png")

    pg.goto(BASE + "topics.html#tp-twobooks", wait_until="domcontentloaded")
    pg.evaluate("() => document.documentElement.setAttribute('data-theme', 'dawn')")
    pg.wait_for_timeout(150)
    pg.screenshot(path="/tmp/v6shots/topics-1366-dawn.png")

    ctx_m = br.new_context(viewport={"width": 390, "height": 844})
    pgm = ctx_m.new_page()
    pgm.goto(BASE + "index.html", wait_until="domcontentloaded")
    pgm.evaluate("() => document.documentElement.setAttribute('data-theme', 'night')")
    pgm.wait_for_timeout(150)
    pgm.screenshot(path="/tmp/v6shots/index-390-night.png")
    pgm.goto(BASE + "hct.html", wait_until="domcontentloaded")
    pgm.evaluate("() => document.documentElement.setAttribute('data-theme', 'parch')")
    pgm.wait_for_timeout(150)
    pgm.screenshot(path="/tmp/v6shots/hct-390-parch.png")

    chk(len(js_errs) == 0, f"JS errors: {js_errs}")
    br.close()

httpd.shutdown()
print(f"QA_V6 DONE: {len(fails)} failures")
sys.exit(1 if fails else 0)