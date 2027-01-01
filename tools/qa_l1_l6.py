#!/usr/bin/env python3
"""Playwright verification for v5.3 L1-L6 optimizations."""
import os, sys
from playwright.sync_api import sync_playwright

BASE = "file://" + os.path.abspath(".") + "/"
errs = []

def chk(cond, msg):
    if not cond:
        errs.append(msg)
        print("FAIL:", msg)
    else:
        print("OK:", msg)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])

    # L1: hist.html film year-labeled progress bar + sentence-by-sentence fade-in subtitles
    ctx = b.new_context(viewport={"width": 390, "height": 844})
    pg = ctx.new_page()
    pg.goto(BASE + "hist.html")
    pg.wait_for_timeout(400)
    pg.locator(".film5").scroll_into_view_if_needed()
    pg.wait_for_timeout(200)
    yrs = pg.locator(".film5 .f5yr")
    chk(yrs.count() == 6, f"L1: 6 year markers on film progress bar (got {yrs.count()})")
    yr_texts = [yrs.nth(i).inner_text().strip() for i in range(yrs.count())]
    chk(yr_texts == ["1561", "1562", "1566", "1567", "1567.5.31", "1619"], f"L1: exact 6 years {yr_texts}")
    yrs.nth(2).click()
    pg.wait_for_timeout(200)
    chk("on" in (yrs.nth(2).get_attribute("class") or ""), "L1: clicking 1566 year marker activates shot 3")
    chk("done" in (yrs.nth(0).get_attribute("class") or "") and "done" in (yrs.nth(1).get_attribute("class") or ""), "L1: earlier years marked done")
    lines = pg.locator(".film5 .f5c.on .f5line")
    chk(lines.count() >= 3, f"L1: shot 3 has sentence-by-sentence subtitle lines (got {lines.count()})")
    anim = lines.nth(1).evaluate("el => getComputedStyle(el).animationName")
    chk(anim == "f5sub", f"L1: subtitle line uses fade-in animation f5sub (got {anim})")
    ctx.close()

    # L2: bible.html 1.7 clickable book bars -> BC article list with valid links
    ctx = b.new_context(viewport={"width": 1280, "height": 900})
    pg = ctx.new_page()
    pg.goto(BASE + "bible.html#bb-scrmap")
    pg.wait_for_timeout(400)
    bars = pg.locator(".v5bar .b5[data-bk]")
    chk(bars.count() == 12, f"L2: 12 clickable book bars (got {bars.count()})")
    bars.nth(0).click()
    pg.wait_for_timeout(200)
    panel = pg.locator("#v5bk-panel")
    chk(panel.is_visible(), "L2: clicking 1st book bar opens BC article panel")
    chk(bars.nth(0).get_attribute("aria-expanded") == "true", "L2: aria-expanded=true on active bar")
    links0 = panel.locator("a.v5bk-a")
    cnt0 = links0.count()
    href0 = links0.nth(0).get_attribute("href") if cnt0 else ""
    chk(cnt0 >= 10 and href0.startswith("bc_study.html#bx-"), f"L2: 1st book lists {cnt0} BC articles with valid link {href0}")
    # Switch to 2nd book
    bars.nth(1).click()
    pg.wait_for_timeout(200)
    chk(bars.nth(0).get_attribute("aria-expanded") == "false" and bars.nth(1).get_attribute("aria-expanded") == "true", "L2: clicking 2nd book switches panel")
    cnt1 = panel.locator("a.v5bk-a").count()
    chk(cnt1 >= 10, f"L2: 2nd book lists {cnt1} BC articles")
    # Click 2nd book again to collapse
    bars.nth(1).click()
    pg.wait_for_timeout(150)
    chk(not panel.is_visible(), "L2: clicking active bar again collapses panel")
    ctx.close()

    # L3: index.html mobile 2-col entry cards + Continue Reading banner
    ctx = b.new_context(viewport={"width": 390, "height": 844})
    pg = ctx.new_page()
    pg.goto(BASE + "guide.html")
    pg.wait_for_timeout(300)
    cols = pg.evaluate("""() => {
      const s = [...document.querySelectorAll('.steps .step')].slice(0, 2).map(e => e.getBoundingClientRect());
      return { sameRow: Math.abs(s[0].top - s[1].top) < 8, leftDiff: s[1].left > s[0].right - 2 };
    }""")
    chk(cols["sameRow"] and cols["leftDiff"], f"L3: mobile 390px .steps renders in 2 columns ({cols})")
    # Visit hist.html#hs-film, then return to index.html
    pg.goto(BASE + "hist.html#hs-film")
    pg.wait_for_timeout(300)
    pg.goto(BASE + "index.html")
    pg.wait_for_timeout(300)
    rbox = pg.locator("#resume-box")
    chk(rbox.is_visible(), "L3: Continue Reading banner visible on index.html after visiting hist.html")
    rlink = rbox.locator("a.resume-go").get_attribute("href")
    chk(rlink and rlink.startswith("hist.html"), f"L3: Continue Reading links to {rlink}")
    ctx.close()

    # L4: Print styles + beforeprint expansion + source attribution
    ctx = b.new_context(viewport={"width": 1280, "height": 900})
    pg = ctx.new_page()
    pg.goto(BASE + "index.html")
    pg.wait_for_timeout(400)
    pg.emulate_media(media="print")
    pg.evaluate("window.dispatchEvent(new Event('beforeprint'))")
    pg.wait_for_timeout(200)
    pr = pg.evaluate("""() => {
      const bg = getComputedStyle(document.body).backgroundColor;
      const col = getComputedStyle(document.body).color;
      const toc = getComputedStyle(document.getElementById('toc')).display;
      const tabs = getComputedStyle(document.querySelector('header.top')).display;
      const attr = getComputedStyle(document.querySelector('.print-attr')).display;
      const closed = document.querySelectorAll('main details:not([open])').length;
      const templates = document.querySelectorAll('main template.lz').length;
      return { bg, col, toc, tabs, attr, closed, templates };
    }""")
    chk(pr["bg"] == "rgb(255, 255, 255)" and pr["col"] == "rgb(17, 17, 17)", f"L4: print white bg & dark text ({pr['bg']}, {pr['col']})")
    chk(pr["toc"] == "none" and pr["tabs"] == "none", f"L4: print hides TOC & top nav ({pr['toc']}, {pr['tabs']})")
    chk(pr["attr"] == "block", f"L4: print shows source attribution ({pr['attr']})")
    chk(pr["closed"] == 0 and pr["templates"] == 0, f"L4: beforeprint expands all details & templates (closed={pr['closed']}, templates={pr['templates']})")
    ctx.close()

    # L5: Keyboard page navigation (ArrowRight/ArrowLeft) + shortcut help (?) + input guard
    ctx = b.new_context(viewport={"width": 1280, "height": 900})
    pg = ctx.new_page()
    pg.goto(BASE + "bible.html")
    pg.wait_for_timeout(300)
    # Open shortcut help with '?'
    pg.keyboard.press("?")
    pg.wait_for_timeout(150)
    km = pg.locator("#kb-modal")
    chk(km.is_visible() and "←" in km.inner_text() and "→" in km.inner_text(), "L5: '?' opens shortcut help listing ← / →")
    # While modal open, ArrowRight should NOT navigate
    pg.keyboard.press("ArrowRight")
    pg.wait_for_timeout(150)
    chk("bible.html" in pg.url, "L5: ArrowRight ignored while shortcut modal is open")
    pg.keyboard.press("Escape")
    pg.wait_for_timeout(150)
    chk(not km.is_visible(), "L5: Esc closes shortcut help modal")
    # Focus an input (TOC search) -> ArrowRight should NOT navigate
    inp = pg.locator("#tkq")
    if inp.count():
        inp.focus()
        pg.keyboard.press("ArrowRight")
        pg.wait_for_timeout(150)
        chk("bible.html" in pg.url, "L5: ArrowRight ignored when focused in input")
        inp.evaluate("el => el.blur()")
    # ArrowRight navigates to hist.html
    with pg.expect_navigation():
        pg.keyboard.press("ArrowRight")
    chk("hist.html" in pg.url, f"L5: ArrowRight navigated from bible.html to {os.path.basename(pg.url)}")
    # ArrowLeft navigates back to bible.html
    pg.wait_for_timeout(200)
    with pg.expect_navigation():
        pg.keyboard.press("ArrowLeft")
    chk("bible.html" in pg.url, f"L5: ArrowLeft navigated from hist.html to {os.path.basename(pg.url)}")
    ctx.close()

    # L6: atlas.html horizontal scroll hint + right fade at 390px, hides at scroll end, no page overflow
    ctx = b.new_context(viewport={"width": 390, "height": 844})
    pg = ctx.new_page()
    pg.goto(BASE + "atlas.html")
    pg.wait_for_timeout(400)
    l6 = pg.evaluate("""() => {
      const fig = document.querySelector('figure.sche');
      const sc = fig.querySelector('.sche-sc');
      const hint = fig.querySelector('.sch-hint');
      const before = { can: fig.classList.contains('can-scroll'), end: fig.classList.contains('at-end'), op: parseFloat(getComputedStyle(hint).opacity), text: hint.textContent.trim(), sw: document.documentElement.scrollWidth, vw: document.documentElement.clientWidth };
      sc.scrollLeft = sc.scrollWidth;
      sc.dispatchEvent(new Event('scroll'));
      const after = { can: fig.classList.contains('can-scroll'), end: fig.classList.contains('at-end') };
      return { before, after };
    }""")
    chk(l6["before"]["can"] and not l6["before"]["end"] and l6["before"]["text"] == "← 左右滑动 →", f"L6: mobile atlas sche shows scroll hint & fade ({l6['before']})")
    chk(l6["before"]["sw"] <= l6["before"]["vw"] + 1, f"L6: no page-level horizontal overflow (sw={l6['before']['sw']} vw={l6['before']['vw']})")
    chk(l6["after"]["end"], f"L6: scrolling to end marks at-end and hides fade/hint ({l6['after']})")
    ctx.close()

    b.close()

print(f"L1-L6 QA DONE: {len(errs)} failures")
sys.exit(1 if errs else 0)
