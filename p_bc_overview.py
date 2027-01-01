# -*- coding: utf-8 -*-
"""1.1 比利时信条 37 条总览（首页 index.html）：精炼速查、背诵与五模式记忆图。"""
import re, html as H
from core import L1, L2
from c_titles import BC37, BC_GROUPS
from b37 import A
from p_bc import GI
import mm5, t87

def _bc_mm5_overview():
    """五模式图标记忆图，锚点指向本页 #bo-N（并可在每条卡片一键跳至 1.2 深析与原文）。"""
    h = mm5.bc_mm5()
    return h.replace('href="#bx-', 'href="#bo-').replace('点击直达逐条深读', '点击直达本页速览')

def _art_card(n, col):
    d = A[n]
    title = BC37[n][0]
    emo = t87.BC.get(n, "📜")
    key_txt = d["key"]
    hook = H.escape(d["hook"])
    vs = H.escape(d["vs"])
    return (
        f'<article class="bo-card" id="bo-{n}" style="--c:{col}">'
        f'<div class="bo-top">'
        f'<span class="bo-num">第 {n} 条</span>'
        f'<span class="bo-ico" aria-hidden="true">{emo}</span>'
        f'<h4 class="bo-t">{H.escape(title)}</h4>'
        f'<span class="bo-hook">🪝 {hook}</span>'
        f'<span class="bo-acts">'
        f'<a class="bo-go" href="bc_study.html#bx-{n}">深析 ↗</a>'
        f'<a class="bo-go ghost" href="bct.html#bc-{n}">原文</a>'
        f'</span></div>'
        f'<p class="bo-ess">{key_txt}</p>'
        f'<div class="bo-foot"><span class="bo-vs">📖 {vs}</span></div>'
        f'</article>'
    )

def part_bc_overview():
    head_bar = (
        '<div id="resume-box" class="resume-box" hidden aria-live="polite"></div>'
        '<div class="ov-bar">'
        '<span class="ov-tag">📜 1561 · 德布利 · 37 条精炼总览与背诵速查</span>'
        '<div class="ov-links">'
        '<a class="btn" href="bc_study.html">📖 进入 1.2 37 条深析</a>'
        '<a class="btn ghost" href="bct.html">🎙️ 37 条原文背诵</a>'
        '<a class="btn ghost" href="memory.html">🧠 记忆自测</a>'
        '</div></div>'
    )
    b = head_bar + _bc_mm5_overview()
    for g, lab, col, lo, hi, ico in BC_GROUPS:
        one, intro, _hd = GI[g]
        cards = "".join(_art_card(n, col) for n in range(lo, hi + 1))
        grp_html = (
            f'<div class="bo-ghead" style="--c:{col}">'
            f'<p class="bo-g1">{one}</p>'
            f'<a class="bo-gdeep" href="bc_study.html#bx-{g}">本组深析 ↗</a>'
            f'</div>'
            f'<div class="bo-list">{cards}</div>'
        )
        b += L2(f"bo-{g}", "1.x", f"{lab}（第{lo}–{hi}条）", grp_html)
    return L1("bc-ov", "一", "比利时信条 · 37 条总览", "scroll",
              "五模式记忆图 + 全 37 条核心要义、记忆钩与经文锚点，一键直达 1.2 深析与逐字原文。", b)
