import re
# -*- coding: utf-8 -*-
"""第二部分：历史·地理·文化——十字架下的信条。"""
import json
from core import *
from c_common import *
from widgets import *
from whole import pagecore, stk, metro
from geo import mapsvg
import storymap as SM
import maps as ATLAS
GOLD,BLUE,GREEN,RED,VIO,ORG,CY="#d4af37","#5aa9e6","#81b29a","#e07a5f","#a78bfa","#e0a85f","#6bb8d6"
SHI='<span class="srcchip shi" title="教会史通识：本站整理">🏛 史</span>'
CCIc='<span class="srcchip cci">📘 CCI</span>'
PLACES=[("蒙斯 Mons",50.454,3.952,"约1522 德布利出生于此（一般史料）；后在此地作玻璃彩绘学徒（约）。",VIO,"birth"),
 ("伦敦 London",51.515,-0.083,"约1548–1552 德布利避难于伦敦的外侨教会（奥斯丁会堂，Austin Friars）（约）。",BLUE,"exile"),
 ("里尔 Lille",50.633,3.06,"约1552–1556 德布利在此秘密牧养“玫瑰教会”（约）；1555 年出版《基督教信仰的杖》（Le Baston de la foy）。",GOLD,"work"),
 ("洛桑 Lausanne",46.52,6.63,"约1556–1559 德布利在洛桑、日内瓦受教（伯撒、加尔文）（约）。",CY,"study"),
 ("日内瓦 Geneva",46.204,6.143,"加尔文主笔的法国信条（1559）的来源地；BC 借鉴之，但为独立信条（CCI）。",CY,"study"),
 ("巴黎 Paris",48.857,2.352,"1559 年法国改革宗第一次全国总会通过《法国信条》（Gallican Confession）。",VIO,"study"),
 ("图尔奈 Tournai",50.607,3.389,"1559–1561 德布利在此牧养秘密的“棕榈教会”；1561 年11月1–2日夜，信条抄本连同致腓利二世的信被抛过城堡围墙（一般史料）。",RED,"core"),
 ("色当 Sedan",49.70,4.94,"1561 年后德布利避难于色当，任布永公爵的牧师（约）。",VIO,"exile"),
 ("安特卫普 Antwerp",51.219,4.402,"1566 年安特卫普会议修订 BC（一般认为由弗朗西斯·尤尼乌斯协助）；同年8月圣像破坏运动波及此城。",GOLD,"synod"),
 ("瓦朗谢讷 Valenciennes",50.357,3.523,"1566–67 德布利在此牧养；城被围攻，1567年3月陷落；5月31日德布利在此被绞死殉道（一般史料；CCI：1567年为主殉道）。",RED,"core"),
 ("韦瑟尔 Wesel",51.66,6.62,"1568 年荷兰改革宗领袖在此会晤（CCI 教会规章导言）。",BLUE,"synod"),
 ("埃姆登 Emden",53.367,7.206,"1571 年流亡中的第一届荷兰改革宗总会（CCI 译作“伊顿”）；采纳 BC 作为合一的告白（一般史料）。",BLUE,"synod"),
 ("米德尔堡 Middelburg",51.5,3.61,"1581 年总会要求圣职人员签署 BC（一般史料）。",GREEN,"synod"),
 ("多德雷赫特 Dordrecht",51.813,4.69,"1574、1578 年总会；1618–19 年多特大会修订 BC 文字并纳入三项联合信条（CCI）。",GREEN,"synod"),
 ("海德堡 Heidelberg",49.41,8.69,"1563《海德堡要理问答》的出生地——三项联合信条之二。",GREEN,"synod"),
 ("马德里 Madrid",40.4168,-3.7038,"腓利二世的宫廷；1562 年 BC 抄本与请愿书送到国王手中（CCI）。",RED,"court")]
def lmap():
    data=[dict(n=n,la=la,lo=lo,t=t,c=c,k=k) for n,la,lo,t,c,k in PLACES]
    route=[[50.454,3.952],[51.515,-0.083],[50.633,3.06],[46.52,6.63],[46.204,6.143],[50.607,3.389],[49.70,4.94],[51.219,4.402],[50.357,3.523]]
    return ('<figure class="lmapf reveal"><div id="lmap" class="lmap" role="application" aria-label="交互地图：德布利的足迹与比利时信条的地理"></div>'
      +f'<script type="application/json" id="lmapdata">{json.dumps(dict(p=data,r=route),ensure_ascii=False)}</script>'
      +'<figcaption>交互地图（可缩放、点标记看说明）：<span style="color:#e07a5f">● 核心地点</span> · <span style="color:#d4af37">● 事奉</span> · <span style="color:#81b29a">● 总会</span> · 金色虚线＝德布利一生的足迹（约）。底图 © OpenStreetMap 贡献者。离线时请看下方 SVG 示意图。</figcaption></figure>')
def hero_svg():
    return '''<figure class="wall reveal" aria-label="动画：1561年图尔奈城堡围墙"><svg viewBox="0 0 900 300" role="img"><defs><linearGradient id="nsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1330"/><stop offset="1" stop-color="#27325e"/></linearGradient></defs>
<rect width="900" height="300" fill="url(#nsky)" rx="18"/><circle cx="760" cy="62" r="26" fill="#f3e2a0" opacity=".9"/><g fill="#fff" opacity=".7"><circle cx="90" cy="40" r="1.6"/><circle cx="200" cy="80" r="1.2"/><circle cx="330" cy="30" r="1.4"/><circle cx="600" cy="50" r="1.2"/><circle cx="460" cy="90" r="1"/></g>
<path d="M420 300V150h20v-18h22v18h22v-18h22v18h22v-18h22v18h22v-18h22v18h20V300z" fill="#3b3550" stroke="#5c5577"/><rect x="560" y="95" width="60" height="205" fill="#433c5c"/><path d="M552 95h76l-38-36z" fill="#2c2742"/><rect x="583" y="140" width="14" height="22" rx="7" fill="#f6c453" class="wlit"/>
<g class="scr"><rect x="-18" y="-10" width="36" height="20" rx="4" fill="#f1e3b5" stroke="#b08d3a"/><line x1="-12" y1="-3" x2="12" y2="-3" stroke="#b08d3a"/><line x1="-12" y1="3" x2="8" y2="3" stroke="#b08d3a"/></g>
<text x="40" y="230" class="wt1">1561 年 11 月 1–2 日夜 · 图尔奈</text><text x="40" y="262" class="wt2">一卷信条与一封信被抛过城堡围墙（一般史料记载）</text></svg><figcaption>动画示意（本站绘制）：信条越过城墙，到达总督与国王手中。CCI 记载：第二年（1562）抄本连同请愿书送到腓利二世手中。</figcaption></figure>'''
def img(f,cap,lic,url):
    return f'<figure class="pic reveal"><img src="assets/img/{f}" alt="{cap}" loading="lazy" decoding="async"><figcaption>{cap} · <a href="{url}" target="_blank" rel="noopener">{lic} · Wikimedia Commons ↗</a></figcaption></figure>'

def tl_ids(h):
    i=[0]
    def f(m):
        i[0]+=1; return f'<li id="tl-{i[0]}" class="reveal"'
    return re.sub(r'<li class="reveal"',f,h)
_CAT={"1517":"教会","1523":"教会","1550":"政治","1555":"政治","1559":"文本","1561":"文本","1562":"文本","1563":"文本","1566":"教会","1567":"政治","1568":"政治","1571":"教会","1574–81":"教会","1581":"政治","1618–19":"文本","1905":"文本","今天":"教会"}
_CC={"教会":"#5aa9e6","政治":"#e07a5f","文本":"#d4af37"}
def clicktl(tl):
    """v5.2 M1：可点击的 SVG 时间轴，点站点跳到下方详表对应条目。"""
    import html as _h
    n=len(tl); step=118; W=120+step*(n-1)+60; H=300; y=150
    o=[f'<figure class="metro clicktl reveal"><p class="shint">← 左右滑动 · 点站点跳到下方详表 →</p><div class="ctl-leg"><i style="--c:{_CC["教会"]}">教会</i><i style="--c:{_CC["政治"]}">政治</i><i style="--c:{_CC["文本"]}">文本</i></div><div class="mscroll"><svg viewBox="0 0 {W} {H}" style="min-width:{W}px" role="img" aria-label="可点击的时间轴：1517 到今天">']
    o.append(f'<line x1="60" y1="{y}" x2="{W-60}" y2="{y}" class="ctl-line"/>')
    for k,(yr,t,d,c) in enumerate(tl):
        x=60+k*step; up=(k%2==0); cat=_CAT.get(yr,"教会"); col=_CC[cat]
        yy=y-46 if up else y+46
        lab=t if len(t)<=9 else t[:8]+"…"
        o.append(f'<a href="#tl-{k+1}" class="ctl-a" aria-label="{_h.escape(yr+" "+t)}"><g class="ctl-g" style="--c:{col}"><line x1="{x}" y1="{y}" x2="{x}" y2="{yy}" class="ctl-stem"/><circle cx="{x}" cy="{y}" r="13" class="ctl-dot"/><circle cx="{x}" cy="{y}" r="24" class="ctl-hit"/>')
        if up:
            o.append(f'<text x="{x}" y="{yy-30}" class="ctl-y" text-anchor="middle">{yr}</text><text x="{x}" y="{yy-10}" class="ctl-t" text-anchor="middle">{_h.escape(lab)}</text>')
        else:
            o.append(f'<text x="{x}" y="{yy+24}" class="ctl-y" text-anchor="middle">{yr}</text><text x="{x}" y="{yy+44}" class="ctl-t" text-anchor="middle">{_h.escape(lab)}</text>')
        o.append('</g></a>')
    o.append('</svg></div><figcaption>可点击时间轴：1517 → 1561 → 1566 → 1618–1619 → 今天。颜色区分教会、政治、文本三类事件；点任一个站点，跳到下方详表的对应条目。</figcaption></figure>')
    return "".join(o)


def lowlands():
    """v5.2 M2：低地社会剖面（本站绘制 SVG）＋两幅公有领域图像。"""
    L=[("🎶","信仰生活","日内瓦诗篇在瓦隆传唱；1561 年图尔奈信徒公开唱诗游行；1566 年露天讲道盛行。","#b49cff"),
       ("📚","印刷与书籍","安特卫普是欧洲印刷中心；新教书册秘密流通，读禁书可被处死（1550 告示）。","#5aa9e6"),
       ("🧵","行会与手工业","毛纺、挂毯（图尔奈）、玻璃与印刷业发达；工匠识字率较高，福音借师徒与行会流传。","#e0a458"),
       ("🏙️","商业城市","布鲁日、根特、安特卫普等城市自治传统强，商人往来频繁，思想随贸易流动。","#81b29a"),
       ("🗣️","语言与土地","南部瓦隆说法语（BC 以法文写成），北部多说荷兰语（1562 年荷兰文译本）；“比利时”源自拉丁文 Belgica，指整个低地国家。","#e07a5f")]
    import textwrap
    W=900; rows=[]
    for i,(e,t,d,c) in enumerate(L):
        inset=i*26; wid=W-250-2*inset
        lines=textwrap.wrap(d, width=int(wid/14.5))
        rows.append((e,t,lines,c,inset))
    hs=[max(66,48+len(r[2])*19) for r in rows]
    H=56+sum(h+8 for h in hs)
    o=[f'<figure class="socx reveal"><p class="shint">← 左右滑动看全图 →</p><div class="mscroll"><svg viewBox="0 0 {W} {H}" style="min-width:720px" role="img" aria-label="低地社会剖面：信仰生活、印刷与书籍、行会与手工业、商业城市、语言与土地">']
    o.append('<text x="450" y="34" class="socx-h" text-anchor="middle">低地社会剖面（16 世纪）· 从信仰生活到底层土壤</text>')
    y=50
    for (e,t,lines,c,inset),h in zip(rows,hs):
        o.append(f'<g style="--c:{c}"><path d="M{40+inset} {y}H{W-40-inset}L{W-66-inset} {y+h}H{66+inset}Z" class="socx-l"/>'
                 f'<text x="{84+inset}" y="{y+h/2+9:.0f}" class="socx-e">{e}</text><text x="{122+inset}" y="{y+25}" class="socx-t">{t}</text>'
                 + "".join(f'<text x="{122+inset}" y="{y+46+k*19}" class="socx-d">{ln}</text>' for k,ln in enumerate(lines)) + '</g>')
        y+=h+8
    o.append('</svg></div><figcaption>低地社会剖面（本站绘制示意图）：越往下越是社会的基础，越往上越接近信徒的信仰生活。内容为本站依据一般史料整理的归纳。</figcaption></figure>')
    return "".join(o)

def part_hist():
    b=pagecore("1561 年，在西班牙哈布斯堡王朝的火刑与“血腥告示”之下，一位牧师为受逼迫的信徒写下“我们相信”——既向国王陈情（我们不是叛乱者），也向教会宣告（这是真基督教信仰）。",
               "1522 生 · 1561 写 · 1562 呈 · 1566 修 · 1567 殉 · 1571 采 · 1619 定",
               "通史细节（城堡抛信、日期、地点）多据一般史料，有的带“约”；CCI 原文的记载单独标出 📘。")
    b+=L2("hs-wall","2.1","一幕：图尔奈城墙下的信条",hero_svg()
        +'<p>'+CCIc+' CCI 的 BC 导言说：16世纪荷兰的教会'+M_bc("受到罗马天主教政府极为残酷的逼迫")+'；德布利写信条，是为了抗议逼迫，并'+M_bc("向逼迫者表明改革宗信徒不是人们所指控的“叛乱者”，而是照着圣经宣告真基督教信仰的守法公民")+'。请愿书说他们宁愿'+M_bc("“背受鞭笞，舌被刀割，身受火刑”")+'，也不否认信条中的真理。</p>'
        +key("<b>一句话：</b>比利时信条是一份<b>“殉道者的告白”</b>——它的语气克制、条理清楚，因为它要给国王看；它的内容饱满、温暖，因为它要给受苦的会众用。"))
    st=story([("蒙斯的少年（约1522）","生于埃诺省蒙斯的天主教家庭；青年时读圣经而归信（一般史料）。"),
              ("伦敦的避难（约1548）","查理五世的“血腥告示”（1550）前后，逃往英格兰爱德华六世治下的伦敦外侨教会。"),
              ("里尔的地下牧者（约1552）","回到低地国家秘密传道；1555 年出版《基督教信仰的杖》，以教父著作驳罗马。"),
              ("日内瓦的学生（约1556–59）","在洛桑与日内瓦受教于伯撒、加尔文；熟悉《法国信条》（1559）。"),
              ("图尔奈的“棕榈教会”（1559–61）","在图尔奈牧养秘密会众；1561 年秋会众公开唱诗游行，引来镇压。"),
              ("城墙与国王（1561–62）","信条抄本被抛进图尔奈城堡（一般史料）；CCI：1562 年抄本连同请愿书送到腓利二世手中。"),
              ("流亡与修订（1561–66）","避难色当；1566 年安特卫普会议修订文本；同年圣像破坏运动爆发。"),
              ("瓦朗谢讷的殉道（1567）","城被围、陷落；德布利被捕，狱中写信安慰妻子与母亲；5月31日被绞死。CCI：于1567年为主殉道。"),
              ("信条的生命（1571–1619）","埃姆登（1571）采纳；米德尔堡（1581）要求签署；多特大会（1618–19）修订并纳入三项联合信条（CCI）。")])
    b+=L2("hs-story","2.2","故事线：德布利的一生与一份信条的诞生",st+SM.block("bc")
        +note("故事线前 8 步的人物细节属教会史通识（本站整理，部分年份为约数）；CCI 记载的部分在文中注明。"))
    tl=[("1517","路德九十五条","宗教改革开端；低地国家很快受影响。","#a78bfa"),
        ("1523","布鲁塞尔首批殉道者","两位奥古斯丁会修士被烧死，是新教第一批殉道者（一般史料）。",RED),
        ("1550","“血腥告示”","查理五世颁布严厉的反异端告示：读禁书、秘密聚会可处死（一般史料）。",RED),
        ("1555","腓利二世继位","接掌低地十七省；1559 年后离开，由帕尔马的玛格丽特摄政。",RED),
        ("1559","法国信条","加尔文主笔、法国总会通过；BC 借鉴之（CCI：比 BC 早两年）。",CY),
        ("1561","BC 写成","法文 Confession de foy；CCI：为抗议逼迫、表明不是叛乱者而写。",GOLD),
        ("1562","呈送国王；荷兰文译本","CCI：抄本与请愿书送到腓利二世手中。",GOLD),
        ("1563","海德堡要理问答","三项联合信条之二诞生于普法尔茨。",GREEN),
        ("1566","安特卫普会议·圣像破坏","BC 文本修订；8 月圣像破坏运动；露天讲道（hagenpreken）盛行。",ORG),
        ("1567","德布利殉道；阿尔瓦公爵到任","5 月 31 日瓦朗谢讷；阿尔瓦设“动乱委员会”（俗称血腥议会）。",RED),
        ("1568","韦瑟尔会晤；八十年战争开始","CCI 教会规章导言提到韦瑟尔会晤。",BLUE),
        ("1571","埃姆登总会","流亡中的第一届总会；BC 成为合一的告白（CCI：伊顿）。",BLUE),
        ("1574–81","多特、米德尔堡总会","要求牧者签署 BC（一般史料；CCI：16世纪最后三十年几次总会审议并正式采纳）。",GREEN),
        ("1581","《誓绝法案》","北方诸省宣布不再效忠腓利二世。",VIO),
        ("1618–19","多特大会","修订 BC 的法文与荷兰文本（主要在文字），纳为三项联合信条之一（CCI）。",GREEN),
        ("1905","第36条删句","荷兰改革宗教会（GKN）总会删去一句（CCI 注）。",CY),
        ("今天","华人改革宗","CCI《赞美手册》中文版与《中国改革宗教会敬拜手册》（2015）收录全文。",GOLD)]
    b+=L2("hs-tl","2.3","时间线：从路德到今天（1517–）",clicktl(tl)+metro("比利时信条时间线",[(y,t,s[:12],c) for y,t,s,c in tl[3:13]],"动画时间轴（左右滑动）· 详表见下")+tl_ids(timeline(tl)))
    pts=["图尔奈（杜内克）","瓦朗谢讷","里尔","蒙斯","布鲁塞尔","根特","安特卫普","米德尔堡","阿姆斯特丹","莱顿","多德雷赫特","韦瑟尔","埃姆登"]
    m=mapsvg("bch","图尔奈与低地国家：BC 的土地（SVG 示意）",pts,routes=[("图尔奈（杜内克）","瓦朗谢讷"),("图尔奈（杜内克）","埃姆登"),("安特卫普","米德尔堡")],hl=("图尔奈（杜内克）","瓦朗谢讷"),bbox=(2,9.5,49.6,54),
       off={"图尔奈（杜内克）":(14,-10,'start'),"瓦朗谢讷":(-14,10,'end'),"里尔":(-14,-8,'end'),"蒙斯":(14,16,'start'),"布鲁塞尔":(14,-10,'start'),"根特":(-14,-8,'end'),"安特卫普":(14,-6,'start'),"米德尔堡":(-14,-6,'end'),"阿姆斯特丹":(14,-8,'start'),"莱顿":(-14,-8,'end'),"多德雷赫特":(14,18,'start'),"韦瑟尔":(14,12,'start'),"埃姆登":(14,-8,'start')},
       blobs=[("南部：瓦隆与佛兰德",2.9,50.45,1.0,0.5,GOLD,"below"),("北部：荷兰、泽兰",4.7,52.0,1.1,0.7,BLUE)],cap="；SVG 示意图，不绘海岸线；图尔奈即荷语 Doornik。")
    b+=L2("hs-map","2.4","地理：德布利的足迹与信条的版图",ATLAS.block_bres()+m+ATLAS.hist_more()
        +stk(["地点","今属","与 BC 的关系"],[[n,{"蒙斯 Mons":"比利时","图尔奈 Tournai":"比利时","安特卫普 Antwerp":"比利时","瓦朗谢讷 Valenciennes":"法国","里尔 Lille":"法国","色当 Sedan":"法国","巴黎 Paris":"法国","韦瑟尔 Wesel":"德国","埃姆登 Emden":"德国","海德堡 Heidelberg":"德国","米德尔堡 Middelburg":"荷兰","多德雷赫特 Dordrecht":"荷兰","伦敦 London":"英国","洛桑 Lausanne":"瑞士","日内瓦 Geneva":"瑞士","马德里 Madrid":"西班牙"}[n],t] for n,_,_,t,_,_ in PLACES])
        +key("<b>地理记忆：</b>“南写北存”——信条写在南方法语区（图尔奈、瓦朗谢讷），逼迫最重；后来在北方（荷兰、泽兰）和流亡地（埃姆登）存活、被采纳，最终在多德雷赫特定稿。"))
    cul=[("🗣️","法语写成的“荷兰”信条","BC 原文是法文（Confession de foy），作者来自说法语的瓦隆地区；1562 年才译成荷兰文。名字“比利时”来自拉丁文 Belgica＝整个低地国家。",GOLD),
         ("🧵","商业城市与手工业","佛兰德与埃诺的毛纺、挂毯（图尔奈）、玻璃与印刷业发达；工匠与商人识字率高，福音书册随贸易流传。",ORG),
         ("📚","印刷与禁书","安特卫普是欧洲印刷中心；新教书籍秘密流通，读禁书可被处死（1550 告示）。",BLUE),
         ("🎶","唱诗篇的教会","马罗与伯撒的法文诗篇（日内瓦诗篇）在瓦隆地区传唱；1561 年图尔奈信徒公开唱诗游行；1566 年达森（Datheen）出版荷兰文诗篇。",GREEN),
         ("🌳","露天讲道","1566 年“篱笆讲道”（hagenpreken）：成千上万人在城外田野听道，武装护卫。",GREEN),
         ("✝️","十字架下的教会","Kerken onder het kruis：秘密聚会、化名、轮换地点；长老执事在地下治理——这正是 BC 27–32 的处境。",RED),
         ("🚢","流亡教会网络","伦敦、埃姆登、韦瑟尔、法兰克福的外侨教会是避难所、训练所与印刷所；第一届总会在德国境内的埃姆登召开。",VIO),
         ("👑","哈布斯堡与西班牙","十七省属哈布斯堡家族；腓利二世以西班牙为中心统治，宗教裁判与驻军引发贵族与城市的反抗，最终导致八十年战争（1568–1648）。",RED)]
    b+=L2("hs-culture","2.5","文化与区域特征：低地国家的土壤",cards(cul,"g4")
        +lowlands()
        +img("tournai.jpg","图尔奈圣母主教座堂内景（今貌）——德布利事奉之城","CC BY 3.0 Jean-Pol GRANDMONT","https://commons.wikimedia.org/wiki/File:Notre-Dame_de_Tournai_-_Jub%C3%A9_1.JPG")
        +img("beeldenstorm1566.jpg","1566 年安特卫普圣像破坏（霍根伯格铜版画）","Public domain · Frans Hogenberg","https://commons.wikimedia.org/wiki/File:Beeldenstorm_(Iconoclastic_Fury)_in_Antwerpen_1566_Frans_Hogenberg.jpg")
        +hard("<b>圣像破坏与“不是叛乱者”的张力：</b>德布利等牧者反对暴力破坏，但 1566 年的圣像破坏运动使政府把所有改革宗都视为叛乱者，直接导致阿尔瓦的镇压与德布利的殉道。这就是第36条“谴责造反者”的现实背景。"))
    b+=L2("hs-why","2.6","为什么写：五重处境与 BC 的回应",
        stk(["处境","BC 的回应","条目"],[
          ["罗马天主教政府的残酷逼迫（CCI）","公开、条理清楚地宣告“我们相信”，表明信仰与古代大公教会一致","1、8–11、9（接受三大信经）"],
          ["被指控为叛乱者（CCI）","宣告顺服官长、纳税、为他们祷告；谴责造反的重洗派","36"],
          ["与罗马教会的分歧","圣经的充分性、唯一中保、因信称义、真教会的标志、两个圣礼","5–7、21–26、29、33–35"],
          ["与重洗派的混淆","基督从马利亚取肉身、婴孩洗礼、官长与起誓","18、34、36"],
          ["分散的地下教会需要合一","一份共同的信仰告白＋教会治理原则","27–32"]])
        +img("valenciennes1567.jpg","1567 年瓦朗谢讷被攻陷（同时代版画）——德布利殉道之城","CC0 · Rijksmuseum","https://commons.wikimedia.org/wiki/File:Inname_van_Valenciennes,_1567,_RP-P-2016-1302-14.jpg"))
    b+=L2("hs-text","2.7","文本的流变：从 1561 法文到今天的中文",
        stk(["年份","版本/事件","说明"],[
          ["1561","法文初版","Confession de foy，德布利主笔，或有萨拉维亚（Adrian Saravia）等人协助（一般史料）。"],
          ["1562","荷兰文译本","在低地国家北部流传。"],
          ["1566","安特卫普会议修订","文字修订，一般认为尤尼乌斯（Franciscus Junius）参与。"],
          ["1571","埃姆登总会","与《法国信条》一同签署，作为合一的告白（一般史料）。"],
          ["1581","拉丁文本","供国际改革宗教会阅读。"],
          ["1618–19","多特大会定本","CCI：经仔细修订（主要在文字方面而不是内容方面），正式纳入。"],
          ["1905","第36条删句","CCI 注：在荷兰改革宗教会（GKN）总会删去一句。"],
          ["今天","中文本","CCI《赞美手册》中文版（本站逐字依据）；《中国改革宗教会敬拜手册》2015 版（你提供的 PDF，第11–47页）。"]])
        +note("CCI 与 2015 手册两个中文本的逐字差异，见来源页（本站对照程序自动列出）；本站正文一律以 CCI 为准。"))
    b+=L2("hs-ppl","2.8","人物：信条背后的面孔",people([
        ("德布利 Guido de Brès","约1522–1567","主笔；牧师、作家、殉道者。CCI：荷兰改革宗教会的牧师，于1567年为主殉道。",GOLD),
        ("凯瑟琳·拉蒙 Catherine Ramon","德布利之妻","德布利狱中写信安慰她：“你嫁给的是一位必死的人……”（大意，一般史料）。",RED),
        ("加尔文 John Calvin","1509–1564","《法国信条》主笔；BC 借鉴其结构（CCI）。",CY),
        ("伯撒 Theodore Beza","1519–1605","日内瓦学院院长，德布利的老师之一（一般史料）。",CY),
        ("尤尼乌斯 Franciscus Junius","1545–1602","1566 年协助修订 BC（一般史料）；后为莱顿大学教授。",BLUE),
        ("腓利二世 Philip II","1527–1598","西班牙与低地国家君主；CCI：抄本与请愿书送到他手中。",RED),
        ("阿尔瓦公爵 Duke of Alba","1507–1582","1567 年起镇压低地国家，设“动乱委员会”。",RED),
        ("沉默者威廉 William of Orange","1533–1584","领导反抗西班牙；后公开归向改革宗（一般史料）。",ORG)])
        +img("dort1618.jpg","多特大会（1618–19）同时代版画——BC 在此定稿","Public domain","https://commons.wikimedia.org/wiki/File:The-Synod-of-Dort-in-a-seventeenth-century-Dutch-engraving.jpg"))
    b+=L2("hs-letters","2.9","狱中的安慰：殉道者怎样活出第13、37条",
        '<p>德布利在瓦朗谢讷的地牢里（俗称“黑洞” Brunain）写了多封信。这些信的内容，正是他所写信条的活见证（以下为一般史料的大意转述，非逐字引文）：</p>'
        +cards([("💌","致妻子","他提醒妻子：神早在他们结婚前就知道这一天；不要因为丈夫的死而悲伤过度，要在神的护理里得安慰。→ 对照第13条："+Q("BC 13","任何事临到我们皆非出于偶然，都有我们仁慈天父的管理在其中"),RED),
                ("🙏","致母亲","他说自己为义受苦是荣耀而非羞耻。→ 对照第37条："+Q("BC 37","他们所信的，虽然目前被许多审判官和民事长官定为异端邪说，但到那时，却要被神子承认为真信仰"),GOLD),
                ("⛓️","致会众","他劝勉信徒坚守所领受的道，不要因逼迫离开教会。→ 对照第28条："+Q("BC 28","即使统治者的政令反对，甚至面临身体受罚或死亡时也当如此"),GREEN)],"g3")
        +app("今天读 BC，不只是读教义条文；它是一个殉道者用生命盖章的告白。当你说“我们相信”时，你站在德布利和千千万万殉道者中间。"))
    import c_v5; b+=c_v5.film()
    return L1("hist","二","历史·地理·文化：十字架下的信条","map","时间线、故事线、交互地图、文化区域特征、文本流变、人物与狱中书信。",b)
def M_bc(p):
    t=" ".join(J("bc")["intro"]); assert p in t,p; return "“"+p.strip("“”")+"”" if not p.startswith("“") else p
