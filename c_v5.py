# -*- coding: utf-8 -*-
"""v5 新增内容模块：BC 的经文版图（数据）、1561–1619 动画短片、地图集三对、钥节速记（经文→条文）。"""
import json, re, os, collections, html as H
from core import *
from c_common import *
from whole import stk
import scripref as S
import maps5
from maps import GOLD, BLUE, GREEN, RED, VIO, ORG, CY
G7=[("神与启示",1,7,"#5aa9e6"),("三位一体",8,11,"#a78bfa"),("创造·护理·原罪",12,15,"#81b29a"),("拣选与救赎",16,26,"#d4af37"),("教会",27,32,"#e07a5f"),("圣礼",33,35,"#6bb8d6"),("政府与审判",36,37,"#c9a0dc")]

# ---------- 1. BC 的经文版图（由 CCI 原文与脚注实算） ----------
def _bcrefs():
    d=J("bc"); out=[]
    for a in d["articles"]:
        n=int(a["n"])
        for b in a["blocks"]:
            for t in (b["x"] if isinstance(b["x"],list) else [b["x"]]):
                r=[]; S.LAST[0]=None; S._link_text(t,r,"x")
                for _,_,ks in r:
                    for k in ks: out.append((n,k))
    return out
def scripture_map():
    R=_bcrefs(); N=len(R)
    bk=collections.Counter(re.match(r"\D+",k).group(0) for _,k in R)
    ot=sum(c for b,c in bk.items() if S.ORDER[b]<39); nt=N-ot
    vs=collections.Counter()
    for _,k in R:
        m=re.match(r"^(\D+)(\d+):(\d+)(?:-(\d+))?$",k)
        if m:
            for v in range(int(m.group(3)),int(m.group(4) or m.group(3))+1): vs[f"{m.group(1)}{m.group(2)}:{v}"]+=1
    titles={int(a["n"]):re.sub(r"^第[^\s]+条\s*","",a["title"]).strip() for a in J("bc")["articles"]}
    by_bk=collections.defaultdict(lambda:collections.defaultdict(list))
    for n,k in R:
        b0=re.match(r"\D+",k).group(0)
        by_bk[b0][n].append(k)
    top=bk.most_common(12); mx=top[0][1]
    rows=""; bkdata={}
    for i,(b,c) in enumerate(top):
        y=18+i*30; w=round(c/mx*520); col="#81b29a" if S.ORDER[b]<39 else ("#d4af37" if i<2 else "#5aa9e6")
        arts=[]
        for n in sorted(by_bk[b]):
            rs=by_bk[b][n]; uniq=list(dict.fromkeys(rs))
            arts.append({"n":n,"t":titles.get(n,""),"c":len(rs),"r":uniq[:8],"m":max(0,len(uniq)-8)})
        bkdata[b]={"name":S.FULL[b],"total":c,"arts":arts}
        rows+=(f'<g class="b5" data-bk="{b}" role="button" tabindex="0" aria-expanded="false" aria-controls="v5bk-panel" '
               f'aria-label="展开 {S.FULL[b]}（{c} 处，涉及 {len(arts)} 条）引用的比利时信条条文" style="--i:{i}">'
               f'<rect class="b5hit" x="2" y="{y-4}" width="716" height="28" rx="7"/>'
               f'<text x="118" y="{y+15}" text-anchor="end" class="bl">{S.FULL[b]}</text>'
               f'<rect x="128" y="{y}" width="{w}" height="20" rx="6" fill="{col}"/><text x="{136+w}" y="{y+15}" class="bv">{c}</text></g>')
    bar=f'<svg class="v5bar" viewBox="0 0 720 {30+12*30}" role="img" aria-label="BC 引用最多的 12 卷书（点击任一卷展开条文列表）">{rows}</svg>'
    bkjson=json.dumps(bkdata,ensure_ascii=False).replace("</","<\\/")
    p=round(nt/N*100)
    donut=(f'<svg class="v5donut" viewBox="0 0 120 120" role="img" aria-label="新约 {p}% · 旧约 {100-p}%"><circle cx="60" cy="60" r="46" class="d0"/>'
           f'<circle cx="60" cy="60" r="46" class="d1" pathLength="100" stroke-dasharray="{p} 100"/><text x="60" y="58" text-anchor="middle" class="dn">{p}%</text><text x="60" y="76" text-anchor="middle" class="ds">新约</text></svg>')
    # 七群各自最倚重的书卷
    gr=[]
    for name,a,z,c in G7:
        cc=collections.Counter(re.match(r"\D+",k).group(0) for n,k in R if a<=n<=z)
        gr.append([f'<b style="color:{c}">{name}</b>（{a}–{z}）',str(sum(cc.values())),"、".join(f"{S.FULL[b]} ×{x}" for b,x in cc.most_common(3))])
    tv=vs.most_common(10)
    chips="".join(f'<li><span class="mk-ref">{k}</span><small>×{c}</small></li>' for k,c in tv)
    rom=bk["罗"]; jn=bk["约"]
    body=(f'<p class="lead5">把 CCI《比利时信条》37 条正文与脚注里的每一处经文都数一遍（本站程序实算）：共 <b>{N}</b> 处，涉及 <b>{len(bk)}</b> 卷书。信条的每一句都要<b>回到圣经去核对</b>（BC 7）。</p>'
          f'<div class="v5stat"><div><b>{N}</b><small>处经文</small></div><div><b>{len(bk)}</b><small>卷书</small></div><div><b>{nt}</b><small>新约</small></div><div><b>{ot}</b><small>旧约</small></div></div>'
          f'<div class="v5chart reveal"><figure class="v5f1"><figcaption>引用最多的 12 卷书（金＝前二，蓝＝新约，绿＝旧约 · <b>点击任一卷展开 BC 条文</b>）</figcaption>{bar}</figure>'
          f'<figure class="v5f2">{donut}<figcaption>新约 {nt} · 旧约 {ot}</figcaption></figure>'
          f'<div class="v5bk-panel" id="v5bk-panel" hidden aria-live="polite"></div><script type="application/json" id="v5bk-data">{bkjson}</script></div>'
          +key(f'<b>约翰福音（{jn} 处）与罗马书（{rom} 处）</b>是 BC 的两根柱子：约翰福音撑起「基督是谁」（BC 10、18–19），罗马书撑起「罪人怎样称义」（BC 14–16、22–23）。')
          +stk(["分群","经文数","最倚重的三卷书"],gr)
          +f'<h4 class="v5h">被引最多的十节经文（点一下读和合本修订版）</h4><ul class="v5top">{chips}</ul>'
          +hard("新约占多数，不等于旧约次要。BC 用新约读旧约：应许（BC 17）、律法的成全（BC 25）、割礼与洗礼（BC 34）都把旧约读成指向基督的影子。")
          +app("读 BC 任何一条，先点开它最常引的那卷书的一段经文；信条是地图，圣经才是那片土地。"))
    return L2("bb-scrmap","1.7","经文版图：BC 站在哪些经文上",body)

# ---------- 2. 动画短片：1561–1619 六个镜头 ----------
FILM=[
 ("1561","图尔奈 · 夜","信条抄本与给腓利二世的信被抛过城堡围墙（一般史料）。","wall","#e07a5f"),
 ("1562","送到君王手中","CCI：抄本送到腓利二世手中，附请愿书：愿在一切合法的事上顺服；若要否认信条的真理，宁愿“背受鞭笞，舌被刀割，身受火刑”。","letter","#d4af37"),
 ("1566","风暴之年","安特卫普会议修订文本；8 月圣像破坏风暴席卷低地（一般史料）。BC 36 不认可暴乱。","storm","#e0a85f"),
 ("1567","瓦朗谢讷","3 月城陷，德布利被捕；狱中写信安慰妻子与会众（一般史料）。","prison","#a78bfa"),
 ("1567.5.31","殉道","CCI：德布利“于1567年为主殉道”。他的信条却保存了下来，并继续流传。","flame","#c94f4f"),
 ("1619","多特","CCI：多特大会修订文字（不是内容），将 BC 纳为三项联合信条之一。","synod","#81b29a"),
]
def _scene(kind,c):
    import re as _r
    return _r.sub(r'(\s[a-z][\w-]*)=(-?[\d.]+)(?=[\s/>])', r'\1="\2"', _scene0(kind,c))
def _scene0(kind,c):
    if kind=="wall":  return f'<rect x="60" y="120" width="300" height="140" fill="#3a3f5c"/><g fill="#3a3f5c">{"".join(f"<rect x=\"{60+i*40}\" y=\"104\" width=\"24\" height=\"18\"/>" for i in range(8))}</g><rect x="180" y="190" width="40" height="70" rx="20" fill="#1b1f33"/><circle cx="330" cy="50" r="22" fill="#f3e6c0" opacity=".85"/><path class="f5fly" d="M90,250 Q200,20 330,150" fill="none" stroke="{c}" stroke-width="2" stroke-dasharray="4 6"/><rect class="f5scroll" x="-10" y="-7" width="20" height="14" rx="3" fill="#f3e6c0"/>'
    if kind=="letter":return f'<rect x="120" y="70" width="180" height="200" rx="8" fill="#f3e6c0"/><g stroke="#8b6a2b" stroke-width="3" class="f5lines">{"".join(f"<line x1=140 y1={100+i*22} x2={280-(i%3)*30} y2={100+i*22}/>" for i in range(7))}</g><circle cx="270" cy="250" r="20" fill="{c}"/><text x="270" y="256" text-anchor="middle" font-size="16" fill="#3a2a10">印</text><text x="210" y="55" text-anchor="middle" class="f5k">👑 腓利二世</text>'
    if kind=="storm": return f'<rect x="150" y="90" width="120" height="170" fill="#4a3f5c"/><path d="M150,90 L210,40 L270,90z" fill="#5c4f70"/><circle cx="210" cy="140" r="22" fill="none" stroke="#f3e6c0" stroke-width="3"/><g class="f5bolt"><path d="M90,40 L70,110 L95,110 L75,180" stroke="{c}" stroke-width="5" fill="none"/><path d="M340,50 L320,120 L345,120 L325,190" stroke="{c}" stroke-width="5" fill="none"/></g>'
    if kind=="prison":return f'<rect x="110" y="70" width="200" height="190" rx="10" fill="#22263d"/><g stroke="#8c93b8" stroke-width="6">{"".join(f"<line x1={140+i*35} y1=80 x2={140+i*35} y2=250/>" for i in range(5))}</g><rect class="f5candle" x="200" y="200" width="16" height="40" fill="#f3e6c0"/><path class="f5flame" d="M208,180 Q216,192 208,200 Q200,192 208,180z" fill="#ffb35c"/>'
    if kind=="flame": return f'<circle cx="210" cy="160" r="90" fill="{c}" opacity=".18" class="f5glow"/><path class="f5flame" d="M210,60 C260,120 250,170 210,240 C170,170 160,120 210,60z" fill="#ffb35c" opacity=".9"/><path d="M210,120 C230,150 228,180 210,215 C192,180 190,150 210,120z" fill="#fff3c4"/><text x="210" y="285" text-anchor="middle" class="f5k">“背受鞭笞，舌被刀割，身受火刑”</text>'
    if kind=="synod": return f'<rect x="70" y="190" width="280" height="22" rx="6" fill="#6b4f2a"/>{"".join(f"<circle cx={95+i*46} cy=170 r=14 fill=#81b29a opacity=.9/><rect x={83+i*46} y=184 width=24 height=10 rx=3 fill=#81b29a/>" for i in range(6))}<g class="f5docs"><rect x="150" y="60" width="40" height="54" rx="4" fill="#d4af37"/><rect x="195" y="52" width="40" height="62" rx="4" fill="#e07a5f"/><rect x="240" y="60" width="40" height="54" rx="4" fill="#81b29a"/></g><text x="215" y="140" text-anchor="middle" class="f5k">BC · HC · Dort</text>'
    return ""
def film():
    sc=""
    for i,(y,t,cap,k,c) in enumerate(FILM):
        sc+=(f'<g class="f5s{" on" if i==0 else ""}" data-i="{i}" style="--c:{c}"><rect width="420" height="300" fill="{c}" opacity=".08"/>{_scene(k,c)}'
             f'<text x="24" y="40" class="f5y">{y}</text><text x="24" y="66" class="f5t">{t}</text></g>')
    def _sublines(y,t,cap,c):
        parts=[p for p in re.split(r"(?<=[。；])",cap) if p]
        return f'<b class="f5line" style="--li:0;color:{c}">{y} · {t}</b>'+"".join(f'<span class="f5line" style="--li:{j+1}">{p}</span>' for j,p in enumerate(parts))
    caps="".join(f'<p class="f5c{" on" if i==0 else ""}" data-i="{i}">{_sublines(y,t,cap,c)}</p>' for i,(y,t,cap,k,c) in enumerate(FILM))
    dots="".join(f'<button type="button" class="f5d{" on" if i==0 else ""}" data-i="{i}" aria-label="第 {i+1} 镜：{y} {t}" style="--c:{c}"><i></i><span>{y}</span></button>' for i,(y,t,cap,k,c) in enumerate(FILM))
    yrs="".join(f'<button type="button" class="f5yr{" on" if i==0 else ""}" data-i="{i}" style="--c:{c}" aria-label="跳至第 {i+1} 镜：{y} {t}" title="{y} · {t}"><i></i><span>{y}</span></button>' for i,(y,t,cap,k,c) in enumerate(FILM))
    player=(f'<figure class="film5 reveal" data-film aria-label="动画短片：1561–1619 六个镜头"><div class="f5screen"><svg viewBox="0 0 420 300" role="img" aria-label="动画镜头">{sc}</svg>'
            f'<div class="f5bar"><button type="button" class="f5b" data-f="prev" aria-label="上一镜">⏮</button><button type="button" class="f5b f5play" data-f="play" aria-label="播放/暂停">▶</button><button type="button" class="f5b" data-f="next" aria-label="下一镜">⏭</button><span class="f5prog"><i></i></span></div>'
            f'<div class="f5timeline" role="group" aria-label="年代进度条（1561–1619）"><div class="f5track"><span class="f5fill"></span></div><div class="f5years">{yrs}</div></div></div>'
            f'<div class="f5side"><div class="f5dots">{dots}</div><div class="f5caps" aria-live="polite">{caps}</div></div>'
            '<figcaption>本站绘制的 SVG 动画（不联网、无视频文件）。进入视野才播放；系统开启「减少动态效果」时不自动播放。</figcaption></figure>')
    body=('<p>六个镜头把「写—送—乱—囚—死—存」串成一条因果链。看完能说出：<span class="mk-k">为什么写</span>（抗议逼迫、表明不是叛乱者）、<span class="mk-k">付了什么代价</span>、<span class="mk-k">为什么还在</span>。</p>'
          +player
          +mem("口诀：<b>写（1561）· 送（1562）· 乱（1566）· 囚（1567.3）· 死（1567.5.31）· 存（1619）</b>。")
          +note("带「CCI」的句子据 CCI 导言，引号内逐字；其余为一般史料。"))
    return L2("hs-film","2.10","动画短片：1561–1619 六个镜头",body)

# ---------- 3. 地图集三对 ----------
def atlas_more():
    b=L2("at-storm","3.12","风暴之年：1566 圣像破坏与 1567「西班牙之路」",
        '<p>信条请愿五年后，局势失控：1566 年夏野外讲道遍地，8 月圣像破坏风暴数周内从南到北；次年阿尔瓦公爵率军走「西班牙之路」北上镇压。德布利正死在这场镇压里（一般史料）。</p>'
        +maps5.block_storm()
        +stk(["时间","地点","事件","与 BC 的关系"],[
          ["1566.8.10","斯滕福德","圣像破坏开始","BC 36："+Q("BC 36","在不违反圣经的一切事上顺服他们")+"——信条不认可暴乱"],
          ["1566.8.20","安特卫普","大教堂圣像被砸；同年会议修订 BC","文本被改订，信条在动荡中成形"],
          ["1567.3","瓦朗谢讷","城陷，德布利被捕","BC 37：把冤屈交给审判的主"],
          ["1567.8","布鲁塞尔","阿尔瓦抵达，设除乱委员会","逼迫升级，流亡潮北上（见 3.6）"],
          ["1568.6","布鲁塞尔","埃格蒙特、霍恩被斩","八十年战争爆发（见 3.7）"]])
        +warn('<span class="mk-w">圣像破坏是德布利和信条发动的。</span> ✗ BC 36 明言顺服官长；一般史料也记德布利不赞成破坏圣像。风暴给了当局镇压的理由。')
        +mem("一条链：<b>请愿（1561）→ 风暴（1566）→ 镇压（1567）→ 战争（1568）</b>。"))
    bc9=Q("BC 9","我们甘愿接受《使徒信经》、《尼西亚信经》和《亚他拿修信经》")
    b+=L2("at-coun","3.13","BC 9 的地图：六个古代异端与四次大公会议",
        f'<p>BC 9 点名了六个人：马吉安、摩尼、帕克西亚、撒伯流、萨摩斯岛的保罗、亚流，然后说：{bc9}。把他们放回地图，就看见改革宗信条<b>接在古代大公教会上</b>：我们不是新宗教（BC 9–11）。</p>'
        +maps5.block_coun()
        +stk(["人物","地区","错在哪里","BC 的回应"],[
          ["马吉安","锡诺普 / 罗马","旧约的神与新约的神是两个","BC 1：独一的神；BC 4–5：新旧约同为正典"],
          ["摩尼","波斯","善恶二元，物质本恶","BC 12：父藉着道从无有中创造天地万物，恶不是另一个神"],
          ["帕克西亚","罗马","父自己受苦（父受苦论）","BC 8：三个位格真实有别"],
          ["撒伯流","罗马","一位神轮流戴三个「面具」","BC 8–9：父、子、圣灵各有其位格与工作"],
          ["萨摩斯岛的保罗","安提阿","耶稣只是被神能力充满的人","BC 10：子从永恒而生，与父同本质"],
          ["亚流","亚历山大","子是受造的","BC 10：子“非受造亦非被造”"]])
        +key("三大信经不是改革宗外加的传统，而是 BC 9 明说“甘愿接受”的公共信仰。信经守住「神是谁」，BC 再往前写「神怎样救人」。")
        +note("三大信经全文与背诵版见第十一部分。会议与人物的年代为一般史料。"))
    b+=L2("at-bibw","3.14","救恩史地理：九站走完整本圣经",
        '<p>BC 不是抽象命题，它背后是一段发生在真实地点的救恩史。九站从园子走到城，每一站都能在 BC 找到对应的条文。点经文可读和合本修订版。</p>'
        +maps5.block_bibw()
        +stk(["站","经文","救恩史","BC"],[
          ["① 伊甸","创2:15–17；3:15","受造、堕落、第一个福音应许","BC 14、17"],
          ["② 亚拉腊","创9:9–17","保存之约：神护理世界直到救赎完成","BC 13"],
          ["③ 吾珥","创12:1–3","呼召亚伯拉罕：万族因他的后裔得福","BC 17、34"],
          ["④ 西奈","出20:1–17","律法：影子与实体","BC 25"],
          ["⑤ 伯利恒","弥5:2；路2:4–7","道成肉身，大卫的子孙","BC 18–19"],
          ["⑥ 各各他","太27:33–50；罗4:25","补赎与称义","BC 20–23"],
          ["⑦ 耶路撒冷 · 五旬节","徒2:1–4,41–42","圣灵降临，教会诞生","BC 27–29"],
          ["⑧ 罗马","罗3:28；1:16–17","因信称义的福音传到外邦中心","BC 22–24"],
          ["⑨ 新耶路撒冷","启21:1–4","神与人同住，万事成全","BC 37"]])
        +mem("九站口诀：<b>园 · 山 · 召 · 律 · 生 · 死 · 灵 · 传 · 城</b>。")
        +hard("地点是真实的，但救恩史的重心不在地理而在约：同一位神在不同地点推进同一个应许（创3:15 → 启21:3）。"))
    return b

# ---------- 4. 钥节速记：经文 → 条文 ----------
def _rcuv(k):
    m=re.match(r"^(\D+)(\d+):(\d+)(?:-(\d+))?$",k)
    if not m: return None
    f=f"data/rcuv/{m.group(1)}_{m.group(2)}.json"
    if not os.path.exists(f): return None
    import v5
    raw=json.load(open(f,encoding="utf-8"))["raw"]; a=int(m.group(3)); z=min(int(m.group(4) or a),a+1)
    t="".join(v5.clean(raw.get(str(v),"")) for v in range(a,z+1)).replace("\n","")
    return t+("……" if int(m.group(4) or a)>z else "")
def verse_cards():
    from b37 import A
    from c_titles import BC37
    cards=""; n_ok=0
    for n in range(1,38):
        first=re.split(r"[；;]",A[n]["vs"])[0].strip().replace("–","-")
        r=[]; S.LAST[0]=None; S._link_text(first,r,"x")
        if not r: continue
        k=r[0][2][0]; t=_rcuv(k)
        if not t: continue
        n_ok+=1; g=next(c for _,a,z,c in G7 if a<=n<=z)
        cards+=(f'<button class="flip vflip reveal" aria-pressed="false" type="button" style="--c:{g}"><span class="fi"><span class="ff"><em>{H.escape(t)}</em><small>和合本修订版 · 这节经文是哪一条的钥节？</small></span>'
                f'<span class="fb"><b>BC {n} · {BC37[n][0]}</b><small>{first}</small><small>{BC37[n][1]}</small></span></span></button>')
    body=(f'<p>正面是 BC 每一条的第一节钥节（和合本修订版全文），背面是条号与标题。先看经文猜条文，再翻面核对——<b>把经文和条文焊在一起</b>。共 {n_ok} 张，颜色＝七群。</p>'
          f'<div class="flips vflips">{cards}</div>'
          +mem("用法：每天翻 5 张；猜对的放过，猜错的第二天再翻。配合 37 天计划（12.6）：每天读一条，就翻它的这张卡。"))
    return L2("mem-verse","12.8","钥节速记：看经文，说出是哪一条",body)
