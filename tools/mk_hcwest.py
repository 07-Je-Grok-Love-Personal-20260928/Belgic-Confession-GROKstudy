# 生成 data/hc_west.json，并核对每个摘录都是原文的逐字片段
import re,html,json
def qs(f):
    s=open(f,encoding='utf-8',errors='ignore').read()
    t=html.unescape(re.sub(r'<[^>]+>',' ',s)); t=re.sub(r'\s+',' ',t)
    ms=list(re.finditer(r'Q\.\s*(\d+)\.\s*(.*?)\s*A\.\s*(.*?)(?=\s*Q\.\s*\d+\.|$)',t))
    return {int(m.group(1)):m.group(3).strip() for m in ms}
sc=qs('/tmp/sc.html'); lc=qs('/tmp/lc.html')
hc=json.load(open('data/hc.json'))
def hcq(n):
    for ld in hc['lds']:
        cur=None
        for b in ld['blocks']:
            if b['t']=='h4':
                m=re.match(r'(\d+)',b['x']); cur=int(m.group(1)) if m else None
            elif b['t']=='p' and cur==n and b['x'].startswith('答'):
                return re.sub(r'⟦\d+⟧','',b['x'])[2:].lstrip('：: ')
R=[
 (1,1,"我的身体和灵魂都不属于我自己",1,"glorify God, and to enjoy him forever",1,"glorify God, and fully to enjoy him forever","HC 以“安慰”开头（归属于基督）；WSC/WLC 以“荣耀神”开头。"),
 (3,6,"神将人造得甚好",10,"in knowledge, righteousness and holiness",17,"in knowledge, righteousness, and holiness","都讲人按神的形像被造。"),
 (7,21,"认定神在圣经中向我们启示的一切皆为真理",86,"receive and rest upon him alone for salvation",72,"wrought in the heart of a sinner by the Spirit","真信心：认识、认同并信靠。"),
 (8,25,"你为什么说有三位",6,"these three are one God, the same in substance",9,"There be three persons in the Godhead","三位一体。"),
 (10,27,"神藉着他全能、永在的能力",11,"his most holy, wise and powerful preserving",18,"preserving and governing all his creatures","神的护理。"),
 (12,31,"作我们的大先知和教师",23,"a prophet, of a priest, and of a king",42,"the offices of prophet, priest, and king","基督的三重职分。"),
 (23,60,"唯独藉着真心信靠耶稣基督",33,"only for the righteousness of Christ imputed to us",70,"not for anything wrought in them, or done by them","称义是神白白的作为，唯独因信领受基督的义。"),
 (25,66,"圣洁的、可见的标志和印记",92,"an holy ordinance instituted by Christ",162,"an holy ordinance instituted by Christ in his church","圣礼是记号与印证。"),
 (26,69,"正如水洗去人身体的污秽一样",94,"doth signify and seal our ingrafting into Christ",165,"to be a sign and seal","洗礼表明并印证。"),
 (27,74,"婴孩也要受洗吗",95,"the infants of such as are members of the visible church are to be baptized",166,"infants descending from parents","婴孩洗礼（HC 一栏是问句）。"),
 (28,75,"为的是记念他",96,"his death is showed forth",168,"his death is showed forth","圣餐。"),
 (32,86,"为基督所赐的一切恩惠向神表明我们的感恩",35,"enabled more and more to die unto sin, and live unto righteousness",75,"renewed in their whole man","得救之后的感恩与成圣。"),
 (34,92,"什么是神的律法？",41,"The moral law",98,"The moral law","神的律法与十诫（HC 一栏是问句）。"),
 (38,103,"特别在安息日",60,"spending the whole time in the public and private exercises",117,"in the public and private exercises of God’s worship","主日：HC 强调教会聚集与听道；威斯敏斯特强调整日。"),
 (45,116,"祷告是感恩中最重要的一部分",98,"an offering up of our desires unto God",178,"an offering up of our desires unto God","祷告。"),
]
bad=[];out=[]
qtext={}
for ld in hc['lds']:
    for b in ld['blocks']:
        if b['t']=='h4':
            m=re.match(r'(\d+)',b['x'])
            if m: qtext[int(m.group(1))]=b['x']
for ld,q,hx,sn,sx,ln,lx,note in R:
    a=hcq(q) or ''
    if hx not in a and hx not in qtext.get(q,''): bad.append(('HC',q,hx,a[:80]))
    if sx not in sc.get(sn,''): bad.append(('WSC',sn,sx,sc.get(sn,'')[:120]))
    if lx not in lc.get(ln,''): bad.append(('WLC',ln,lx,lc.get(ln,'')[:120]))
    out.append(dict(ld=ld,q=q,hc=hx,hcq=q in (74,92),wsc=sn,wscx=sx,wlc=ln,wlcx=lx,note=note))
print('bad',bad)
json.dump(out,open('data/hc_west.json','w'),ensure_ascii=False,indent=0)
