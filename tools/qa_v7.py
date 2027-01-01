# -*- coding: utf-8 -*-
"""v7.0.0 专项自动化核验 + 4 张核验截图生成。"""
import os, sys, glob, json
from playwright.sync_api import sync_playwright

PAGES = [
    "index.html", "bc_study.html", "bible.html", "topics.html", "compare.html",
    "westminster.html", "hist.html", "atlas.html", "bct.html", "hct.html",
    "dtt.html", "creedsx.html", "memory.html", "guide.html", "sources.html"
]
MKS = ["pastel", "ink", "pill", "editorial", "pen", "typo", "morandi", "flash", "rubric", "glow", "off"]
THEMES = ["night", "dawn", "jade", "ocean", "grape", "parch"]
BLOCK = ("tile.openstreetmap", "basemaps.cartocdn", "arcgisonline", "opentopomap", "openstreetmap.fr", "openstreetmap.de", "autonavi")
os.makedirs("shots", exist_ok=True)

fails = []
checks = 0
def chk(cond, msg):
    global checks
    checks += 1
    if not cond:
        fails.append(msg)
        print("FAIL:", msg)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    ctx = b.new_context(viewport={"width": 1440, "height": 900})
    pg = ctx.new_page()
    pg.route("**/*", lambda r: r.abort() if any(k in r.request.url for k in BLOCK) else r.continue_())
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))

    # 1. Check all 15 pages on desktop (1440px)
    total_ms = 0
    for f in PAGES:
        pg.goto("file://" + os.path.abspath(f))
        pg.wait_for_timeout(250)
        info = pg.evaluate("""() => {
            const top = document.getElementById('topbar');
            const brand = top ? top.querySelector('.brand') : null;
            const navBtns = [...document.querySelectorAll('header.top .ngb .gt')].map(e => e.textContent.trim());
            const foot = document.querySelector('footer.foot');
            const footHasV = foot && foot.textContent.includes('v20261231-7.0');
            const topHasV = top && top.textContent.includes('v20261231-7.0');
            const hero = document.querySelectorAll('header.hero, .bchero').length;
            const nb = !!document.getElementById('notes-bottom');
            const toc = document.getElementById('toc');
            const tocHasCheck = toc ? toc.textContent.includes('✅') || [...toc.querySelectorAll('[data-e]')].some(a => a.getAttribute('data-e') === '✅') : false;
            const thmm = document.getElementById('thmm');
            const thmmDir = thmm ? getComputedStyle(thmm).flexDirection : '';
            const tocbtn = document.getElementById('tocbtn');
            const tocbtnInThm = !!(tocbtn && tocbtn.closest('#thmm'));
            const tocbtnText = tocbtn ? tocbtn.textContent.trim() : '';
            const msCount = document.querySelectorAll('main .ms').length;
            // Full-width check on main paragraphs
            const mainEl = document.getElementById('main');
            const mw = mainEl ? mainEl.getBoundingClientRect().width : 0;
            const narrowPs = [...document.querySelectorAll('main p')].filter(p => {
                const cs = getComputedStyle(p);
                return cs.maxWidth && cs.maxWidth !== 'none' && parseFloat(cs.maxWidth) < 820;
            }).length;
            // Inline summary check
            const badSum = [...document.querySelectorAll('details > summary')].filter(s => {
                const cs = getComputedStyle(s);
                return !cs.display.includes('flex');
            }).length;
            const sw = document.documentElement.scrollWidth;
            const vw = document.documentElement.clientWidth;
            return {brand: !!brand, navBtns, footHasV, topHasV, hero, nb, tocHasCheck, thmmDir, tocbtnInThm, tocbtnText, msCount, narrowPs, badSum, sw, vw};
        }""")
        total_ms += info["msCount"]
        chk(not info["brand"], f"{f}: topbar still has .brand")
        chk(info["navBtns"] == ["BC", "专题", "背景", "相信", "记忆", "资料"], f"{f}: nav titles {info['navBtns']}")
        chk(info["footHasV"] and not info["topHasV"], f"{f}: version badge placement foot={info['footHasV']} top={info['topHasV']}")
        chk(info["hero"] == 0, f"{f}: still has hero banner ({info['hero']})")
        chk(info["nb"], f"{f}: missing #notes-bottom")
        chk(not info["tocHasCheck"], f"{f}: #toc contains ✅")
        chk(info["thmmDir"] == "column", f"{f}: #thmm flexDirection is {info['thmmDir']}")
        chk(info["tocbtnInThm"] and info["tocbtnText"] == "", f"{f}: #tocbtn not icon-only in #thmm ({info['tocbtnInThm']}, '{info['tocbtnText']}')")
        chk(info["narrowPs"] == 0, f"{f}: {info['narrowPs']} paragraphs have narrow max-width")
        chk(info["badSum"] == 0, f"{f}: {info['badSum']} summaries not flex")
        chk(info["sw"] <= info["vw"] + 1, f"{f}@1440: overflow {info['sw']} > {info['vw']}")

    chk(total_ms >= 1500, f"total semantic marks too low: {total_ms}")

    # 2. Check no Q/A prefixes on hct.html
    pg.goto("file://" + os.path.abspath("hct.html"))
    pg.wait_for_timeout(250)
    qa_info = pg.evaluate("""() => {
        const q = document.querySelector('h4.qh.qq');
        const a = document.querySelector('p.qa');
        const qb = q ? getComputedStyle(q, '::before').content : 'none';
        const ab = a ? getComputedStyle(a, '::before').content : 'none';
        const qaleg = document.querySelectorAll('.qaleg').length;
        return {qb, ab, qaleg};
    }""")
    chk(qa_info["qb"] in ("none", '""') and qa_info["ab"] in ("none", '""') and qa_info["qaleg"] == 0, f"hct.html still has Q/A prefixes: {qa_info}")

    # 3. Screenshot 1: v7-home-mark.png (index.html, pastel marking, desktop 1440)
    pg.goto("file://" + os.path.abspath("index.html"))
    pg.wait_for_timeout(350)
    pg.evaluate("document.documentElement.setAttribute('data-theme','night');document.documentElement.setAttribute('data-mks','pastel')")
    pg.wait_for_timeout(200)
    pg.screenshot(path="shots/v7-home-mark.png", full_page=False)

    # 4. Test all 11 marking styles on bc_study.html + Screenshot 2: v7-study-mark-switcher.png
    pg.goto("file://" + os.path.abspath("bc_study.html") + "#bx-1")
    pg.wait_for_timeout(400)
    def open_mks():
        if not pg.evaluate("document.getElementById('thm').classList.contains('open')"):
            pg.click("#thmb")
            pg.wait_for_timeout(150)
        pg.click("#mksbtn")
        pg.wait_for_timeout(120)
    open_mks()
    for m in MKS:
        pg.click(f'[data-mks-set="{m}"]')
        pg.wait_for_timeout(60)
        cur = pg.evaluate("document.documentElement.getAttribute('data-mks')")
        chk(cur == m, f"marking style {m} failed (got {cur})")
        if m != MKS[-1]:
            open_mks()
    # Test M shortcut
    pg.keyboard.press("m")
    pg.wait_for_timeout(80)
    chk(pg.evaluate("document.documentElement.getAttribute('data-mks')") == "pastel", "M shortcut did not cycle off -> pastel")
    # Open switcher with 'pill' style active for Screenshot 2
    open_mks()
    pg.click('[data-mks-set="pill"]')
    pg.wait_for_timeout(120)
    open_mks()
    pg.wait_for_timeout(180)
    pg.screenshot(path="shots/v7-study-mark-switcher.png", full_page=False)
    pg.keyboard.press("Escape")

    # 5. Theme-adaptive Mermaid check in dawn & night + Screenshot 4: v7-diagram-dawn.png
    pg.goto("file://" + os.path.abspath("bible.html") + "#bb-cov")
    pg.wait_for_timeout(450)
    for th in ("night", "dawn"):
        pg.evaluate(f"document.documentElement.setAttribute('data-theme','{th}')")
        pg.wait_for_timeout(200)
        mmd = pg.evaluate("""() => {
            const svgs = [...document.querySelectorAll('.mmd5 svg')];
            const badEdges = [...document.querySelectorAll('.mmd5 svg path.flowchart-link, .mmd5 svg .edgePath path')].filter(p => getComputedStyle(p).fill !== 'none').length;
            return {n: svgs.length, badEdges};
        }""")
        chk(mmd["n"] >= 1 and mmd["badEdges"] == 0, f"bible.html mermaid {th}: {mmd}")
    # Scroll to first .mmd5 in dawn theme and capture screenshot
    pg.evaluate("const el=document.querySelector('.mmd5'); if(el) el.scrollIntoView({block:'center',behavior:'instant'});")
    pg.wait_for_timeout(250)
    pg.screenshot(path="shots/v7-diagram-dawn.png", full_page=False)

    # 6. Mobile 375px & 360px top nav + auto-hide TOC + Screenshot 3: v7-mobile-topnav.png
    for mw in (360, 375):
        mctx = b.new_context(viewport={"width": mw, "height": 812}, is_mobile=True, has_touch=True)
        mpg = mctx.new_page()
        mpg.route("**/*", lambda r: r.abort() if any(k in r.request.url for k in BLOCK) else r.continue_())
        mpg.goto("file://" + os.path.abspath("index.html"))
        mpg.wait_for_timeout(350)
        mob = mpg.evaluate("""() => {
            const nav = document.querySelector('header.top nav.nav');
            const btns = [...document.querySelectorAll('header.top .ngb')];
            const vis = btns.filter(b => b.getBoundingClientRect().width > 0 && b.getBoundingClientRect().height > 0).length;
            const tocOpen = window.TK ? TK.isOpen() : false;
            const sw = document.documentElement.scrollWidth, vw = document.documentElement.clientWidth;
            return {navVis: !!nav && getComputedStyle(nav).display !== 'none', vis, tocOpen, sw, vw};
        }""")
        chk(mob["navVis"] and mob["vis"] == 6, f"mobile@{mw}: topnav not visible ({mob})")
        chk(not mob["tocOpen"], f"mobile@{mw}: TOC should auto-hide on phone")
        chk(mob["sw"] <= mob["vw"] + 1, f"mobile@{mw}: overflow {mob['sw']} > {mob['vw']}")
        # Click each of the 6 dropdowns and check 0 clipping
        for idx in range(6):
            mpg.locator("header.top .ngb").nth(idx).click()
            mpg.wait_for_timeout(120)
            dd = mpg.evaluate("""(i) => {
                const ng = document.querySelectorAll('header.top .ng')[i];
                const d = ng && ng.querySelector('.ndd');
                if (!d) return {ok:false};
                const r = d.getBoundingClientRect();
                return {ok: ng.classList.contains('open') && r.left >= 0 && r.right <= innerWidth + 1 && r.height > 20, l: Math.round(r.left), r: Math.round(r.right), vw: innerWidth};
            }""", idx)
            chk(dd["ok"], f"mobile@{mw} dropdown {idx}: {dd}")
        if mw == 375:
            # Open 1st dropdown (BC: 1.1 & 1.2) + open 2-dot menu for Screenshot 3
            mpg.locator("header.top .ngb").nth(0).click()
            mpg.wait_for_timeout(180)
            mpg.click("#thmb")
            mpg.wait_for_timeout(200)
            mpg.screenshot(path="shots/v7-mobile-topnav.png", full_page=False)
        mctx.close()

    chk(len(errs) == 0, f"JS pageerrors: {errs}")
    ctx.close()
    b.close()

print(f"qa_v7: {checks} checks, {len(fails)} fails, {total_ms} semantic marks")
sys.exit(1 if fails else 0)
