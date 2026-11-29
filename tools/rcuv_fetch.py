# 从信望爱站 FHL 取和合本修订版（version=rcuv, gb=1 简体），按章缓存到 data/rcuv/
import json,os,re,sys,time,urllib.request,urllib.parse
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
API={"约壹":"约一","约贰":"约二","约叁":"约三"}
C="data/rcuv"; os.makedirs(C,exist_ok=True)
def clean(t):
    t=re.sub(r'<h\d>.*?</h\d>','',t,flags=re.S)
    t=re.sub(r'\(\s*\[\s*[0-9.]+\s*\].*?\)(?=[^)]*$|\s|[，。；：、」』！？]|<|[\u4e00-\u9fff])','',t,flags=re.S)
    t=re.sub(r'<br\s*/?>','\n',t); t=re.sub(r'<[^>]+>','',t)
    t=re.sub(r'[ \t\u3000]*\n[ \t\u3000\n]*','\n',t).strip()
    return t
def chapter(ab,ch):
    f=f"{C}/{ab}_{ch}.json"
    if os.path.exists(f): return json.load(open(f,encoding='utf-8'))
    q=urllib.parse.urlencode({"chineses":API.get(ab,ab),"chap":ch,"version":"rcuv","gb":1})
    for i in range(4):
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request("https://bible.fhl.net/json/qb.php?"+q,headers={"User-Agent":"Mozilla/5.0 (study-site verse cache)"}),timeout=30)); break
        except Exception as e: time.sleep(2+i*3); d=None
    if not d or not d.get("record"): return None
    if d["record"][0]["chineses"]!=API.get(ab,ab) or d.get("version")!="rcuv": print("MISMATCH",ab,ch,d["record"][0]["chineses"]); return None
    out={"v":d.get("v_name"),"raw":{str(r["sec"]):r["bible_text"] for r in d["record"]}}
    json.dump(out,open(f,"w",encoding="utf-8"),ensure_ascii=False); time.sleep(0.25)
    return out
if __name__=="__main__":
    need=json.load(open(sys.argv[1],encoding='utf-8'))
    for i,(ab,ch) in enumerate(need):
        r=chapter(ab,ch)
        if r is None: print("FAIL",ab,ch)
        if i%50==0: print(i,len(need),flush=True)
