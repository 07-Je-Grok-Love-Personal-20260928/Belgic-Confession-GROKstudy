# -*- coding: utf-8 -*-
"""v8.0.0 专项自动化核验（Playwright）+ 5 张验证截图。"""
import os, sys, json, threading, functools
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
os.makedirs("shots/v8", exist_ok=True)

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args): pass

srv = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(QuietHandler, directory=ROOT))
PORT = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{PORT}/"

fails = []
def check(cond, msg):
    if not cond:
        fails.append(msg)
        print("FAIL:", msg)
    else:
        print("PASS:", msg)

with sync_playwright() as p:
    browser = p.chromium.launch()

    # 1. Desktop 1440x900: clean first load = light default (dawn 晨曦米白), TOC 3-level & resize, 16 themes, 12+1 marks, 12 palettes, 6 Bible sources
    ctx = browser.new_context(viewport={"width": 1440, "height": 900})
    page = ctx.new_page()
    errs = []
    page.on("pageerror", lambda e: errs.append(str(e)))
    page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)

    page.goto(BASE + "index.html", wait_until="domcontentloaded")
    page.wait_for_timeout(500)

    th0 = page.evaluate("document.documentElement.getAttribute('data-theme')")
    md0 = page.evaluate("document.documentElement.getAttribute('data-mode')")
    check(th0 == "dawn" and md0 == "light", f"Clean first load default light theme: theme={th0}, mode={md0}")

    # Screenshot 1: Desktop default light theme homepage
    page.screenshot(path="shots/v8/01-home-light-default-1440.png")

    # Open top-right settings button (#cfgBtn)
    page.click("#cfgBtn")
    page.wait_for_timeout(200)
    vis = page.evaluate("!document.getElementById('cfgPanel').hidden")
    check(vis, "Top-right #cfgBtn opens #cfgPanel on desktop")

    # Check counts inside #cfgPanel
    counts = page.evaluate("""() => ({
      themes: document.querySelectorAll('[data-v8-th]').length,
      mks: document.querySelectorAll('[data-v8-mks]').length,
      mkp: document.querySelectorAll('[data-v8-mkp]').length,
      bsrc: document.querySelectorAll('[data-v8-bsrc]').length,
      thShaded: [...document.querySelectorAll('[data-v8-th]')].every(b => b.style.getPropertyValue('--th-bg') && b.style.getPropertyValue('--th-tx')),
      noOverflow: document.documentElement.scrollWidth <= window.innerWidth
    })""")
    check(counts["themes"] >= 16, f"Themes count = {counts['themes']} (>=16)")
    check(counts["mks"] >= 13, f"Marking systems count = {counts['mks']} (>=13 incl Off)")
    check(counts["mkp"] >= 12, f"Marking palettes count = {counts['mkp']} (>=12)")
    check(counts["bsrc"] >= 5, f"Bible sources count = {counts['bsrc']} (>=5)")
    check(counts["thShaded"], "Every theme chip uses its own theme colors as shading")
    check(counts["noOverflow"], "Desktop 1440px #cfgPanel open: 0 horizontal overflow")

    # Switch through all 16 themes
    th_keys = page.evaluate("[...document.querySelectorAll('[data-v8-th]')].map(b=>b.dataset.v8Th)")
    for tk in th_keys:
        page.click(f"[data-v8-th='{tk}']")
    last_th = page.evaluate("document.documentElement.getAttribute('data-theme')")
    check(last_th == th_keys[-1], f"Switched through all {len(th_keys)} themes cleanly (last={last_th})")
    page.click("[data-v8-th='dawn']")

    # Switch tab to Marking (12x12) and test all 13 marking systems & 12 palettes
    page.click("[data-cfg-tab='mk']")
    mk_keys = page.evaluate("[...document.querySelectorAll('[data-v8-mks]')].map(b=>b.dataset.v8Mks)")
    for mk in mk_keys:
        page.click(f"[data-v8-mks='{mk}']")
    check(page.evaluate("document.documentElement.classList.contains('mkoff')"), "Off marking system toggles .mkoff")
    page.click("[data-v8-mks='pulpit']")
    mp_keys = page.evaluate("[...document.querySelectorAll('[data-v8-mkp]')].map(b=>b.dataset.v8Mkp)")
    for mp in mp_keys:
        page.click(f"[data-v8-mkp='{mp}']")
    check(page.evaluate("document.documentElement.getAttribute('data-mkp')") == mp_keys[-1], f"Switched through all {len(mp_keys)} marking palettes")
    page.click("[data-v8-mks='pastel']")
    page.click("[data-v8-mkp='reformed']")

    # Switch tab to Reading & Bible Sources and test all 6 Bible sources + font size/focus
    page.click("[data-cfg-tab='rd']")
    bs_keys = page.evaluate("[...document.querySelectorAll('[data-v8-bsrc]')].map(b=>b.dataset.v8Bsrc)")
    for bs in bs_keys:
        page.click(f"[data-v8-bsrc='{bs}']")
    check(page.evaluate("localStorage.getItem('ui.bsrc')") == bs_keys[-1], f"Switched through all {len(bs_keys)} Bible sources")
    page.click("[data-v8-bsrc='local-rcuv']")
    page.click("[data-v8-fs='lg']")
    check(page.evaluate("document.documentElement.getAttribute('data-fs')") == "lg", "Font size preset applies cleanly")
    page.click("[data-v8-reset]")
    check(page.evaluate("document.documentElement.getAttribute('data-theme')") == "dawn", "Reset restores default dawn theme")
    page.click("[data-cfg-close]")

    # Test left TOC 3-level expansion & horizontal drag-resize on bc_study.html
    page.goto(BASE + "bc_study.html", wait_until="domcontentloaded")
    page.wait_for_timeout(400)
    # Ensure TOC is visible
    page.evaluate("if(window.TK && !window.TK.isOpen()) window.TK.show()")
    page.wait_for_timeout(200)
    for lv in ["1", "2", "3", "9"]:
        btn = page.query_selector(f".toclv button[data-lv='{lv}']")
        if btn: btn.click()
    l3_open = page.evaluate("document.querySelectorAll('#toc .tk-l3').length > 0 && [...document.querySelectorAll('#toc .tk2.open')].length > 0")
    check(l3_open, "Left TOC 3-level expansion works on bc_study.html")

    # Test horizontal drag-resize on #tocgrip
    w_before = page.evaluate("document.getElementById('toc').getBoundingClientRect().width")
    grip = page.query_selector("#tocgrip")
    if grip:
        box = grip.bounding_box()
        if box:
            page.mouse.move(box["x"] + box["width"]/2, box["y"] + box["height"]/2)
            page.mouse.down()
            page.mouse.move(box["x"] + 90, box["y"] + box["height"]/2, steps=6)
            page.mouse.up()
            page.wait_for_timeout(150)
    w_after = page.evaluate("document.getElementById('toc').getBoundingClientRect().width")
    check(w_after > w_before + 30, f"Left TOC drag-resize wider works: {w_before:.0f}px -> {w_after:.0f}px")

    # Test whole-chapter RCUV popover (e.g. 创3 or 结37) on bc_study.html: click to open, click again to close
    chap_el = page.query_selector("span.sv[data-r='创3'], span.sv[data-r='结37'], span.sv[data-r='赛53']")
    check(chap_el is not None, "Whole-chapter citation (创3/结37/赛53) is clickable .sv trigger on bc_study.html")
    if chap_el:
        chap_el.scroll_into_view_if_needed()
        chap_el.click()
        page.wait_for_timeout(600)
        pop_ok = page.evaluate("(()=>{const p=document.getElementById('svpop');return p && !p.hidden && p.querySelectorAll('.svt p').length >= 10 && !p.querySelector('.svmiss')})()")
        check(pop_ok, "Whole-chapter RCUV 2010 popover opens with full chapter verses and 0 missing")
        chap_el.click()
        page.wait_for_timeout(300)
        pop_closed = page.evaluate("document.getElementById('svpop').hidden")
        check(pop_closed, "Clicking same whole-chapter citation again closes popover")

    # Mobile scroll smoothness quick check (390x844) + 4 mobile screenshots
    ctx_m = browser.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    mp = ctx_m.new_page()
    mp.on("pageerror", lambda e: errs.append("mobile:" + str(e)))
    mp.goto(BASE + "index.html", wait_until="domcontentloaded")
    mp.wait_for_timeout(450)

    # Screenshot 2: Mobile 390px settings panel - Themes (16)
    mp.click("#cfgBtn")
    mp.wait_for_timeout(250)
    m_ov1 = mp.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
    check(m_ov1, "Mobile 390px #cfgPanel (Themes tab): 0 horizontal overflow")
    mp.screenshot(path="shots/v8/02-settings-themes-16-390.png")

    # Screenshot 3: Mobile 390px settings panel - Marks (12x12)
    mp.click("[data-cfg-tab='mk']")
    mp.wait_for_timeout(200)
    m_ov2 = mp.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
    check(m_ov2, "Mobile 390px #cfgPanel (Marks 12x12 tab): 0 horizontal overflow")
    mp.screenshot(path="shots/v8/03-settings-marks-12x12-390.png")

    # Screenshot 4: Mobile 390px settings panel - Reading Aids & 6 Bible Sources
    mp.click("[data-cfg-tab='rd']")
    mp.wait_for_timeout(200)
    m_ov3 = mp.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
    check(m_ov3, "Mobile 390px #cfgPanel (Reading & 6 Bible Sources tab): 0 horizontal overflow")
    mp.screenshot(path="shots/v8/04-settings-reading-bible5-390.png")
    mp.click("[data-cfg-close]")

    # Screenshot 5: Mobile 390px whole-chapter RCUV 2010 popover open cleanly
    mp.goto(BASE + "bc_study.html", wait_until="domcontentloaded")
    mp.wait_for_timeout(400)
    m_chap = mp.query_selector("span.sv[data-r='创3'], span.sv[data-r='赛53'], span.sv[data-r='结37']")
    if m_chap:
        m_chap.scroll_into_view_if_needed()
        mp.wait_for_timeout(150)
        m_chap.click()
        mp.wait_for_timeout(600)
        mp.screenshot(path="shots/v8/05-verse-chapter-popover-390.png")
        m_pop_ok = mp.evaluate("(()=>{const p=document.getElementById('svpop');return p && !p.hidden && p.querySelectorAll('.svt p').length >= 10})()")
        check(m_pop_ok, "Mobile 390px whole-chapter RCUV 2010 popover renders cleanly")

    # Mobile scroll smoothness measurement (20 frames)
    avg_dt = mp.evaluate("""() => new Promise(res => {
      let last = performance.now(), dts = [], y = 0;
      function step(now) {
        dts.push(now - last); last = now;
        y += 80; window.scrollTo(0, y);
        if (dts.length < 20) requestAnimationFrame(step);
        else res(dts.slice(2).reduce((a,b)=>a+b,0) / (dts.length - 2));
      }
      requestAnimationFrame(step);
    })""")
    check(avg_dt < 50, f"Mobile scroll smoothness avg frame time = {avg_dt:.1f}ms (<50ms)")
    check(len(errs) == 0, f"Zero JS/console errors during v8 QA (errors={errs})")

    browser.close()
srv.shutdown()
print(f"\n=== QA v8 SUMMARY: {len(fails)} failures ===")
sys.exit(1 if fails else 0)
