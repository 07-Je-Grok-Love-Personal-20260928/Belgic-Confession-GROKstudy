# -*- coding: utf-8 -*-
"""v8 经文引用解析：把页面里的圣经引用（含单章、多章、跨章、列表）全部变成可点击按钮（和合本修订版 RCUV 2010 弹窗）。"""
import re, json

BOOKS = [("创","创世记"),("出","出埃及记"),("利","利未记"),("民","民数记"),("申","申命记"),("书","约书亚记"),("士","士师记"),("得","路得记"),
("撒上","撒母耳记上"),("撒下","撒母耳记下"),("王上","列王纪上"),("王下","列王纪下"),("代上","历代志上"),("代下","历代志下"),("拉","以斯拉记"),("尼","尼希米记"),("斯","以斯帖记"),
("伯","约伯记"),("诗","诗篇"),("箴","箴言"),("传","传道书"),("歌","雅歌"),("赛","以赛亚书"),("耶","耶利米书"),("哀","耶利米哀歌"),("结","以西结书"),("但","但以理书"),
("何","何西阿书"),("珥","约珥书"),("摩","阿摩司书"),("俄","俄巴底亚书"),("拿","约拿书"),("弥","弥迦书"),("鸿","那鸿书"),("哈","哈巴谷书"),("番","西番雅书"),("该","哈该书"),("亚","撒迦利亚书"),("玛","玛拉基书"),
("太","马太福音"),("可","马可福音"),("路","路加福音"),("约","约翰福音"),("徒","使徒行传"),("罗","罗马书"),("林前","哥林多前书"),("林后","哥林多后书"),("加","加拉太书"),("弗","以弗所书"),("腓","腓立比书"),("西","歌罗西书"),
("帖前","帖撒罗尼迦前书"),("帖后","帖撒罗尼迦后书"),("提前","提摩太前书"),("提后","提摩太后书"),("多","提多书"),("门","腓利门书"),("来","希伯来书"),("雅","雅各书"),("彼前","彼得前书"),("彼后","彼得后书"),
("约壹","约翰一书"),("约贰","约翰二书"),("约叁","约翰三书"),("犹","犹大书"),("启","启示录")]

NCH = [50,40,27,36,34,24,21,4,31,24,22,25,29,36,10,13,10,42,150,31,12,8,66,52,5,48,12,14,3,9,1,4,7,3,3,3,2,14,4,28,16,24,21,28,16,16,13,6,6,4,4,5,3,6,4,3,1,13,5,5,3,5,1,1,1,22]
ALIAS = {"约一":"约壹","约二":"约贰","约三":"约叁","约翰壹书":"约壹","约翰贰书":"约贰","约翰叁书":"约叁","诗篇第":"诗"}
NAME2AB = {}
for ab, full in BOOKS:
    NAME2AB[full] = ab; NAME2AB[ab] = ab
for k,v in ALIAS.items(): NAME2AB[k]=v
FULL = {ab:full for ab,full in BOOKS}
ORDER = {ab:i for i,(ab,_) in enumerate(BOOKS)}
MAXCH = {ab:NCH[i] for i,(ab,_) in enumerate(BOOKS)}
NAMES = sorted([n for n in NAME2AB if n!="诗篇第"], key=len, reverse=True)
BK = "(?:" + "|".join(map(re.escape, NAMES)) + ")"
D = r"[0-9]+"
DASH = r"[-–—~～至]"
SEP_V = r"[,，、]"

# 1. 带冒号节次或显式「章/篇」的引用
VSPEC = rf"{D}\s*[:：]\s*{D}(?:\s*{DASH}\s*{D}(?:\s*[:：]\s*{D})?)?(?:\s*{SEP_V}\s*{D}(?:\s*{DASH}\s*{D})?(?![:：0-9]))*"
CHSPEC = rf"{D}(?:\s*{DASH}\s*{D})?(?:\s*[、，,]\s*{D}(?:\s*{DASH}\s*{D})?)*\s*[章篇]"
ONE = rf"(?:{VSPEC}|{CHSPEC})"
REF = re.compile(rf"(?<![A-Za-z0-9])({BK})\s*({ONE}(?:\s*(?:[;；]|[，,](?=\s*{D}\s*[:：]))\s*{ONE})*)")

# 2. 裸章节引用（如 创3、罗8、与罗4、据提前2–3、赛44–45、约14–16、来8–10、启20–22、撒下7、林前15、但7）
BAD_PREV = set("全本遗证文明经册教本说情秘信典读旧新列而罪余圣恩主神大中小前后左右上下第")
OK_PREV = set("（(；;、，, ：:→·「『\"'与据见参在读从到如及和或并至即")
BAD_NEXT = r"(?!\s*(?:年|世纪|条|问|页|卷|次|个|岁|天|日|月|时|分|秒|位|种|项|军|人|万|千|百|节|段|点|号|组|版|级|套|张|幅|部|篇首|%|％|[0-9:：]))"
AMBIG_1 = set("约出来但书民可多门得加西拉士利申传歌路斯尼")
PAREN_ONLY_1 = set("可多加得西拉士利申传歌路斯尼")

BARE = re.compile(
    rf"(?<![A-Za-z0-9])({BK})(\s*)"
    rf"({D}(?:\s*{DASH}\s*{D})?(?:\s*[、，,]\s*{D}(?:\s*{DASH}\s*{D})?(?![0-9:：]))*)"
    rf"{BAD_NEXT}"
    rf"(?=[）)；;、，,\s。！？：:→（(\[\]「」『』·\-—]|[\u4e00-\u9fff]|$)"
)

SINGLE = {"俄","门","约贰","约叁","犹"}
SBK = "(?:" + "|".join(map(re.escape, sorted([n for n,a in NAME2AB.items() if a in SINGLE and n!="诗篇第"], key=len, reverse=True))) + ")"
SREF = re.compile(rf"({SBK})\s*({D}(?:\s*{DASH}\s*{D})?(?:\s*{SEP_V}\s*{D}(?:\s*{DASH}\s*{D})?)*)(?![0-9:：章篇])")

FULLN = "(?:" + "|".join(map(re.escape, [n for n in NAMES if len(n) >= 3 and n != "诗篇第"])) + ")"
FULLRE = re.compile(
    rf"({FULLN})\s*(?:第\s*({D})\s*[章篇](?:\s*第?\s*({D})(?:\s*{DASH}\s*({D}))?\s*节)?"
    rf"|({D})\s*{DASH}\s*({D})(?:\s*[章篇])?"
    rf"|({D})\s*[章篇])"
)

def parse_spec(ab, spec):
    out = _parse_spec(ab, spec)
    mx = MAXCH[ab]
    return [r for r in out if 1 <= r[1] <= mx and 1 <= r[3] <= mx and r[1] <= r[3] and (r[2] is None or 1 <= r[2] <= 176)]

def _parse_spec(ab, spec):
    out = []
    if ab in SINGLE and not re.search(r"[:：章篇]", spec):
        spec = "1:" + spec
    for part in re.split(r"\s*[;；]\s*|\s*[，,]\s*(?=[0-9]+\s*[:：])", spec.strip()):
        part = part.strip()
        if not part: continue
        m = re.fullmatch(rf"({D}(?:\s*{DASH}\s*{D})?(?:\s*[、，,]\s*{D}(?:\s*{DASH}\s*{D})?)*)\s*[章篇]", part)
        if m:
            for seg in re.split(r"\s*[、，,]\s*", m.group(1)):
                ms = re.fullmatch(rf"({D})(?:\s*{DASH}\s*({D}))?", seg.strip())
                if ms:
                    c1 = int(ms.group(1)); c2 = int(ms.group(2) or c1)
                    out.append((ab, c1, None, c2, None))
            continue
        if re.fullmatch(rf"{D}(?:\s*{DASH}\s*{D})?(?:\s*[、，,]\s*{D}(?:\s*{DASH}\s*{D})?)*", part):
            for seg in re.split(r"\s*[、，,]\s*", part):
                ms = re.fullmatch(rf"({D})(?:\s*{DASH}\s*({D}))?", seg.strip())
                if ms:
                    c1 = int(ms.group(1)); c2 = int(ms.group(2) or c1)
                    out.append((ab, c1, None, c2, None))
            continue
        m = re.match(rf"({D})\s*[:：]\s*(.*)$", part)
        if not m: continue
        ch = int(m.group(1)); rest = m.group(2)
        m2 = re.fullmatch(rf"({D})\s*{DASH}\s*({D})\s*[:：]\s*({D})", rest)
        if m2:
            out.append((ab, ch, int(m2.group(1)), int(m2.group(2)), int(m2.group(3)))); continue
        for seg in re.split(SEP_V, rest):
            seg = seg.strip()
            m3 = re.fullmatch(rf"({D})(?:\s*{DASH}\s*({D}))?", seg)
            if m3:
                v1 = int(m3.group(1)); v2 = int(m3.group(2) or v1)
                if v2 < v1: v2 = v1
                out.append((ab, ch, v1, ch, v2))
    return out

def key(r):
    ab, c1, v1, c2, v2 = r
    if v1 is None: return f"{ab}{c1}" + (f"-{c2}" if c2 != c1 else "")
    if c2 != c1: return f"{ab}{c1}:{v1}-{c2}:{v2}"
    return f"{ab}{c1}:{v1}" + (f"-{v2}" if v2 != v1 else "")

SKIP = {"script","style","svg","a","button","textarea","title","code","select","option","pre","head","noscript","summary"}
TAG = re.compile(r"(<!--.*?-->|<[^>]+>)", re.S)

def link(html, refs_out=None, page=""):
    parts = TAG.split(html)
    stack = []
    out = []
    for p in parts:
        if not p: continue
        if p.startswith("<"):
            m = re.match(r"<(/?)([a-zA-Z0-9]+)", p)
            if m and not p.startswith("<!--"):
                name = m.group(2).lower(); close = m.group(1) == "/"
                selfc = p.endswith("/>") or name in ("br","img","input","meta","link","hr","source","wbr","path","circle","rect","line")
                if close:
                    if name in stack:
                        while stack and stack.pop() != name: pass
                elif not selfc:
                    if name in SKIP or (name=="span" and 'class="sv' in p) or 'data-nosv' in p:
                        stack.append(name if name in SKIP else "_skip_"+name)
                        if not name in SKIP: stack[-1]=name; stack.append("__mark__")
                    elif stack and stack[-1]=="__mark__": stack.append(name)
                    else: stack.append(name)
            out.append(p); continue
        if any(s in SKIP for s in stack) or "__mark__" in stack:
            out.append(p); continue
        txt, LAST[0] = _link_text(p, refs_out, page, LAST[0])
        out.append(txt)
    return "".join(out)

LAST = [None]
CONT = re.compile(rf"^(\s*[;；，,]\s*)({VSPEC}(?:\s*[;；]\s*{VSPEC})*)")

def _link_text(t, refs_out, page, prev=None):
    def rep(m):
        s = m.start()
        if s > 0 and t[s-1] in BAD_PREV and len(m.group(1)) == 1: return m.group(0)
        ab = NAME2AB[m.group(1)]
        rs = parse_spec(ab, m.group(2))
        if not rs: return m.group(0)
        ks = [key(r) for r in rs]
        if refs_out is not None: refs_out.append((page, m.group(0), ks))
        return f'<span class="sv" role="button" tabindex="0" data-r="{"|".join(ks)}">{m.group(0)}</span>'
    t2 = REF.sub(rep, t)

    def rep4(m):
        ab = NAME2AB[m.group(1)]
        if m.group(2):
            c = m.group(2)
            spec = f"{c}:{m.group(3)}" + (f"-{m.group(4)}" if m.group(4) else "") if m.group(3) else f"{c}章"
        elif m.group(5):
            spec = f"{m.group(5)}-{m.group(6)}章"
        else:
            spec = f"{m.group(7)}章"
        rs = parse_spec(ab, spec); ks = [key(r) for r in rs]
        if not ks: return m.group(0)
        if refs_out is not None: refs_out.append((page, m.group(0), ks))
        return f'<span class="sv" role="button" tabindex="0" data-r="{"|".join(ks)}">{m.group(0)}</span>'
    t2 = "".join(x if x.startswith('<span class="sv"') else FULLRE.sub(rep4, x) for x in re.split(r'(<span class="sv"[^>]*>.*?</span>)', t2))

    def rep3(m):
        ab = NAME2AB[m.group(1)]
        rs = parse_spec(ab, m.group(2)); ks = [key(r) for r in rs]
        if not ks: return m.group(0)
        if refs_out is not None: refs_out.append((page, m.group(0), ks))
        return f'<span class="sv" role="button" tabindex="0" data-r="{"|".join(ks)}">{m.group(0)}</span>'

    def rep2(m):
        bk_raw, sp, spec = m.group(1), m.group(2), m.group(3)
        ab = NAME2AB[bk_raw]
        s = m.start()
        pv = m.string[s-1] if s > 0 else ""
        if len(bk_raw) == 1:
            if pv and pv not in OK_PREV:
                return m.group(0)
            if pv in BAD_PREV:
                return m.group(0)
            if bk_raw in AMBIG_1 and sp:
                return m.group(0)
            if bk_raw in PAREN_ONLY_1 and (not pv or pv not in "（(；;、，,"):
                return m.group(0)
        rs = parse_spec(ab, spec)
        if not rs: return m.group(0)
        ks = [key(r) for r in rs]
        if refs_out is not None: refs_out.append((page, m.group(0), ks))
        return f'<span class="sv" role="button" tabindex="0" data-r="{"|".join(ks)}">{m.group(0)}</span>'

    segs = re.split(r'(<span class="sv"[^>]*>.*?</span>)', t2)
    t3 = "".join(s if s.startswith('<span class="sv"') else BARE.sub(rep2, SREF.sub(rep3, s)) for s in segs)

    if prev and not t3.startswith('<span class="sv"'):
        m = CONT.match(t3)
        if m:
            rs = parse_spec(prev, m.group(2)); ks = [key(r) for r in rs]
            if ks:
                if refs_out is not None: refs_out.append((page, m.group(2), ks))
                t3 = m.group(1) + f'<span class="sv" role="button" tabindex="0" data-r="{"|".join(ks)}">{m.group(2)}</span>' + t3[m.end():]
    m = re.search(r'data-r="([^"|]+)[^"]*">[^<]*</span>([\s;；，,]*)$', t3)
    nxt = None
    if m:
        nxt = re.match(r"\D+", m.group(1)).group(0)
    elif prev and t3.strip(" ;；，,") == "": nxt = prev
    return t3, nxt
