# -*- coding: utf-8 -*-
"""v5 后处理：经文引用 → 可点击（RCUV 弹窗）；生成离线经文库 assets/rcuv.js；统计覆盖率。"""
import re, json, os, glob
import scripref as S
REFS = []          # (page, text, keys)
def _li_span(h, start):
    """从 <li 开始，找到配对的 </li> 末尾。"""
    d = 0
    for m in re.finditer(r'<li\b|</li>', h[start:]):
        d += 1 if m.group(0) == '<li' else -1
        if d == 0: return start + m.end()
    return -1
def toc_cur_first(h, k):
    m = re.search(r'<li class="tk-i tk1[^"]*" data-page="%s"' % re.escape(k), h)
    o = h.find('<ol class="tk-l1">')
    if not m or o < 0 or m.start() < o: return h
    e = _li_span(h, m.start())
    li = h[m.start():e]
    h = h[:m.start()] + h[e:]
    o = h.find('<ol class="tk-l1">') + len('<ol class="tk-l1">')
    return h[:o] + li + h[o:]
PAGENO = [(r'你在手册第[\d–\-、，, ]+页的批注', '你在手册上的批注'), (r'手册第[\d–\-、，, ]+页：', '手册批注：'), (r'（你提供的 PDF，第[\d–\-]+页）', '（你提供的 PDF）'),
          (r'（逐字，带页码）', '（逐字）'), (r'(2015 ?版)\s*第\s*\d+\s*页', r'\1'), (r'（第[\d、，,–\- ]+页）', '')]
def strip_pageno(h):
    for a, b in PAGENO: h = re.sub(a, b, h)
    return h
def legend(h):
    return re.sub(r'<div class="mklegend"([^>]*)><b class="mkl-t">🖍 笔记标记</b>(.*?)(<button type="button" class="btn ghost mktog"[^>]*>[^<]*</button>)</div>',
                  lambda m: f'<div class="mklegend mk5"{m.group(1)}><details class="mkd"><summary><b class="mkl-t">🖍 笔记标记</b><small>8 种标记 · 6 种领域色 · 5 种提示框 · 点开看图例</small></summary><div class="mkb">{m.group(2)}</div></details>{m.group(3)}</div>', h, count=1, flags=re.S)
def mermaid_static(h):
    import hashlib, html as HH
    n = [0, 0]; SEEN = {}
    def rep(m):
        c = HH.unescape(m.group(1)); f = f"data/mermaid/{hashlib.sha1(c.encode()).hexdigest()[:12]}.svg"
        n[0] += 1
        if not os.path.exists(f): return m.group(0)
        n[1] += 1
        svg = open(f, encoding="utf-8").read(); seen = SEEN
        def uid(mm):
            i = mm.group(1); seen[i] = seen.get(i, 0) + 1
            return mm.group(0) if seen[i] == 1 else f' id="{i}_{seen[i]}"'
        svg = re.sub(r' id="([^"]+)"', uid, svg)
        return f'<div class="mmd5" role="img" aria-label="流程图">{svg}</div>'
    h = re.sub(r'<pre class="mermaid">(.*?)</pre>', rep, h, flags=re.S)
    if n[0] and n[0] == n[1]:
        h = re.sub(r'<script>\(\(\)=>\{let mermaid;.*?</script>', '', h, flags=re.S)
    return h
def post(h, k):
    h = mermaid_static(h)
    h = toc_cur_first(h, k)
    if k != "sources": h = strip_pageno(h)
    h = legend(h)
    i = h.find('<main'); j = h.rfind('</main>')
    if i < 0: return h
    S.LAST[0] = None
    mid = S.link(h[i:j], REFS, k)
    return h[:i] + mid + h[j:]
def _expand(k):
    m = re.match(r'^(\D+)(\d+)(?::(\d+))?(?:-(\d+)(?::(\d+))?)?$', k)
    b, c1 = m.group(1), int(m.group(2)); v1 = m.group(3)
    if v1 is None:
        c2 = int(m.group(4) or c1); return [(b, c, None) for c in range(c1, c2 + 1)]
    v1 = int(v1)
    if m.group(5): c2, v2 = int(m.group(4)), int(m.group(5))
    else: c2, v2 = c1, int(m.group(4) or v1)
    out = []
    for c in range(c1, c2 + 1):
        a = v1 if c == c1 else 1; z = v2 if c == c2 else None
        out.append((b, c, (a, z)))
    return out
def clean(t):
    t = re.sub(r'<h\d>.*?</h\d>', '', t, flags=re.S)
    # 去掉译注：( [ 1.1] …… )   注文里可能有「」等，取到与之配对的右括号
    while True:
        m = re.search(r'\(\s*\[\s*[0-9.a-z\-–]+\s*\]', t)
        if not m: break
        d = 0; e = None
        for x in range(m.start(), len(t)):
            if t[x] == '(': d += 1
            elif t[x] == ')':
                d -= 1
                if d == 0: e = x; break
        t = t[:m.start()] + (t[e+1:] if e is not None else '')
    t = re.sub(r'<br\s*/?>', '\n', t); t = re.sub(r'<[^>]+>', '', t)
    t = t.replace('&nbsp;', ' ').replace('裏', '里')
    t = re.sub(r'[ \t\u3000]*\n[ \t\u3000\n]*', '\n', t).strip()
    return t
def need_chapters():
    s = set()
    for _, _, ks in REFS:
        for k in ks:
            for b, c, _ in _expand(k): s.add((b, c))
    return sorted(s, key=lambda x: (S.ORDER[x[0]], x[1]))
def write_db(path="assets/rcuv.js"):
    C = {}; N = {}; missing = []; verses = 0; ver = set()
    for _, _, ks in REFS:
        for k in ks:
            for b, c, rng in _expand(k):
                f = f"data/rcuv/{b}_{c}.json"
                if not os.path.exists(f): missing.append(f"{b}{c}"); continue
                d = json.load(open(f, encoding="utf-8")); ver.add(d.get("v"))
                raw = d["raw"]; ck = f"{b}{c}"; N[ck] = max(int(x) for x in raw)
                a, z = (1, None) if rng is None else rng
                z = z or N[ck]
                dst = C.setdefault(ck, {})
                for v in range(a, z + 1):
                    if str(v) in raw and str(v) not in dst:
                        dst[str(v)] = clean(raw[str(v)])
    for ck in C:
        for v, t in list(C[ck].items()):
            if not t: del C[ck][v]
    verses = sum(len(x) for x in C.values())
    db = {"ver": "和合本修订版（RCUV 2010）", "b": S.FULL, "n": N, "c": C}
    js = "window.RCUV=" + json.dumps(db, ensure_ascii=False, separators=(",", ":")) + ";"
    open(path, "w", encoding="utf-8").write(js)
    return dict(refs=len(REFS), keys=len({k for _, _, ks in REFS for k in ks}), chapters=len(C), verses=verses, bytes=len(js.encode()), missing=sorted(set(missing)), versions=sorted(v for v in ver if v))
