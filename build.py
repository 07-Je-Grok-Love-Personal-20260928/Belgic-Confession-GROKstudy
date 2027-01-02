# -*- coding: utf-8 -*-
"""生成全站静态页面。用法：python3 build.py"""
import json,re,html as H
from core import *
import core
from c_common import *
import pdf15,storymap
import c_compare,c_west,c_src,libs
import v2, v6, v8_mark, p_bible,p_hist,p_bc,p_bc_overview,p_topics,p_mem, maps

SITE="比利时信条 · 欧陆改革宗深读"
PAGES=[
 ("index","index.html","1.1 37 条总览","scroll"),
 ("bc_study","bc_study.html","1.2 37 条深析","scroll"),
 ("bible","bible.html","2.1 圣经神学","book"),
 ("topics","topics.html","2.2 专题深析","brain"),
 ("compare","compare.html","2.3 三项联合对比","link"),
 ("westminster","westminster.html","2.4 威斯敏斯特对照","scale"),
 ("hist","hist.html","3.1 历史背景","map"),
 ("atlas","atlas.html","3.2 实景地图集","map"),
 ("bct","bct.html","4.1 比利时信条原文","scroll"),
 ("hct","hct.html","4.2 海德堡要理问答","scroll"),
 ("dtt","dtt.html","4.3 多特信经","scroll"),
 ("creedsx","creedsx.html","4.4 三大普世信经","scroll"),
 ("memory","memory.html","5.1 记忆背诵中心","brain"),
 ("guide","guide.html","6.1 学习导览","home"),
 ("sources","sources.html","6.2 来源与说明","library"),
]
if "home" not in P: P["home"]=P["book"]
PARTS={"index":p_bc_overview.part_bc_overview,"bc_study":p_bc.part_bc,"bible":p_bible.part_bible,"topics":p_topics.part_topics,"compare":c_compare.part_compare,"westminster":c_west.part_westminster,
 "hist":p_hist.part_hist,"atlas":maps.part_atlas,"bct":libs.part_bct,"hct":libs.part_hct,"dtt":libs.part_dtt,"creedsx":libs.part_creedsx,"memory":p_mem.part_memory}
FILE={k:f for k,f,_,_ in PAGES}; LABEL={k:t for k,_,t,_ in PAGES}
BODY={}
L1N={k:i+1 for i,(k,_,_,_) in enumerate(PAGES)}
for k,_,_,_ in PAGES:
    if k=="guide": continue
    core.CUR["f"]=FILE[k]; core.CUR["n"]=L1N[k]; core.CUR["c2"]=0
    if k=="sources": BODY[k]=c_src.part_src(BODY)
    else: BODY[k]=PARTS[k]()
TOC=core.TOC
IDS={}
for k,h in BODY.items():
    for i in re.findall(r'\bid="([^"]+)"',h): IDS.setdefault(i,FILE[k])
UNRES=[]
def rewrite(k,h):
    own=set(re.findall(r'\bid="([^"]+)"',h))
    def f(m):
        i=m.group(1)
        if i in own or i=="": return m.group(0)
        if i in IDS: return f'href="{IDS[i]}#{i}"'
        UNRES.append((k,i)); return m.group(0)
    return re.sub(r'href="#([^"]*)"',f,h)
def toc_html(cur):
    import t87, v4
    return v4.toc_html(TOC, FILE, cur, t87.emo)
def tabs(cur):
    return '<nav class="ptabs" aria-label="页面导航">'+"".join(f'<a href="{f}"{" class=on aria-current=page" if k==cur else ""}>{t}</a>' for k,f,t,_ in PAGES)+'</nav>'
def pager(cur):
    ks=[k for k,_,_,_ in PAGES]; i=ks.index(cur); out='<nav class="pager" aria-label="上一页下一页">'
    if i>0: out+=f'<a class="pg prev" href="{FILE[ks[i-1]]}"><small>← 上一页</small><b>{LABEL[ks[i-1]]}</b></a>'
    else: out+='<span></span>'
    if i<len(ks)-1: out+=f'<a class="pg next" href="{FILE[ks[i+1]]}"><small>下一页 →</small><b>{LABEL[ks[i+1]]}</b></a>'
    return out+'</nav>'
DESC={"index":"比利时信条（1561，德布利）欧陆改革宗中文深读：全本圣经与圣约、历史地理文化、37 条逐条深读、三项联合信条比较、CCI 原文逐字、背诵与自测。"}
MERMAID='''<script>(()=>{let mermaid;const lib=()=>new Promise((ok,no)=>{if(window.mermaid)return ok(window.mermaid);const s=document.createElement("script");s.src="assets/mermaid/mermaid.min.js";s.onload=()=>ok(window.mermaid);s.onerror=no;document.head.appendChild(s)});const boot=async()=>{if(mermaid)return mermaid;mermaid=await lib();mermaid.initialize({startOnLoad:false,securityLevel:"strict",theme:"base",flowchart:{htmlLabels:true,curve:"basis",useMaxWidth:true},themeVariables:{fontFamily:"PingFang SC, Noto Sans SC, Microsoft YaHei, sans-serif",fontSize:"14px",primaryColor:"#24345f",primaryTextColor:"#ffffff",primaryBorderColor:"#d4af37",lineColor:"#d4af37",secondaryColor:"#2c2550",tertiaryColor:"#16203f",clusterBkg:"#16203f",clusterBorder:"#5aa9e6",titleColor:"#f3d98b",edgeLabelBackground:"#0d1838",textColor:"#e8ecf6",nodeTextColor:"#ffffff"}});return mermaid};
const els=[...document.querySelectorAll("pre.mermaid")];const run=async(el)=>{if(el.dataset.processed)return;try{await (await boot()).run({nodes:[el]})}catch(e){el.insertAdjacentHTML("afterend","<p class=mermaid-err>流程图未能渲染，上方为文字版。</p>")}};
if("IntersectionObserver" in window){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){io.unobserve(e.target);(e.target.matches("pre.mermaid")?[e.target]:[...e.target.querySelectorAll("pre.mermaid")]).forEach(run)}}),{rootMargin:"1500px"});new Set(els.map(e=>e.closest("section.l2")||e)).forEach(t=>io.observe(t))}else els.forEach(run);})();</script>'''
def extra_js(cur,body):
    o=""
    if 'class="mermaid"' in body: o+=MERMAID
    return o
def extra_css(cur,body):
    return ''
def page(cur,body):
    n={k:len(re.findall(r'<section class="l2',h)) for k,h in BODY.items()}
    title="比利时信条 · 欧陆改革宗深读" if cur=="index" else LABEL[cur]+" · "+SITE
    desc=DESC.get(cur) or re.sub(r'<[^>]+>','',re.search(r'<p class="lead">(.*?)</p>',body).group(1))+" "+SITE+"。"
    return f'''<!doctype html><html lang="zh-CN" data-theme="dawn" data-mode="light"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} {V}</title><meta name="description" content="{H.escape(desc[:150])}"><meta name="theme-color" content="#f7f1e6"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><script>try{{var de=document.documentElement;de.classList.add("jsok");var mks=localStorage.getItem("bc.mks");if(mks)de.setAttribute("data-mks",mks);if(mks==="off"||localStorage.getItem("mk.off")==="1")de.classList.add("mkoff");var s=de.style,ls=localStorage,w=innerWidth,a=+ls.getItem("tk4.w"),m=+ls.getItem("tk4.wm");if(a>=240&&a<=760)s.setProperty("--tkw",a+"px");if(m>=260&&m<=2000)s.setProperty("--tkwm",m+"px");if(ls.getItem("tk4.hide")==="1")de.classList.add("tk-hide")}}catch(e){{}}</script><link rel="stylesheet" href="assets/styles.css?v={V}"><link rel="stylesheet" href="assets/bc.css?v={V}">{extra_css(cur,body)}</head><body data-page="{cur}" data-total="{n.get(cur,0)}">
<div id="prog"></div>{v6.topbar_html(cur,FILE,V)}{toc_html(cur)}
<main id="main">{tabs(cur)}{f'<p class="readchip">本页已读 <b id="pgread">0</b> / {n.get(cur,0)} 个小节</p>'}{'<div class="secbar"><b>🎯 阅读建议</b><span>先读彩色标记；“辅助”区块默认折叠。</span><button class="btn ghost" type="button" data-secall="open">展开全部辅助</button><button class="btn ghost" type="button" data-secall="close">收起全部辅助</button></div>' if 'class="secd"' in body else ''}{body}{pager(cur)}<footer class="foot"><p>{SITE} · <b>{V}</b> · <button type="button" class="kb-btn" data-kb-open aria-haspopup="dialog" aria-controls="kb-modal">⌨ 快捷键 (?)</button></p><p>以圣经为最高权威；信条与信经为从属标准。三项联合信条与三大信经原文取自 <a href="https://ccifellowship.org/books/book-of-praise" target="_blank" rel="noopener">CCI《赞美手册》中文版</a>。姊妹站：<a href="{CREEDS_SITE}" target="_blank" rel="noopener">三大公教会信经 · 欧陆改革宗深读</a>。</p><p class="print-attr">打印出处：{SITE}（{V}）· 在线版：https://07-je-grok-love-personal-20260928.github.io/Belgic-Confession-GROKstudy/{FILE[cur]} · 信条与信经原文逐字取自 CCI《赞美手册》中文版（ccifellowship.org）；经文弹窗采用和合本修订版（2010）。</p></footer></main>
<script>window.TEC={json.dumps({"v":V,"pages":[{"k":k,"f":f,"t":t,"n":n.get(k,0)} for k,f,t,_ in PAGES]},ensure_ascii=False)}</script>
<script src="assets/app.js?v={V}" defer></script><script src="assets/bc.js?v={V}" defer></script>{extra_js(cur,body)}</body></html>'''
def index_body():
    hc=J("hc"); nq=sum(1 for l in hc["lds"] for b in l["blocks"] if b["t"]=="h4")
    bcn=len(J("bc")["articles"]); dn=sum(len(h["items"]) for h in J("dort")["heads"])
    desc={"index":"五模式记忆图 + 37 条核心要义、记忆钩与经文锚点速查","bc_study":"37 条 × 六个面向：为何写 · 说什么 · 圣经神学 · 圣约 · 对手 · 联系","bible":"四幕救恩史 · 九个约 · 八条圣经神学主线 · 五个唯独 · 流程图","hist":"德布利的故事 · 时间线 · 交互地图 · 文化区域 · 版画图像 · 狱中书信","atlas":"十三张成对地图：离线示意图 + 多源实时底图",
      "guide":"学习路径、总阅读进度、全站视觉与互动工具说明","topics":"三条战线 · 与法国信条比较 · 八个难点 · 安慰线 · 误解 · 数据图",
      "compare":"为什么是三份而不是一份：体裁、问题、对照矩阵、签署书","westminster":"WCF/WLC/WSC 十五个主题的对读","bct":"37 条逐字全文（CCI）· 经文弹窗 · 朗读","hct":"129 问逐字全文（CCI）· 经文弹窗","dtt":"63 个条目逐字全文（CCI）· 经文弹窗",
      "creedsx":"使徒 · 尼西亚 · 亚他那修（CCI）逐字全文","memory":"七群口诀 · 37 个钩子 · 填空 · 翻卡 · 25 题自测 · 37 天计划","sources":"CCI 逐字 · PDF 手册 · 参考站 · 图片版权"}
    icon={k:i for k,_,_,i in PAGES}
    steps="".join(f'<a class="step" href="{FILE[k]}" data-pg="{k}" style="--i:{n}"><span class="sno">{n+1}</span><span class="si">{ic(icon[k],"ic big")}</span><b>{LABEL[k]}</b><small>{desc[k]}</small><span class="bar"><i></i></span><em class="pc" data-pc="{k}">未读</em></a>' for n,(k,_,_,_) in enumerate(PAGES[1:]))
    hero='<div id="resume-box" class="resume-box" hidden aria-live="polite"></div><div class="ov-bar"><span class="ov-tag">🧭 学习路径 · 进度追踪 · 全站视觉工具</span><div class="ov-links"><a class="btn" href="index.html">📜 37 条总览</a><a class="btn ghost" href="bc_study.html">📖 37 条深析</a><a class="btn ghost" href="bible.html">圣经神学</a><a class="btn ghost" href="hist.html">历史背景</a><a class="btn ghost" href="atlas.html">地图集</a></div></div>'
    prog='''<section class="l1" id="path"><header class="l1h reveal"><span class="ico">'''+ic("map","ic big")+'''</span><div><div class="kick">学习路径</div><h2>学习路径与进度</h2><p class="lead">建议顺序：整体（圣经与圣约）→ 处境（历史地理与地图集）→ 局部（逐条）→ 专题 → 比较 → 原文背诵 → 自测。进度只保存在你的浏览器里（localStorage），不上传。</p></div></header>
<div class="progbox reveal"><div class="ring2" id="ringbox"><svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="52" class="rb"/><circle cx="60" cy="60" r="52" class="rf" id="ringf" pathLength="100" stroke-dasharray="0 100"/></svg><div class="rt"><b id="ringn">0%</b><small>已读小节</small></div></div><div class="pinfo"><p>已读 <b id="readn">0</b> / <b id="readt">0</b> 个小节（滚动到小节即记为已读）。自测最近得分：<b id="quizs">未做</b>。</p><p><button class="btn ghost" id="resetp" type="button">清除进度</button></p></div></div>
<div class="steps">'''+steps+'''</div></section>'''
    vis=[("🌍","交互地图集","十三张成对地图：离线示意图 + 可切换的多源实时底图。","atlas.html"),("📖","经文弹窗","全站 2900 处经文可点，弹出和合本修订版（2010）经文，离线可用。","bc_study.html#bx-1"),("🎬","动画短片","1561–1619 六个镜头：写·送·乱·囚·死·存。","hist.html#hs-film"),("📊","经文版图","BC 引用了哪些书卷、哪些经文最常出现。","bible.html#bb-scrmap"),("🃏","钥节速记","看和合本修订版经文，说出是哪一条。","memory.html#mem-verse"),("🧭","时间线与故事线","1517–今天；动画时间轴与故事步骤。","hist.html#hs-tl"),("🏰","城墙动画","1561 年图尔奈城堡：信条越过城墙。","hist.html#hs-wall"),
         ("🔀","流程图（Mermaid）","圣约之线、37 条的内在逻辑、七群流程。","bible.html#bb-cov"),("🧩","37 条地图","七群着色方块，点击跳到逐条深读。","bc_study.html#bx-map"),("🎴","六面卡","每条：为何写·说什么·圣经神学·圣约·对手·联系。","bc_study.html#bx-1"),
         ("🔊","朗读（TTS）","逐条原文可用浏览器中文语音朗读。","bc_study.html#bx-1"),("⚔️","三条战线","罗马 · 重洗派 · 路德宗：BC 在跟谁说话。","topics.html#tp-fronts"),("📋","三项联合信条对照","为什么是三份而不是一份。","compare.html"),
         ("✍️","填空 · 翻卡 · 自测","15 句 CCI 金句填空，25 题自测。","memory.html#mem-cloze"),("🔤","逐字全文","BC/HC/Dort/三信经 CCI 逐字全文阅读。","bct.html"),("↔️","可拖宽的目录","拖目录右缘金色手柄调宽；可收起。","guide.html#idx-vis")]
    v="".join(f'<a class="card vcard" href="{u}" style="--c:#d4af37"><div class="ct"><span>{i}</span>{t}</div><p>{p}</p></a>' for i,t,p,u in vis)
    guide='''<section class="l2 reveal" id="idx-vis"><h3><span class="n">·</span>'''+ic("cross")+'''本站的视觉与互动工具</h3><div class="grid g3">'''+v+'''</div>
'''+key("<b>读法：</b>先整体后局部。颜色约定：<span class=hl-f>蓝＝父</span>、<span class=hl-s>金＝子</span>、<span class=hl-g>绿＝圣灵</span>；🔑 重点、⚠️ 难点、🌱 应用、🪝 记忆钩。没有 JavaScript 时所有内容仍然可见。")+note("信条与信经原文来自 CCI；讲解、图表与比较是本站的学习材料。来源与版权见"+'<a href="sources.html">第十二部分</a>。')+'</section>'
    return L1("guide","十三","学习导览：路径、进度与视觉工具","home","学习路线、全站阅读进度、继续上次阅读，以及本站的视觉与互动工具说明。", L2("gd-path","","学习路线与阅读进度",hero+prog)+L2("gd-vis","","本站的视觉与互动工具",guide))
core.CUR["f"]="guide.html"; core.CUR["n"]=L1N["guide"]; core.CUR["c2"]=0
BODY["guide"]=index_body()
# 将 guide 放在 sources 之前，保持 TOC 顺序与 PAGES 一致
core.TOC.sort(key=lambda x: [f for _,f,_,_ in PAGES].index(x[3]))
import own,t87
import notes,trim
DEEP={"index","bc_study","bible","hist","topics","compare","westminster","memory"}; RECITE={"creedsx"}
V7MKS={}
MKS={};CUT={}
for k,f,_,_ in PAGES:
    h=own.mark(rewrite(k,BODY[k]))
    h,c=trim.cut(k,h); CUT[k]=c
    out=page(k,h)
    out,st=notes.apply(out,deep=k in DEEP,recite=k in RECITE); MKS[k]=st
    out=t87.post(out,fold=k in {"hct","bct","dtt","creedsx"})
    out,_ny=t87.extras(out,k,"tfu")
    out=re.sub(r'(<pre class="mermaid">)(.*?)(</pre>)',lambda m:m.group(1)+re.sub(r'<(?!br/?>)[^>]+>','',m.group(2))+m.group(3),out,flags=re.S)
    out=v2.post(out,k)
    import v5
    out=v5.post(out,k)
    import v4
    out=v6.post(out,k)
    out=v8_mark.clean_inline_sources(out,k)
    out=v8_mark.clean_qa_bar(out)
    out,v7n=v8_mark.annotate(out,k); V7MKS[k]=v7n
    out=v4.shift_headings(v4.remap_refs(out),index=False)
    open(f,"w",encoding="utf-8").write(out)
trim.check()
import v5
print('scripture',v5.write_db())
json.dump(v5.need_chapters(),open('/tmp/need.json','w'),ensure_ascii=False)
print('bundle',v2.bundle())
print("marks",{k:v for k,v in MKS.items() if v}); print("trim chars",CUT,sum(CUT.values()))
own.check()
if UNRES: print("WARN unresolved links:",sorted(set(UNRES))[:40],len(UNRES))
v8_mark.check_leaks([f for _,f,_,_ in PAGES])
print("v8 semantic marks",V7MKS,"total",sum(V7MKS.values()))
print("built",[(f,round(len(open(f,encoding="utf-8").read())/1024)) for _,f,_,_ in PAGES])

open("bc.html","w",encoding="utf-8").write('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>比利时信条 · 跳转中</title><meta http-equiv="refresh" content="0;url=index.html"><script>location.replace("index.html"+location.hash);</script></head><body><p>正在前往 <a href="index.html">比利时信条</a>…</p></body></html>')
