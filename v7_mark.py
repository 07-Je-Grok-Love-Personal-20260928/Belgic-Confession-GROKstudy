# -*- coding: utf-8 -*-
"""v7.0.0 欧陆改革宗语义标记引擎 + 全站 HTML 质检与规范化。"""
import re, html as H

LEXICON = [
    ("mk-core", [
        "唯独圣经", "唯独恩典", "唯独信心", "唯独基督", "唯独神的荣耀",
        "真教会的三个记号", "三个记号", "圣灵的内证", "两本书", "普遍启示", "特殊启示",
        "一般启示", "三位一体", "一体三位", "神的主权", "完全的救主", "唯一的救主",
        "唯一的中保", "归算", "因信称义", "称义", "成圣", "恩典之约", "行为之约",
        "救赎之约", "新天新地", "二性一位", "道成肉身", "代赎", "双重预定", "无条件的拣选",
        "拣选", "神圣护理", "护理", "全然败坏", "原罪", "不可抗拒的恩典", "圣徒蒙保守",
        "属灵的真实临在", "真实临在", "两重启示", "充足性", "清晰性", "权威性", "必然性",
        "盈溢一切美善的泉源", "纯粹的灵", "不可传递的属性", "可传递的属性",
        "大公教会", "无形教会", "有形教会", "纯正传讲福音", "合乎圣经施行圣礼", "忠心执行教会纪律",
        "民事官长", "政教关系", "末日审判", "身体复活", "永生",
    ]),
    ("mk-cov", [
        "神的应许", "应许", "后裔", "盟约", "立约", "圣约", "宝血", "十字架", "十架",
        "中保", "大祭司", "先知、祭司、君王", "三重职分", "复活", "升天", "代求",
        "洗礼", "圣洗礼", "圣餐", "印记", "标记与印记", "天国钥匙", "教会纪律",
        "真教会", "福音", "律法", "羔羊", "献祭", "赎罪祭", "救赎", "救恩",
        "重生", "信心", "圣灵", "父、子、圣灵", "基督", "主耶稣", "神国",
    ]),
    ("mk-logic", [
        "非但", "反而", "不仅", "而且", "不是", "而是", "并非", "乃是",
        "虽然", "却", "正如", "照样", "既然", "就", "因为", "所以",
        "因此", "故此", "然而", "可是", "不过", "借着", "藉着", "以致",
        "免得", "唯独", "惟独", "换言之", "也就是说", "可见", "由此可见",
        "从而", "于是", "否则", "除非", "唯有", "惟有",
    ]),
    ("mk-struct", [
        "第一", "第二", "第三", "第四", "第五", "第六", "第七",
        "首先", "其次", "最后", "一方面", "另一方面", "总纲", "根基",
        "果子", "三重", "两面", "两重", "三条战线", "七群", "四幕",
        "核心", "要点", "结构", "脉络", "前提", "结论", "枢纽", "起点", "终点",
    ]),
    ("mk-warn", [
        "绝不能", "绝不可", "绝非", "决不能", "假教会", "异端", "重洗派",
        "罗马天主教", "罗马教会", "人的功德", "加添或删减", "律法主义", "反律主义",
        "阿民念派", "阿民念", "伯拉纠", "半伯拉纠", "亚流派", "撒伯流派", "涅斯多留",
        "欧提克斯", "变质说", "合质说", "纪念说", "功德主义", "偶像崇拜", "拜偶像",
        "错谬", "误读", "偏差", "危险", "不可混同", "不可分开", "定罪", "审判", "无可推诿",
    ]),
    ("mk-action", [
        "甘心乐意", "诚心顺服", "荣耀神", "彼此相爱", "竭力保守", "敬畏神",
        "忠心见证", "心里相信", "口里承认", "归荣耀给神", "感恩", "顺服",
        "祷告", "悔改", "认信", "持守", "敬拜", "赞美", "安息", "确据", "安慰",
    ]),
]

_TERM_ROLE = {}
for role, terms in LEXICON:
    for t in terms:
        if t not in _TERM_ROLE:
            _TERM_ROLE[t] = role
_SORTED_TERMS = sorted(_TERM_ROLE.keys(), key=len, reverse=True)
_LEX_RE = re.compile("|".join(re.escape(t) for t in _SORTED_TERMS))

_SKIP_TAGS = {"script", "style", "svg", "nav", "header", "footer", "a", "button", "summary",
              "h1", "h2", "h3", "h4", "h5", "h6", "code", "pre", "figcaption", "option", "textarea", "input"}
_SKIP_CLASSES = {"art", "tx", "rc", "ftb", "rart", "quote", "refs2", "sv", "ms", "mk-k", "mk-hl",
                 "mk-u", "mk-x", "mk-ref", "mk-d", "toc4", "top", "ndd", "dock5", "mm", "icm",
                 "page-notes", "mkdefs", "mklegend", "bo-hook", "bo-vs", "bo-acts", "n", "n3", "pn"}
_TAG_TOKEN = re.compile(r"(<[^>]+>|[^<]+)")

def _has_skip_class(tag_str):
    m = re.search(r'\bclass="([^"]+)"', tag_str)
    if not m:
        return False
    return bool(set(m.group(1).split()) & _SKIP_CLASSES)

def annotate(html_str, page_key=""):
    mi = html_str.find("<main")
    mj = html_str.rfind("</main>")
    if mi < 0 or mj < 0:
        return html_str, 0
    head, body, tail = html_str[:mi], html_str[mi:mj], html_str[mj:]
    skip_stack = []
    block_seen = set()
    block_cnt = [0]
    total = [0]
    out = []
    BLOCK_RESET = {"p", "li", "td", "dd", "div", "article", "section"}

    for tok in _TAG_TOKEN.findall(body):
        if tok.startswith("<"):
            if tok.startswith("<!--") or tok.startswith("<!"):
                out.append(tok)
                continue
            is_close = tok.startswith("</")
            m = re.match(r"</?([a-zA-Z0-9]+)", tok)
            tag = m.group(1).lower() if m else ""
            is_self = tok.endswith("/>") or tag in {"br", "hr", "img", "input", "meta", "link", "source", "path", "circle", "rect", "line"}
            if tag in BLOCK_RESET:
                block_seen.clear()
                block_cnt[0] = 0
            if is_close:
                if skip_stack and skip_stack[-1] == tag:
                    skip_stack.pop()
            elif not is_self:
                if tag in _SKIP_TAGS or _has_skip_class(tok) or tag == "blockquote":
                    skip_stack.append(tag)
                elif skip_stack and skip_stack[-1] == tag:
                    skip_stack.append(tag)
            out.append(tok)
        else:
            if skip_stack or not tok.strip() or len(tok.strip()) < 2:
                out.append(tok)
                continue
            def repl(m):
                w = m.group(0)
                if w in block_seen or block_cnt[0] >= 8:
                    return w
                role = _TERM_ROLE[w]
                block_seen.add(w)
                block_cnt[0] += 1
                total[0] += 1
                return f'<span class="ms {role}">{w}</span>'
            if re.search(r"[\u4e00-\u9fff]", tok):
                out.append(_LEX_RE.sub(repl, tok))
            else:
                out.append(tok)
    return head + "".join(out) + tail, total[0]

_INLINE_SRC_PATTERNS = [
    (re.compile(r"（ccifellowship\.org\s*原文[^）]*）"), ""),
    (re.compile(r"（逐字取自\s*ccifellowship\.org[^）]*）"), ""),
    (re.compile(r"（取自\s*CCI\s*原文[^）]*）"), ""),
    (re.compile(r"（CCI\s*逐字[^）]*）"), ""),
    (re.compile(r"（CCI\s*原文[^）]*）"), ""),
]

def clean_inline_sources(html_str, page_key=""):
    if page_key == "sources":
        return html_str
    mi = html_str.find("<main")
    nb = html_str.find('id="notes-bottom"')
    if mi < 0:
        return html_str
    end = nb if nb > mi else html_str.rfind("</main>")
    mid = html_str[mi:end]
    for rx, rep in _INLINE_SRC_PATTERNS:
        mid = rx.sub(rep, mid)
    return html_str[:mi] + mid + html_str[end:]

def clean_qa_bar(html_str):
    return re.sub(r'<span class="qaleg">.*?</span>', "", html_str, flags=re.S)

def check_leaks(files):
    leaks = []
    strip_re = re.compile(r"<(script|style|svg)\b[^>]*>.*?</\1>", re.S | re.I)
    tag_re = re.compile(r"<[^>]+>")
    pat = re.compile(
        r"\{(?:hh|H|ic|A|L1|L2|L3|key|hard|warn|mem|note|cards|table|flow|exeg)\(|"
        r"\{[a-zA-Z_][a-zA-Z0-9_]*\}|"
        r"\*\*[^*\n]{2,40}\*\*|"
        r"(?<![a-zA-Z])None(?![a-zA-Z])"
    )
    for f in files:
        s = open(f, encoding="utf-8").read()
        t = tag_re.sub(" ", strip_re.sub(" ", s))
        for m in pat.finditer(t):
            leaks.append((f, m.group(0), t[max(0, m.start()-20):m.end()+20].strip()))
    if leaks:
        raise RuntimeError(f"Template/code/markdown leaks detected ({len(leaks)}): {leaks[:8]}")
    return 0
