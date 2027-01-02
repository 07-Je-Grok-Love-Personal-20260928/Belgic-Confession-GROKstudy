# -*- coding: utf-8 -*-
"""v6.0 重构：分组顶栏导航（参照 whole-bible-study）、全站注释/图例归底、行内冗余元注清理。"""
import re, html as H

# 与 PAGES / #toc 100% 同步的六组顶部导航（编号 1.1 ~ 6.2，同时对应第 1~14 部分）
NAV_GROUPS = [
    ("①", "📜", "BC", [
        ("1.1", "index", "📜", "37 条总览", "首页 · 五模式记忆图 · 37 条精炼速查与核心要义"),
        ("1.2", "bc_study", "📖", "37 条深析", "逐条六面深读 · 圣经神学 · 圣约 · 对手 · 互参"),
    ]),
    ("②", "🔍", "专题", [
        ("2.1", "bible", "📖", "圣经神学", "救恩史四幕 · 九约 · 八条圣经神学主线 · 经文版图"),
        ("2.2", "topics", "🔍", "专题深析", "三条战线 · 两本书 · 真教会三记号 · 第36条 · 难点"),
        ("2.3", "compare", "🔗", "三项联合对比", "BC × HC × Dort 体裁、问题、对照矩阵与签署"),
        ("2.4", "westminster", "⚖️", "威斯敏斯特对照", "WCF / WLC / WSC 十五个主题次级对照"),
    ]),
    ("③", "🗺️", "背景", [
        ("3.1", "hist", "⏳", "历史背景", "德布利 · 1561 处境 · 时间线 · 文化区域 · 狱中书信"),
        ("3.2", "atlas", "🗺️", "实景地图集", "13 张成对地图：离线示意图 + 多源实时底图"),
    ]),
    ("④", "📚", "相信", [
        ("4.1", "bct", "📜", "比利时信条原文", "37 条 CCI 逐字全文 · 朗读与经文弹窗"),
        ("4.2", "hct", "🕯️", "海德堡要理问答", "52 主日 129 问 CCI 逐字全文 · 五模式记忆图"),
        ("4.3", "dtt", "🛡️", "多特信经", "五项教义 63 条目 CCI 逐字全文 · 五模式记忆图"),
        ("4.4", "creedsx", "🕊️", "三大普世信经", "使徒 · 尼西亚 · 亚他那修 CCI 逐字全文"),
    ]),
    ("⑤", "🧠", "记忆", [
        ("5.1", "memory", "🧠", "记忆背诵中心", "七群口诀 · 37 钩子 · 翻卡 · 间隔复习 · 25 题自测"),
    ]),
    ("⑥", "🧭", "资料", [
        ("6.1", "guide", "🧭", "学习导览", "学习路线 · 阅读进度 · 视觉与互动工具说明"),
        ("6.2", "sources", "🗂️", "来源与说明", "CCI 逐字出处 · 参考网站 · 版本与核对方法"),
    ]),
]

def topbar_html(cur, FILE, V):
    groups = []
    for gn, gi, gname, items in NAV_GROUPS:
        is_on = any(k == cur for _, k, _, _, _ in items)
        links = "".join(
            f'<a href="{FILE[k]}" class="{"on" if k == cur else ""}"{" aria-current=page" if k == cur else ""}>'
            f'<span class="pn">{pn}</span>{ico} {H.escape(t)}<small>{H.escape(sub)}</small></a>'
            for pn, k, ico, t, sub in items
        )
        groups.append(
            f'<div class="ng{" on" if is_on else ""}">'
            f'<button type="button" class="ngb" aria-haspopup="true" aria-expanded="false">'
            f'<span class="gn">{gn}</span><span class="gi">{gi}</span><span class="gt">{H.escape(gname)}</span><i>▾</i></button>'
            f'<div class="ndd" role="menu"><b class="ndh">{gn} {H.escape(gname)}</b>{links}</div></div>'
        )
    return (
        f'<header class="top" id="topbar">'
        f'<button type="button" class="ibtn" id="tocBtnTop" title="目录 显示/隐藏" aria-label="目录 显示或隐藏">☰</button>'
        f'<nav class="nav" aria-label="主导航">{"".join(groups)}</nav>'
        f'<button type="button" class="ibtn cfg-btn" id="cfgBtn" title="主题配色、笔记标记、圣经来源与阅读设置" aria-label="外观与阅读设置" aria-haspopup="dialog" aria-expanded="false">🎨</button>'
        f'</header>'
    )

# 仅清理非原文区的冗余括号元标签，绝不触碰 CCI 原文区（.art/.tx/.rc/.ftb/.quote/blockquote）
_META_PARENS = [
    (re.compile(r'（非s*CCIs*原文）'), ''),
    (re.compile(r'（本站学习标题）'), ''),
    (re.compile(r'（可核对）'), ''),
    (re.compile(r'（已核对）'), ''),
    (re.compile(r'（次要比较）'), ''),
    (re.compile(r'（核心页）'), ''),
    (re.compile(r'（默认折叠）'), ''),
    (re.compile(r'（见s*d{1,2}.d{1,2}）'), ''),
    (re.compile(r'（详见s*d{1,2}.d{1,2}）'), ''),
]

_PROTECT_OPEN = re.compile(r'<(?:section|div|blockquote)[^>]*class="[^"]*(?:art|tx|rc|ftb|quote)[^"]*"[^>]*>', re.I)

def clean_inline(h):
    """在非 CCI 逐字原文区域清理干扰阅读的冗余括号元说明。"""
    # 保护 <script>, <style>, <svg>, 以及逐字原文区块：仅对普通 <p>, <th>, <td>, <li>, <h1..h4>, <figcaption> 中的非原文段落清理
    # 更安全的方式：按原文保护类分段，跳过 <section class="...tx..."> / <div class="ftb"> / <div class="quote"> / <blockquote>
    out = []
    pos = 0
    # 简单可靠地跳过原文容器（.ftb, .quote, blockquote）与 <pre>/<script>/<style>
    skip_re = re.compile(
        r'(<(?:script|style|pre|blockquote)[^>]*>.*?</(?:script|style|pre|blockquote)>'
        r'|<div class="(?:ftb|quote)[^"]*">.*?</div>'
        r'|<section class="[^"]*(?:art|tx)[^"]*"[^>]*>.*?</section>)',
        re.S | re.I
    )
    for m in skip_re.finditer(h):
        seg = h[pos:m.start()]
        for pat, rep in _META_PARENS:
            seg = pat.sub(rep, seg)
        out.append(seg)
        out.append(m.group(0))
        pos = m.end()
    tail = h[pos:]
    for pat, rep in _META_PARENS:
        tail = pat.sub(rep, tail)
    out.append(tail)
    return "".join(out)

def consolidate_notes(h, k):
    """将全页所有图例、配色说明、PDF 注释说明、辅助阅读提示条统一移至页面最底部（pager 之前），绝不打断正文阅读。"""
    collected = []

    def _pull(pat, label=None):
        nonlocal h
        def _rep(m):
            blk = m.group(0)
            collected.append(blk)
            return ""
        h = pat.sub(_rep, h)

    # 1. 笔记标记图例 .mklegend（支持嵌套 <div>）
    def _pull_div(cls_pat):
        nonlocal h
        pat = re.compile(r'<div class="[^"]*\b' + cls_pat + r'\b[^"]*"[^>]*>')
        while True:
            m = pat.search(h)
            if not m: break
            depth = 1; i = m.end()
            for tm in re.finditer(r'<(/?)div\b[^>]*>', h[i:]):
                depth += -1 if tm.group(1) else 1
                if depth == 0:
                    end = i + tm.end()
                    collected.append(h[m.start():end])
                    h = h[:m.start()] + h[end:]
                    break
            else:
                break
    _pull_div('mklegend')
    # 2. 顶部辅助展开提示条 .secbar
    _pull(re.compile(r'<div class="secbar">.*?</div>', re.S))
    # 3. PDF 差异未计入说明 .pdfnote
    _pull(re.compile(r'<p class="pdfnote">.*?</p>', re.S))
    # 4. 正文中的颜色约定/读法/图例/一般史料说明 call note 框（只抽取元说明，不抽神学正文）
    meta_note_re = re.compile(
        r'<div class="call note"><b>📌 说明</b>(?:(?!</?div).)*?'
        r'(?:颜色约定|读法：|一般史料常见说法|仅作入门对照|来源与版权见|本站的学习材料|逐字收录自|辅助内容|未计入差异|页边经文旁注).*?</div>',
        re.S
    )
    _pull(meta_note_re)
    # 5. 移除旧的 .ptabs（已被顶部 .top 分组导航栏取代）
    h = re.sub(r'<nav class="ptabs"[^>]*>.*?</nav>', '', h, flags=re.S)

    # 构造统一底部注释与图例说明区（每页最底部、pager 之前）
    base_note = (
        '<p class="pn-base">本页经文引用支持点击弹出<strong>中文和合本修订版（2010）</strong>经文，再次点击即可关闭；'
        '三项联合信条与三大普世信经原文均逐字取自 <a href="https://ccifellowship.org/books/book-of-praise" target="_blank" rel="noopener">CCI《赞美手册》中文版</a>，'
        '其余神学讲解、结构图与比较表为本站欧陆改革宗研读辅助材料。</p>'
    )
    inner = "".join(collected) + base_note
    block = (
        '<section class="page-notes" id="notes-bottom" aria-label="本页注释、图例与颜色说明">'
        '<details class="pn-d"><summary><span>📌 本页注释、图例与颜色说明</span>'
        '<small>点击展开查看标记开关、配色图例与编辑说明</small></summary>'
        f'<div class="pn-body">{inner}</div></details></section>'
    )
    # 插入在 <nav class="pager" 之前
    pm = h.find('<nav class="pager"')
    if pm != -1:
        h = h[:pm] + block + h[pm:]
    else:
        fm = h.find('<footer class="foot"')
        if fm != -1:
            h = h[:fm] + block + h[fm:]
    return h

def post(h, k):
    h = clean_inline(h)
    h = re.sub(r'<details class="mkdefs"\s+open>', '<details class="mkdefs">', h)
    h = consolidate_notes(h, k)
    return h
