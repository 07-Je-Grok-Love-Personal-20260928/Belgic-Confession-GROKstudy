"""v5 性能：加载期长任务(TBT) + 整页长距离滚动帧率/卡顿 + 滚动期布局偏移 + DOM 节点数。
用法: W=390 CPU=4 OUT=x.json python3 tools/perf5.py DIR [pages]"""
import sys,os,json
from playwright.sync_api import sync_playwright
target=sys.argv[1]; pages=sys.argv[2:] or ['index.html','bible.html','hist.html','atlas.html','bc.html','topics.html','hct.html','bct.html','memory.html']
base='file://'+os.path.abspath(target).rstrip('/')+'/'
W=int(os.environ.get('W','390')); CPU=float(os.environ.get('CPU','4'))
INIT="""window.__lt=[];window.__cls=0;try{new PerformanceObserver(l=>l.getEntries().forEach(e=>__lt.push(e.duration))).observe({type:'longtask',buffered:true});new PerformanceObserver(l=>l.getEntries().forEach(e=>{if(!e.hadRecentInput)__cls+=e.value})).observe({type:'layout-shift',buffered:true})}catch(e){}"""
START="()=>{window.__fr=[];window.__run=1;window.__cls=0;window.__lt=[];let l=performance.now();function f(t){window.__fr.push(t-l);l=t;if(window.__run)requestAnimationFrame(f)}requestAnimationFrame(f)}"
STOP="()=>{window.__run=0;return {fr:window.__fr.slice(2),cls:window.__cls,lt:window.__lt}}"
def st(d):
    fr=d['fr']
    if len(fr)<5: return {}
    return dict(fps=round(len(fr)/(sum(fr) or 1)*1000,1),jank33=sum(1 for x in fr if x>33),jank50=sum(1 for x in fr if x>50),max=round(max(fr)),cls=round(d['cls'],3),longtasks=len(d['lt']),lt_ms=round(sum(d['lt'])))
out={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for f in pages:
        mob=W<600
        ctx=b.new_context(viewport={'width':W,'height':844 if mob else 900},is_mobile=mob,has_touch=mob)
        ctx.add_init_script(INIT+os.environ.get('EXTRA',''))
        pg=ctx.new_page(); cdp=ctx.new_cdp_session(pg)
        if CPU>1: cdp.send('Emulation.setCPUThrottlingRate',{'rate':CPU})
        pg.goto(base+f,wait_until='load'); pg.wait_for_timeout(2500)
        rec={}
        rec['load']=dict(tbt=round(pg.evaluate("__lt.reduce((a,x)=>a+Math.max(0,x-50),0)")),longtasks=pg.evaluate("__lt.length"),dom=pg.evaluate("document.getElementsByTagName('*').length"),
                         dcl=round(pg.evaluate("performance.getEntriesByType('navigation')[0].domContentLoadedEventEnd")))
        H=pg.evaluate("document.documentElement.scrollHeight")
        cdp.send('Performance.enable')
        def M(): return {m['name']:m['value'] for m in cdp.send('Performance.getMetrics')['metrics']}
        m0=M()
        pg.evaluate(START)
        for i in range(3):
            cdp.send('Input.synthesizeScrollGesture',{'x':W//2,'y':500,'yDistance':-6000,'speed':4000,'gestureSourceType':'mouse','repeatCount':1})
        rec['scroll_down']=st(pg.evaluate(STOP)); m1=M()
        rec['scroll_main_ms']={k:round((m1[k]-m0[k])*1000) for k in ('LayoutDuration','RecalcStyleDuration','ScriptDuration','TaskDuration')}
        rec['scroll_main_ms']['layouts']=int(m1['LayoutCount']-m0['LayoutCount']); rec['scroll_main_ms']['styles']=int(m1['RecalcStyleCount']-m0['RecalcStyleCount'])
        pg.evaluate(START)
        cdp.send('Input.synthesizeScrollGesture',{'x':W//2,'y':300,'yDistance':9000,'speed':5000,'gestureSourceType':'mouse','repeatCount':1})
        rec['scroll_up']=st(pg.evaluate(STOP))
        # 跳到末尾再回顶（锚点跳转）
        pg.evaluate(START); pg.evaluate("window.scrollTo(0,document.documentElement.scrollHeight)"); pg.wait_for_timeout(600); pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(600)
        rec['jump']=st(pg.evaluate(STOP))
        rec['height']=H
        out[f]=rec; print(f,json.dumps(rec),flush=True)
        ctx.close()
    b.close()
json.dump(out,open(os.environ.get('OUT','/tmp/perf5.json'),'w'),indent=1)
