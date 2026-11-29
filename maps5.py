# -*- coding: utf-8 -*-
"""v5 地图集新增三对：1566–67 风暴与「西班牙之路」、BC 9 点名的古代异端与大公会议、救恩史地理（经文可点）。"""
from maps import P, duo, GOLD, BLUE, GREEN, RED, VIO, ORG, CY
from c_common import Q

STORM=[
 P("斯滕福德 Steenvoorde",50.811,2.583,"1566 年 8 月 10 日，野外讲道后，圣像破坏风暴从这里的修道院开始（一般史料）。",ORG,"hub"),
 P("安特卫普 Antwerp",51.219,4.402,"1566 年 8 月 20 日，圣母大教堂的圣像被砸（一般史料）。同年安特卫普会议修订 BC 文本。",ORG,"city"),
 P("根特 Ghent",51.054,3.717,"1566 年 8 月 22 日前后波及根特（一般史料）。",ORG,"city"),
 P("图尔奈 Tournai",50.607,3.389,"1561 年信条抛过城墙之地；1566 年 8 月下旬风暴波及（一般史料）。",RED,"core"),
 P("瓦朗谢讷 Valenciennes",50.357,3.523,"1566 年底被围，1567 年 3 月城陷；5 月 31 日德布利在此殉道（一般史料；CCI：1567 年为主殉道）。",RED,"core"),
 P("阿姆斯特丹 Amsterdam",52.372,4.900,"8 月下旬风暴北上，数周内遍及北方诸省（一般史料）。",ORG,"city"),
 P("米兰 Milan",45.464,9.190,"1567 年夏，阿尔瓦公爵率西班牙老兵从意大利北上（一般史料）。",VIO,"hub"),
 P("尚贝里 Chambéry",45.564,5.917,"「西班牙之路」经萨伏依翻越阿尔卑斯（一般史料）。",VIO,"city"),
 P("贝桑松 Besançon",47.238,6.024,"经弗朗什-孔泰（哈布斯堡领地）北上（一般史料）。",VIO,"city"),
 P("南锡 Nancy",48.692,6.184,"穿过洛林（一般史料）。",VIO,"city"),
 P("卢森堡 Luxembourg",49.611,6.132,"进入十七省东南门户（一般史料）。",VIO,"city"),
 P("布鲁塞尔 Brussels",50.846,4.352,"1567 年 8 月阿尔瓦抵达，设「除乱委员会」（俗称「血腥议会」）；1568 年 6 月埃格蒙特与霍恩在此被斩，八十年战争由此爆发（一般史料）。",RED,"hub"),
]
COUN=[
 P("锡诺普 Sinope",42.026,35.151,"马吉安的故乡（约 2 世纪）；他割弃旧约、另立「两个神」（一般史料）。",RED,"hub"),
 P("罗马 Rome",41.902,12.496,"马吉安约 144 年被罗马教会逐出；帕克西亚、撒伯流在此传「一位神轮流显现」（一般史料）。古罗马信经是《使徒信经》的前身（一般史料）。",RED,"core"),
 P("泰西封 Ctesiphon",33.093,44.581,"摩尼（3 世纪）在波斯创摩尼教：善恶二元、物质为恶（一般史料）。",RED,"city"),
 P("安提阿 Antioch",36.202,36.160,"萨摩斯岛的保罗任主教，主张耶稣只是被神的能力充满的人，约 268 年被会议革职（一般史料）。",RED,"city"),
 P("亚历山大 Alexandria",31.200,29.918,"亚流在此主张「子是受造的」；亚他那修（约 296–373）在此为子的神性辩护（一般史料）。",GOLD,"core"),
 P("尼西亚 Nicaea",40.429,29.721,"325 年第一次大公会议：子与父同质，驳亚流（一般史料）。",GOLD,"core"),
 P("君士坦丁堡 Constantinople",41.008,28.978,"381 年第二次大公会议：确认圣灵的神性，形成今日所诵的《尼西亚信经》（一般史料）。",GOLD,"core"),
 P("以弗所 Ephesus",37.941,27.342,"431 年第三次大公会议：基督是一个位格（一般史料）。",BLUE,"city"),
 P("迦克墩 Chalcedon",40.985,29.027,"451 年第四次大公会议：基督一个位格、两个本性（一般史料）。",BLUE,"city"),
 P("勒兰 Lérins（高卢南部）",43.513,7.047,"《亚他那修信经》以他命名，一般认为约 5–6 世纪成于西方拉丁教会，高卢南部是常见推测（一般史料）。",GREEN,"city"),
]
BIBW=[
 P("吾珥 Ur",30.962,46.103,"神呼召亚伯兰（徒7:2–4；创12:1–3）：应许之线（BC 17、34）。",GOLD,"hub"),
 P("亚拉腊山 Ararat",39.702,44.299,"方舟停在亚拉腊山（创8:4），神与挪亚立约（创9:9–17）：保存之约（BC 13 护理）。",GREEN,"city"),
 P("西奈山（传统位置）",28.539,33.975,"颁布十诫（出20）：律法的影子与实体（BC 25）。",ORG,"hub"),
 P("约旦河",31.837,35.550,"基督受洗，父声、子身、灵降（太3:16–17）：三一的显现（BC 9）。",VIO,"city"),
 P("伯利恒 Bethlehem",31.705,35.200,"道成肉身（弥5:2；路2:4–7）：大卫的子孙（BC 18）。",RED,"core"),
 P("耶路撒冷 · 各各他",31.778,35.230,"十字架与空坟墓（太27:33；林前15:3–4）：补赎与称义（BC 20–23）；五旬节圣灵降临（徒2）：教会诞生（BC 27）。",RED,"core"),
 P("安提阿 Antioch",36.202,36.160,"门徒称为基督徒，差派宣教（徒11:26；13:1–3）：大公教会（BC 27）。",BLUE,"city"),
 P("罗马 Rome",41.902,12.496,"罗马书：人称义是因着信（罗3:28）——BC 引用第二多的书卷（BC 22–23）。",BLUE,"hub"),
 P("拔摩岛 Patmos",37.309,26.548,"约翰在拔摩见异象（启1:9）：神与人同住（启21:3）——末日审判与盼望（BC 37）。",CY,"city"),
]
CAP5={"storm":"概念位置；「西班牙之路」只画主要经停地，不是逐日行军路线（一般史料）。",
      "coun":"异端人物按活动地标注，年代为约数（一般史料）；BC 9 点名的六人以红色标出。",
      "bibw":"伊甸位置不可考，不入实时地图；西奈山取传统位置（Jebel Musa），学界另有他说。"}

def _pt(x,y,t,c,anchor="start",big=False):
    dx=-14 if anchor=="end" else (0 if anchor=="middle" else 14); dy=-16 if anchor=="middle" else 4
    return f'<g class="pt{" pulse core" if big else ""}" style="--c:{c}"><circle cx="{x}" cy="{y}" r="{11 if big else 8}"/><text x="{x+dx}" y="{y+dy}" text-anchor="{anchor}">{t}</text></g>'

def svg_storm():
    pts=[(300,150,"8.10 斯滕福德",ORG,"end"),(470,95,"8.20 安特卫普",ORG,"start"),(392,120,"8.22 根特",ORG,"end"),(350,205,"8.23 图尔奈",RED,"end"),
         (420,250,"瓦朗谢讷 ✝ 1567.5.31",RED,"start"),(560,45,"阿姆斯特丹",ORG,"start"),(780,420,"米兰 1567 夏",VIO,"end"),
         (640,370,"尚贝里",VIO,"end"),(660,310,"贝桑松",VIO,"start"),(650,250,"南锡",VIO,"start"),(610,200,"卢森堡",VIO,"start"),(470,170,"布鲁塞尔 1567.8",RED,"start")]
    g="".join(_pt(x,y,t,c,a,big=t.startswith(("瓦朗","布鲁"))) for x,y,t,c,a in pts)
    return f'''<svg class="sch s5" viewBox="0 0 860 460" role="img" aria-label="1566 圣像破坏风暴与 1567 西班牙之路示意图">
<defs><linearGradient id="gs5" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2a1430"/><stop offset="1" stop-color="#14223f"/></linearGradient>
<radialGradient id="fire5"><stop offset="0" stop-color="#ffb35c" stop-opacity=".55"/><stop offset="1" stop-color="#ff7a3c" stop-opacity="0"/></radialGradient></defs>
<rect width="860" height="460" rx="18" fill="url(#gs5)"/>
<text x="24" y="34" class="stitle">1566–1568：风暴、镇压与战争</text>
<text x="24" y="56" class="rg">橙＝1566 年 8 月圣像破坏风暴（数周内南北蔓延）　紫＝1567 年阿尔瓦的「西班牙之路」　红＝镇压与殉道</text>
<circle class="s5fire" cx="300" cy="150" r="70" fill="url(#fire5)"/><circle class="s5fire d2" cx="470" cy="95" r="60" fill="url(#fire5)"/><circle class="s5fire d3" cx="350" cy="205" r="55" fill="url(#fire5)"/>
<path class="dash s5o" d="M300,150 C330,120 360,118 392,120 S440,100 470,95 S530,60 560,45"/><path class="dash s5o delay" d="M300,150 C320,175 335,195 350,205 S400,240 420,250"/>
<path class="dash s5v" d="M780,420 C720,400 670,385 640,370 S655,330 660,310 S655,270 650,250 S620,215 610,200 S520,175 470,170"/>
<text x="700" y="455" class="sfoot" text-anchor="end">→ 1568 埃格蒙特、霍恩被斩：八十年战争爆发</text>
{g}
<text x="24" y="440" class="sfoot">因果：1561 信条请愿 → 1566 风暴（BC 36 不认可暴乱）→ 1567 镇压与殉道 → 1568 战争 → 信条南写北存</text>
</svg>'''

def svg_coun():
    her=[(110,120,"马吉安 · 锡诺普/罗马","两个神，割弃旧约"),(110,175,"摩尼 · 波斯","善恶二元"),(110,230,"帕克西亚 · 罗马","父受苦论"),
         (110,285,"撒伯流 · 罗马","一神三「面具」"),(110,340,"萨摩斯岛的保罗 · 安提阿","耶稣只是人"),(110,395,"亚流 · 亚历山大","子是受造的")]
    g=""
    for i,(x,y,a,b) in enumerate(her):
        g+=(f'<g class="s5her" style="--i:{i}"><rect x="{x-86}" y="{y-20}" width="236" height="40" rx="10"/><text x="{x-74}" y="{y-3}" class="h1">{a}</text>'
            f'<text x="{x-74}" y="{y+13}" class="h2">{b}</text><path d="M{x+150},{y} C{x+230},{y} {x+250},{250} {x+300},{250}" class="s5arr"/></g>')
    cs=[(520,110,"325 尼西亚","子与父同质",GOLD),(520,190,"381 君士坦丁堡","圣灵是主",GOLD),(520,270,"431 以弗所","基督一个位格",BLUE),(520,350,"451 迦克墩","一位格 · 二本性",BLUE)]
    for x,y,a,b,c in cs:
        g+=(f'<g class="s5cn" style="--c:{c}"><rect x="{x-10}" y="{y-24}" width="170" height="48" rx="12"/><text x="{x+4}" y="{y-4}" class="h1">{a}</text><text x="{x+4}" y="{y+14}" class="h2">{b}</text></g>')
    g+=('<g class="s5cr"><rect x="700" y="96" width="140" height="300" rx="14"/><text x="770" y="128" text-anchor="middle" class="h1">三大信经</text>'
        '<text x="770" y="170" text-anchor="middle" class="h2">使徒信经</text><text x="770" y="200" text-anchor="middle" class="h3">古罗马信经</text>'
        '<text x="770" y="250" text-anchor="middle" class="h2">尼西亚信经</text><text x="770" y="280" text-anchor="middle" class="h3">325 / 381</text>'
        '<text x="770" y="330" text-anchor="middle" class="h2">亚他那修信经</text><text x="770" y="360" text-anchor="middle" class="h3">约 5–6 世纪 · 西方</text></g>'
        '<path d="M680,250 L700,250" class="s5arr"/>')
    return f'''<svg class="sch s5" viewBox="0 0 860 460" role="img" aria-label="BC 9 点名的古代异端与大公会议示意图">
<defs><linearGradient id="gc5" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2b1420"/><stop offset=".55" stop-color="#1a1f3d"/><stop offset="1" stop-color="#14283a"/></linearGradient></defs>
<rect width="860" height="460" rx="18" fill="url(#gc5)"/>
<text x="24" y="34" class="stitle">BC 9：六个异端 → 四次会议 → 三大信经</text>
<text x="24" y="56" class="rg">左：BC 9 点名的异端（红）　中：古代大公会议　右：BC 9 “甘愿接受”的三大信经</text>
{g}
<text x="24" y="440" class="sfoot">记忆钩：错在「神是谁」（马吉安·摩尼）→ 错在「三与一」（帕克西亚·撒伯流）→ 错在「子是谁」（保罗·亚流）。</text>
</svg>'''

def svg_bibw():
    st=[(90,330,"伊甸","创2–3 · BC 14",GREEN),(170,200,"亚拉腊","创9 · 保存之约",GREEN),(250,300,"吾珥","创12 · BC 17",GOLD),(345,390,"西奈","出20 · BC 25",ORG),
        (440,250,"伯利恒","路2 · BC 18",RED),(520,330,"各各他","太27 · BC 21",RED),(600,230,"五旬节","徒2 · BC 27",BLUE),(690,320,"罗马","罗3 · BC 22",BLUE),(780,200,"新耶路撒冷","启21 · BC 37",CY)]
    d="M"+" ".join(f"{x},{y}" for x,y,*_ in st)
    g=f'<path d="{d}" class="dash s5path"/>'
    for i,(x,y,a,b,c) in enumerate(st):
        g+=(f'<g class="s5st" style="--c:{c};--i:{i}"><circle cx="{x}" cy="{y}" r="22"/><text x="{x}" y="{y+5}" text-anchor="middle" class="n">{i+1}</text>'
            f'<text x="{x}" y="{y+44}" text-anchor="middle" class="h1">{a}</text><text x="{x}" y="{y+62}" text-anchor="middle" class="h2">{b}</text></g>')
    acts=[(40,"创造",GREEN),(225,"堕落与应许",GOLD),(420,"救赎",RED),(640,"圣灵与教会",BLUE),(760,"成全",CY)]
    a="".join(f'<g class="s5act" style="--c:{c}"><rect x="{x}" y="72" width="{len(t)*15+24}" height="26" rx="13"/><text x="{x+12}" y="90">{t}</text></g>' for x,t,c in acts)
    return f'''<svg class="sch s5" viewBox="0 0 860 460" role="img" aria-label="救恩史地理示意图：从伊甸到新耶路撒冷">
<defs><linearGradient id="gb5s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#10243a"/><stop offset="1" stop-color="#2a1d12"/></linearGradient></defs>
<rect width="860" height="460" rx="18" fill="url(#gb5s)"/>
<text x="24" y="34" class="stitle">救恩史地理：九站走完整本圣经</text>
<text x="24" y="56" class="rg">从园子（伊甸）到城（新耶路撒冷）：每一站对应 BC 的一条</text>
{a}{g}
<text x="24" y="440" class="sfoot">圣约之线：亚当 → 挪亚 → 亚伯拉罕 → 摩西 → 大卫 → 基督 → 教会 → 成全</text>
</svg>'''

def block_storm():
    lines=[{"c":ORG,"w":3,"dash":"6 6","latlngs":[[50.811,2.583],[51.054,3.717],[51.219,4.402],[52.372,4.9]]},{"c":ORG,"w":3,"dash":"6 6","latlngs":[[50.811,2.583],[50.607,3.389],[50.357,3.523]]},
           {"c":VIO,"w":3,"dash":"10 6","latlngs":[[45.464,9.19],[45.564,5.917],[47.238,6.024],[48.692,6.184],[49.611,6.132],[50.846,4.352]]}]
    return duo("storm","1566 圣像破坏风暴与 1567「西班牙之路」",svg_storm(),STORM,CAP5["storm"],lines=lines,view=[48.6,5.6],z=5,maxZ=9)
def block_coun():
    lines=[{"c":GOLD,"w":3,"dash":"6 6","latlngs":[[40.429,29.721],[41.008,28.978],[37.941,27.342],[40.985,29.027]]}]
    return duo("coun","BC 9：古代异端与大公会议",svg_coun(),COUN,CAP5["coun"],lines=lines,view=[38.5,24],z=4,maxZ=8)
def block_bibw():
    lines=[{"c":GOLD,"w":3,"dash":"6 8","latlngs":[[39.702,44.299],[30.962,46.103],[28.539,33.975],[31.705,35.2],[31.778,35.23],[36.202,36.16],[41.902,12.496],[37.309,26.548]]}]
    return duo("bibw","救恩史地理：从伊甸到新耶路撒冷",svg_bibw(),BIBW,CAP5["bibw"],lines=lines,view=[35,32],z=4,maxZ=9)
