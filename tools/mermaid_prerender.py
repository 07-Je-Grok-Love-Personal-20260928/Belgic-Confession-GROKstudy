"""把页面里的 Mermaid 流程图预先渲染为静态 SVG（data/mermaid/<hash>.svg），构建时内联，运行时不再加载 Mermaid。
用法：python3 tools/mermaid_prerender.py （需先 build 一次产生 pre.mermaid）"""
import re,glob,hashlib,os,json,html
from playwright.sync_api import sync_playwright
os.makedirs('data/mermaid',exist_ok=True)
codes={}
for f in glob.glob('*.html'):
    for m in re.finditer(r'<pre class="mermaid">(.*?)</pre>',open(f,encoding='utf-8').read(),re.S):
        c=html.unescape(m.group(1)); codes[hashlib.sha1(c.encode()).hexdigest()[:12]]=c
print(len(codes),'diagrams')
CFG=dict(startOnLoad=False,securityLevel="strict",theme="base",flowchart=dict(htmlLabels=True,curve="basis",useMaxWidth=True),
 themeVariables=dict(fontFamily="PingFang SC, Noto Sans SC, Microsoft YaHei, sans-serif",fontSize="14px",primaryColor="#24345f",primaryTextColor="#ffffff",primaryBorderColor="#d4af37",lineColor="#d4af37",secondaryColor="#2c2550",tertiaryColor="#16203f",clusterBkg="#16203f",clusterBorder="#5aa9e6",titleColor="#f3d98b",edgeLabelBackground="#0d1838",textColor="#e8ecf6",nodeTextColor="#ffffff"))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(); pg.set_content('<html><body></body></html>')
    pg.add_script_tag(path='assets/mermaid/mermaid.min.js')
    pg.evaluate("c=>mermaid.initialize(c)",CFG)
    for h,c in codes.items():
        svg=pg.evaluate("async([id,c])=>{const r=await mermaid.render(id,c);return r.svg}",["mmd-"+h,c])
        open(f'data/mermaid/{h}.svg','w',encoding='utf-8').write(svg); print(h,len(svg))
    b.close()
