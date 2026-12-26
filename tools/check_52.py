"""52 主日标题一致性（v5 结构）：c_titles.HC52 = hct.html 三级标题 = 各页目录（tk 树）= hct 图标记忆地图。"""
import re,html,sys
sys.path.insert(0,'.')
from c_titles import HC52
T={n:v[0] for n,v in HC52.items()}
def rd(f): return open(f,encoding='utf-8').read()
bad=0
def chk(name,got):
    global bad
    miss=[n for n in range(1,53) if got.get(n)!=T[n]]
    print(name,'OK' if not miss else f'MISMATCH {miss[:5]} {[(got.get(n),T[n]) for n in miss[:2]]}'); bad+=bool(miss)
h=rd('hct.html')
chk('hct.html 正文',{int(a):html.unescape(b) for a,b in re.findall(r'<section class="l3[^"]*" id="ld(\d+)"><h\d class="l3h">.*?<span class="l3x">主日\d+ · (.*?)</span>',h)})
chk('hct.html 图标地图',{int(a):html.unescape(b) for a,b in re.findall(r'<a class="icm-t" href="#ld(\d+)"[^>]*><b>\d+</b><small>(.*?)</small>',h)})
for f in ('hct.html','index.html','memory.html','guide.html'):
    chk(f+' 目录',{int(a):html.unescape(b) for a,b in re.findall(r'<a href="hct\.html#ld(\d+)" data-s="ld\d+">.*?<span class="tk-t">主日\d+ · (.*?)</span>',rd(f))})
sys.exit(1 if bad else 0)
