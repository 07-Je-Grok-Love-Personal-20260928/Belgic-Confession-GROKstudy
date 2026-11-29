"""v5 经文弹窗点击测试（多轮）：开/再点关/Esc/外部点击/切换，位置在视口内，文本非空。用法: PASSES=3 python3 tools/qa_pop5.py [pages]"""
import sys,os,glob,random
from playwright.sync_api import sync_playwright
pages=sys.argv[1:] or sorted(glob.glob('*.html'))
P=int(os.environ.get('PASSES','2'));base='file://'+os.getcwd()+'/'
ST="()=>{const p=document.getElementById('svpop');if(!p)return null;const r=p.getBoundingClientRect();return {h:p.hidden||getComputedStyle(p).display=='none'||getComputedStyle(p).visibility=='hidden',l:r.left,r:r.right,t:r.top,b:r.bottom,W:innerWidth,H:innerHeight,tx:(p.querySelector('.svb')||p).innerText.trim(),n:document.querySelectorAll('#svpop').length}}"
fails=[];tot=0
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for W,H,mob in ((390,844,True),(820,1180,True),(1366,860,False)):
        ctx=b.new_context(viewport={'width':W,'height':H},is_mobile=mob,has_touch=mob)
        for f in pages:
            pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
            pg.goto(base+f);pg.wait_for_timeout(700)
            n=pg.evaluate("document.querySelectorAll('main .sv').length")
            if not n: pg.close();continue
            for ps in range(P):
                idx=sorted(random.sample(range(n),min(4,n)))
                for k,i in enumerate(idx):
                    tot+=1
                    pg.evaluate("i=>{document.querySelectorAll('.sv5t').forEach(e=>e.classList.remove('sv5t'));const e=document.querySelectorAll('main .sv')[i];e.classList.add('sv5t');e.closest('details')&&(e.closest('details').open=true);e.scrollIntoView({block:'center',behavior:'instant'})}",i);pg.wait_for_timeout(250)
                    el=pg.locator('.sv5t')
                    if not el.is_visible(): continue
                    el.click();pg.wait_for_timeout(450);s=pg.evaluate(ST)
                    bad=[]
                    if not s or s['h']: bad.append('not open')
                    else:
                        if s['l']<-1 or s['r']>s['W']+1 or s['t']<-1 or s['b']>s['H']+1: bad.append('off-viewport %s'%[round(s[x]) for x in 'lrtb'])
                        if len(s['tx'])<4 or '未收录' in s['tx'] or 'undefined' in s['tx']: bad.append('text:'+s['tx'][:30])
                    mode=k%3
                    if mode==0: el.click()
                    elif mode==1: pg.keyboard.press('Escape')
                    else: pg.mouse.click(W-3 if W>500 else 3, 6)
                    pg.wait_for_timeout(400);s2=pg.evaluate(ST)
                    if s2 and not s2['h']: bad.append('not closed via '+['2nd click','Esc','outside'][mode])
                    if bad: fails.append((W,f,i,bad))
            if errs: fails.append((W,f,'JS',errs[:2]))
            pg.close()
        ctx.close()
    b.close()
print('popover clicks',tot,'fails',len(fails));[print(x) for x in fails[:30]]
