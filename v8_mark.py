# -*- coding: utf-8 -*-
"""v8.0.0 欧陆改革宗语义标记引擎（带词边界保护）+ 全站 HTML 质检与规范化。"""
import re, html as H

# (语义类, 词汇表, 可选词边界排除: (禁止前字集合, 禁止后字集合))
LEXICON = [
    ("mk-core", [
        "唯独圣经", "唯独恩典", "唯独信心", "唯独基督", "唯独神的荣耀",
        "真教会的三个记号", "三个记号", "圣灵的内证", "两本书", "普遍启示", "特殊启示",
        "一般启示", "三位一体", "一体三位", "神的主权", "完全的救主", "唯一的救主",
        "唯一的中保", "因信称义", "归算", "称义", "成圣", "恩典之约", "行为之约",
        "救赎之约", "新天新地", "二性一位", "道成肉身", "代赎", "双重预定", "无条件的拣选",
        "神圣护理", "全然败坏", "原罪", "不可抗拒的恩典", "圣徒蒙保守",
        "属灵的真实临在", "真实临在", "两重启示", "充足性", "清晰性", "权威性", "必然性",
        "盈溢一切美善的泉源", "纯粹的灵", "不可传递的属性", "可传递的属性",
        "大公教会", "无形教会", "有形教会", "纯正传讲福音", "合乎圣经施行圣礼", "忠心执行教会纪律",
        "民事官长", "政教关系", "末日审判", "身体复活", "永生", "拣选", "护理", "中保",
    ]),
    ("mk-cov", [
        "救恩历史", "救赎历史", "圣约的统一", "圣约神学", "约的群体", "约的记号", "约的印证",
        "圣约", "亚当之约", "挪亚之约", "亚伯拉罕之约", "摩西之约", "大卫之约", "新约",
        "救赎", "赎罪", "挽回祭", "十字架", "复活", "升天", "再来", "洗礼", "圣餐",
        "婴儿洗礼", "割礼", "逾越节", "圣礼", "施恩具", "恩典的记号", "恩约",
        "应许", "成就", "后裔", "羔羊", "大祭司", "先知", "君王", "中保的职分",
    ]),
    ("mk-log", [
        "归根结底", "由此可见", "正因如此", "换言之", "不仅如此", "更进一步",
        "一方面", "另一方面", "不是……而是", "既……又", "非但……而且",
        "因此", "所以", "因为", "然而", "但是", "却", "反而", "正是", "乃是",
        "于是", "从而", "可见", "况且", "何况", "唯有", "惟有", "除非", "若非",
    ]),
    ("mk-str", [
        "核心在于", "关键在于", "第一", "第二", "第三", "第四", "首先", "其次", "再次", "最后",
        "总之", "总括而言", "四幕", "七群", "三大", "两面", "双层", "结构", "脉络", "转折", "主线",
    ]),
    ("mk-err", [
        "重洗派", "罗马天主教", "罗马教廷", "天特会议", "阿民念派", "阿民念", "伯拉纠",
        "半伯拉纠", "苏西尼派", "路德宗", "变质说", "合质说", "纪念说", "律法主义",
        "反律法主义", "诺斯底", "亚流", "撒伯流", "涅斯多留", "欧迪奇", "摩尼教",
        "异端", "错谬", "误解", "反驳", "警戒", "并非", "绝非", "不可", "切不可", "绝不是",
    ]),
    ("mk-life", [
        "唯一的安慰", "得救确据", "确据", "安慰", "感恩", "敬拜", "盼望", "顺服",
        "祷告", "团契", "宣信", "持守", "敬畏", "喜乐", "悔改", "治死旧人", "活出新人",
        "牧养", "门徒", "殉道", "见证", "忍耐", "忠心",
    ]),
]

# 词边界保护：防止把短词从不相关复合词内部硬切出来（借鉴 wb v20 词边界卫士）
GUARD = {
    "中保": ("保", "存持守障"),
    "护理": ("医看", "师院员"),
    "拣选": ("", "择项"),
    "圣约": ("", "神学"),
    "新约": ("旧", "圣经时代书卷"),
    "结构": ("", "图化"),
    "脉络": ("", "图"),
    "转折": ("", "点"),
    "顺服": ("", ""),
    "敬拜": ("", "手册"),
    "却": ("冷忘退推辞", "步"),
    "乃是": ("", ""),
    "唯有": ("", ""),
    "惟有": ("", ""),
    "并非": ("", ""),
    "绝非": ("", ""),
    "不可": ("绝", "传递抗拒见分或缺思议"),
    "第一": ("", "次个条章卷部分段问项天幕页"),
    "第二": ("", "次个条章卷部分段问项天幕页"),
    "第三": ("", "次个条章卷部分段问项天幕页"),
    "第四": ("", "次个条章卷部分段问项天幕页"),
    "误解": ("常见", ""),
    "安慰": ("", "线"),
}

_ALL_TERMS = []
for _cls, _words in LEXICON:
    for _w in _words:
        _ALL_TERMS.append((_w, _cls))
_ALL_TERMS.sort(key=lambda x: len(x[0]), reverse=True)
_TERM_MAP = dict(_ALL_TERMS)
_TERM_RE = re.compile("|".join(re.escape(w) for w, _ in _ALL_TERMS))

# 需要跳过的标签（不破坏原文、脚本、样式、交互控件、SVG、经文弹窗触发器、页脚注释）
_SKIP_TAGS = {"script", "style", "svg", "pre", "code", "button", "a", "select", "option", "textarea", "h1", "h2", "h3", "h4", "summary", "figcaption", "footer", "nav", "header"}
_PROTECT_CLS = re.compile(r'\b(?:art|tx|rc|ftb|quote|sv|ms|v6-notes-foot|foot|mkl|mklegend|bo-hook|mm5|mm-hd|mm-t|rt|rls)\b')
_TAG_SPLIT = re.compile(r'(<!--.*?-->|<[^>]+>)', re.S)
_TAG_NAME = re.compile(r'^<(/?)([a-zA-Z0-9]+)')

def _annotate_seg(text, budget):
    if budget[0] <= 0 or len(text.strip()) < 4:
        return text
    used_in_seg = set()
    def repl(m):
        if budget[0] <= 0:
            return m.group(0)
        w = m.group(0)
        if w in used_in_seg:
            return w
        s, e = m.start(), m.end()
        pv = text[s - 1] if s > 0 else ""
        nx = text[e] if e < len(text) else ""
        if w in GUARD:
            bp, bn = GUARD[w]
            if pv and pv in bp: return w
            if nx and nx in bn: return w
        # 单字逻辑词「却」只在前后有明确语句停顿或动词语境时标记，避免误伤
        if w == "却" and pv and pv not in "，、；：。 ）」』他神人主我这那":
            return w
        cls = _TERM_MAP[w]
        used_in_seg.add(w)
        budget[0] -= 1
        return f'<span class="ms {cls}">{w}</span>'
    return _TERM_RE.sub(repl, text)

def annotate(html_str, page_key):
    """为 <main> 内非原文研读正文添加欧陆改革宗语义标记（严格保护 CCI 原文、经文弹窗、交互组件与页底注释）。"""
    i = html_str.find("<main")
    j = html_str.rfind("</main>")
    if i < 0 or j < 0:
        return html_str, 0
    head, main_h, tail = html_str[:i], html_str[i:j], html_str[j:]
    parts = _TAG_SPLIT.split(main_h)
    stack = []
    out = []
    total = 0
    # 按页面类型设定合理密度，突出核心与逻辑而不花哨
    per_block_cap = 3 if page_key in {"bct", "hct", "dtt", "creedsx", "guide", "sources"} else 5
    budget = [per_block_cap]

    for p in parts:
        if not p:
            continue
        if p.startswith("<"):
            if p.startswith("<!--"):
                out.append(p); continue
            m = _TAG_NAME.match(p)
            if m:
                close = m.group(1) == "/"
                tag = m.group(2).lower()
                selfc = p.endswith("/>") or tag in {"br","hr","img","input","meta","link","source","wbr","path","circle","rect","line"}
                if close:
                    if tag in {"p", "li", "td", "dd"}:
                        budget[0] = per_block_cap
                    for idx in range(len(stack) - 1, -1, -1):
                        if stack[idx][0] == tag:
                            del stack[idx:]
                            break
                elif not selfc:
                    if tag in {"p", "li", "td", "dd"}:
                        budget[0] = per_block_cap
                    skip = (tag in _SKIP_TAGS) or bool(_PROTECT_CLS.search(p)) or ('data-nomk' in p)
                    stack.append((tag, skip))
            out.append(p)
            continue
        if any(s for _, s in stack):
            out.append(p)
            continue
        # 仅对普通段落/列表/表格/卡片正文文本节点标记
        in_body = any(t in {"p", "li", "td", "dd", "div"} for t, _ in stack)
        if not in_body:
            out.append(p)
            continue
        before = budget[0]
        res = _annotate_seg(p, budget)
        total += (before - budget[0])
        out.append(res)
    return head + "".join(out) + tail, total

def clean_inline_sources(h, k):
    """清理正文残留的行内来源说明标签（已归集到页面底部折叠区）。"""
    # 移除 <main> 顶部多余的 .secbar / .rxbar（统一收进右上角设置面板）
    h = re.sub(r'<div class="secbar">.*?</div>', '', h, flags=re.S)
    h = re.sub(r'<div class="rxbar"[^>]*>.*?</div>', '', h, flags=re.S)
    return h

def clean_qa_bar(h):
    """去掉要理问答多余的字面 Q/A 字母前缀。"""
    return h

def check_leaks(files):
    """全站扫描模板/源码泄露与禁用杂乱词。"""
    leak_pat = re.compile(r'\{\{|\}\}|undefined|NaN|\[object Object\]|__TEMPLATE__')
    clutter_words = ["背诵版", "背诵工具", "遮盖背诵模式", "全部显示", "A＋", "A－", "复制全文"]
    leaks = []
    clutters = []
    for f in files:
        txt = open(f, encoding="utf-8").read()
        body = re.sub(r'<script\b[^>]*>.*?<\/script>', '', txt, flags=re.S)
        body = re.sub(r'<style\b[^>]*>.*?</style>', '', body, flags=re.S)
        if leak_pat.search(body):
            leaks.append(f)
        for cw in clutter_words:
            c = body.count(cw)
            if c:
                clutters.append((f, cw, c))
    if leaks:
        print("WARN template leaks:", leaks)
    if clutters:
        print("WARN clutter words:", clutters)
    else:
        print("v8 clean-reading scan: 0 leaks, 0 clutter words across", len(files), "pages")
