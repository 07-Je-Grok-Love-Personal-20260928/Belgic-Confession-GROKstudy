/* v8 经文弹窗：支持 6 圣经来源切换（默认本地离线和合本修订版 2010 RCUV）+ 在线源失败自动瞬时回退本地 RCUV + 整章/多章完整弹出 */
(()=>{
const D=document,W=window;let data=null,loading=null,pop=null,cur=null;
const TR={"创":"創","书":"書","诗":"詩","传":"傳","赛":"賽","结":"結","弥":"彌","鸿":"鴻","该":"該","亚":"亞","玛":"瑪","约":"約","罗":"羅","林后":"林後","帖后":"帖後","提后":"提後","门":"門","来":"來","彼后":"彼後","约壹":"約一","约贰":"約二","约叁":"約三","犹":"猶","启":"啟"};
const FHL={"约壹":"约一","约贰":"约二","约叁":"约三"};
const BNUM={"创":1,"出":2,"利":3,"民":4,"申":5,"书":6,"士":7,"得":8,"撒上":9,"撒下":10,"王上":11,"王下":12,"代上":13,"代下":14,"拉":15,"尼":16,"斯":17,"伯":18,"诗":19,"箴":20,"传":21,"歌":22,"赛":23,"耶":24,"哀":25,"结":26,"但":27,"何":28,"珥":29,"摩":30,"俄":31,"拿":32,"弥":33,"鸿":34,"哈":35,"番":36,"该":37,"亚":38,"玛":39,"太":40,"可":41,"路":42,"约":43,"徒":44,"罗":45,"林前":46,"林后":47,"加":48,"弗":49,"腓":50,"西":51,"帖前":52,"帖后":53,"提前":54,"提后":55,"多":56,"门":57,"来":58,"雅":59,"彼前":60,"彼后":61,"约壹":62,"约贰":63,"约叁":64,"犹":65,"启":66};
const SRC_LBL={"local-rcuv":"📖 本地离线 · 和合本修订版 2010","fhl-rcuv":"🌐 信望爱 · 和合本修订版 2010","fhl-unv":"🌐 信望爱 · 和合本 (CUV)","bolls-cuvs":"🌐 Bolls · 和合本神版 (CUVS)","bolls-cnvs":"🌐 Bolls · 中文新译本 (CNVS)","bolls-esv":"🌐 Bolls · ESV 英文"};
const memCache={};
const load=()=>data?Promise.resolve(data):(loading||(loading=new Promise((ok,no)=>{if(W.RCUV){data=W.RCUV;return ok(data)}const s=D.createElement("script");s.src=(D.querySelector('script[src*="site.js"]')||{src:"assets/x"}).src.replace(/site\.js.*$/,"rcuv.js?v="+(W.TEC&&TEC.v||""));s.onload=()=>{data=W.RCUV;data?ok(data):no()};s.onerror=()=>{loading=null;no()};D.head.appendChild(s)})));
const parse=k=>{const m=k.match(/^(\D+)(\d+)(?::(\d+))?(?:-(\d+)(?::(\d+))?)?$/);if(!m)return null;const b=m[1],c1=+m[2];let v1=m[3]?+m[3]:null,c2=c1,v2=null;if(v1==null){c2=m[4]?+m[4]:c1}else if(m[5]){c2=+m[4];v2=+m[5]}else v2=m[4]?+m[4]:v1;return{b,c1,v1,c2,v2}};
const esc=s=>s.replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const label=r=>{const f=data.b[r.b]||r.b;if(r.v1==null)return f+" "+r.c1+(r.c2!==r.c1?"–"+r.c2:"")+(r.b==="诗"?" 篇":" 章");return f+" "+r.c1+":"+r.v1+(r.c2!==r.c1?"–"+r.c2+":"+r.v2:(r.v2!==r.v1?"–"+r.v2:""))};
const url=(b,c)=>"https://bible.fhl.net/new/read.php?VERSION1=rcuv&strongflag=0&TABFLAG=1&gb=1&chineses="+encodeURIComponent(TR[b]||b)+"&chap="+c;

async function fetchOnlineChap(src,b,c){
  const ck=src+":"+b+c;
  if(memCache[ck])return memCache[ck];
  try{const ss=sessionStorage.getItem("bc8_"+ck);if(ss){const o=JSON.parse(ss);memCache[ck]=o;return o}}catch(e){}
  const ac=typeof AbortController!=="undefined"?new AbortController():null;
  const tm=ac?setTimeout(()=>ac.abort(),4500):0;
  try{
    let out=null;
    if(src==="fhl-rcuv"||src==="fhl-unv"){
      const ver=src==="fhl-rcuv"?"rcuv":"unv";
      const q="https://bible.fhl.net/json/qb.php?chineses="+encodeURIComponent(FHL[b]||b)+"&chap="+c+"&version="+ver+"&gb=1";
      const r=await fetch(q,ac?{signal:ac.signal}:undefined);if(!r.ok)throw 0;
      const j=await r.json();if(!j||!j.record||!j.record.length)throw 0;
      out={};for(const x of j.record){out[String(x.sec)]=String(x.bible_text||"").replace(/<h\d>.*?<\/h\d>/gs,"").replace(/<[^>]+>/g,"").trim()}
    }else if(src.startsWith("bolls-")){
      const trans=src.slice(6).toUpperCase(),bn=BNUM[b];if(!bn)throw 0;
      const r=await fetch("https://bolls.life/get-text/"+trans+"/"+bn+"/"+c+"/",ac?{signal:ac.signal}:undefined);if(!r.ok)throw 0;
      const j=await r.json();if(!Array.isArray(j)||!j.length)throw 0;
      out={};for(const x of j){out[String(x.verse)]=String(x.text||"").replace(/<[^>]+>/g,"").trim()}
    }
    if(out&&Object.keys(out).length){memCache[ck]=out;try{sessionStorage.setItem("bc8_"+ck,JSON.stringify(out))}catch(e){}return out}
  }catch(e){}finally{if(tm)clearTimeout(tm)}
  return null;
}

async function bodyAsync(keys,src){
  let h="",miss=0,fellBack=false;
  for(const k of keys){
    const r=parse(k);if(!r)continue;
    h+='<section class="svs"><h4><span>'+esc(label(r))+'</span><a href="'+url(r.b,r.c1)+'" target="_blank" rel="noopener" title="在信望爱站打开整章">整章 ↗</a></h4><div class="svt">';
    for(let c=r.c1;c<=r.c2;c++){
      let ch=null,n=0;
      if(src&&src!=="local-rcuv"){
        ch=await fetchOnlineChap(src,r.b,c);
        if(ch){n=Math.max(...Object.keys(ch).map(Number))}
        else{fellBack=true}
      }
      if(!ch){ch=data.c[r.b+c]||{};n=data.n[r.b+c]||0}
      const a=(c===r.c1&&r.v1!=null)?r.v1:1,z=(c===r.c2&&r.v2!=null)?r.v2:n;
      if(r.c2!==r.c1||r.v1==null)h+='<b class="svc">'+c+(r.b==="诗"?" 篇":" 章")+'</b>';
      for(let v=a;v<=z;v++){const t=ch[v];if(t==null){miss++;continue}h+='<p><sup>'+v+'</sup>'+esc(t).replace(/\n/g,"<br>")+'</p>'}
    }
    h+='</div></section>';
  }
  if(!h||miss)h+='<p class="svmiss">'+(h?"部分经文":"这段经文")+'未收入离线经文库，请点“整章 ↗”在线阅读。</p>';
  return {html:h,fellBack};
}

function close(back){if(!pop||!cur)return;pop.classList.remove("on");cur.classList.remove("svon");cur.setAttribute("aria-expanded","false");const c=cur;cur=null;if(back)c.focus({preventScroll:true});setTimeout(()=>{if(!cur&&pop)pop.hidden=true},220)}
function place(el){const sheet=innerWidth<640;pop.classList.toggle("sheet",sheet);if(sheet){pop.style.left=pop.style.top="";return}
 const r=el.getBoundingClientRect(),w=Math.min(460,innerWidth-24);pop.style.width=w+"px";let x=Math.max(12,Math.min(r.left+r.width/2-w/2,innerWidth-w-12));pop.style.left=x+"px";
 const ph=pop.offsetHeight,below=innerHeight-r.bottom,y=(below>=ph+14||below>r.top)?r.bottom+10:r.top-ph-10;pop.style.top=Math.max(10,Math.min(y,innerHeight-ph-10))+"px";pop.style.setProperty("--ax",Math.max(18,Math.min(r.left+r.width/2-x,w-18))+"px");pop.classList.toggle("up",y<r.top)}
function make(){pop=D.createElement("div");pop.id="svpop";pop.setAttribute("role","dialog");pop.setAttribute("aria-modal","false");pop.hidden=true;pop.innerHTML='<div class="svh"><i class="svgrab" aria-hidden="true"></i><span class="svv">📖 本地离线 · 和合本修订版 2010</span><button type="button" class="svcopy" title="复制经文">复制</button><button type="button" class="svx" aria-label="关闭经文">✕</button></div><div class="svb" tabindex="-1"></div>';D.body.appendChild(pop);
 pop.querySelector(".svx").onclick=()=>close(true);
 pop.querySelector(".svcopy").onclick=e=>{const t=[...pop.querySelectorAll(".svs")].map(s=>s.querySelector("h4 span").textContent+"\n"+[...s.querySelectorAll("p")].map(p=>p.textContent).join(""));navigator.clipboard&&navigator.clipboard.writeText(t.join("\n\n")+"\n（"+pop.querySelector(".svv").textContent+"）").then(()=>{e.target.textContent="已复制";setTimeout(()=>e.target.textContent="复制",1400)})};
 let y0=null;pop.addEventListener("touchstart",e=>{if(pop.classList.contains("sheet")&&e.target.closest(".svh"))y0=e.touches[0].clientY},{passive:true});pop.addEventListener("touchend",e=>{if(y0!=null&&e.changedTouches[0].clientY-y0>60)close();y0=null},{passive:true})}

async function open(el){if(cur===el){close();return}if(cur)close();if(!pop)make();cur=el;el.classList.add("svon");el.setAttribute("aria-expanded","true");
 const src=W.__BC_BSRC||(localStorage.getItem("ui.bsrc"))||"local-rcuv";
 const badge=pop.querySelector(".svv");badge.textContent=SRC_LBL[src]||SRC_LBL["local-rcuv"];
 const b=pop.querySelector(".svb");b.innerHTML='<p class="svload">正在载入经文…</p>';pop.hidden=false;place(el);requestAnimationFrame(()=>pop.classList.add("on"));
 try{await load()}catch(e){b.innerHTML='<p class="svmiss">经文库载入失败，请检查网络后重试。</p>';return}
 if(cur!==el)return;const ks=el.dataset.r.split("|").filter(Boolean);
 const res=await bodyAsync(ks,src);
 if(cur!==el)return;
 if(res.fellBack)badge.textContent="📖 本地离线 RCUV（在线源已自动回退）";
 b.innerHTML=res.html;
 (()=>{const secs=[...b.querySelectorAll(".svs")];const old=pop.querySelector(".svtabs");if(old)old.remove();if(secs.length<2)return;
  const tb=D.createElement("div");tb.className="svtabs";tb.setAttribute("role","tablist");tb.setAttribute("aria-label","出处");
  const mk=(t,i)=>{const x=D.createElement("button");x.type="button";x.className="svtab";x.setAttribute("role","tab");x.textContent=t;x.dataset.i=i;return x};
  tb.appendChild(mk("全部",-1));secs.forEach((s,i)=>tb.appendChild(mk(s.querySelector("h4 span").textContent,i)));
  const sel=i=>{secs.forEach((s,j)=>s.hidden=!(i<0||j===i));[...tb.children].forEach(x=>x.setAttribute("aria-selected",String(+x.dataset.i===i)));b.scrollTop=0;place(el)};
  tb.addEventListener("click",e=>{const x=e.target.closest(".svtab");if(x)sel(+x.dataset.i)});
  tb.addEventListener("keydown",e=>{if(e.key!=="ArrowRight"&&e.key!=="ArrowLeft")return;const xs=[...tb.children],k=xs.indexOf(D.activeElement);if(k<0)return;e.preventDefault();const y=xs[(k+(e.key==="ArrowRight"?1:xs.length-1))%xs.length];y.focus();y.click()});
  b.parentElement.insertBefore(tb,b);sel(0)})();pop.setAttribute("aria-label","经文 "+el.textContent);b.scrollTop=0;place(el);if(pop.classList.contains("sheet"))requestAnimationFrame(()=>{const r=el.getBoundingClientRect(),top=innerHeight-pop.offsetHeight;if(r.bottom>top-12){const dy=Math.min(r.bottom-top+48,r.top-72);if(dy>0)scrollBy({top:dy,behavior:"smooth"})}})}
D.addEventListener("click",e=>{const el=e.target.closest(".sv");if(el){e.preventDefault();open(el);return}if(pop&&cur&&!pop.contains(e.target))close()});
D.addEventListener("keydown",e=>{if(e.key==="Escape"&&cur){close(true);return}const el=e.target.closest&&e.target.closest(".sv");if(el&&(e.key==="Enter"||e.key===" ")){e.preventDefault();open(el)}});
let rt=0;let uiAt=0,uiY=0;["wheel","touchmove","keydown"].forEach(t=>W.addEventListener(t,()=>{uiAt=performance.now()},{passive:true,capture:true}));
const re=()=>{if(cur&&!rt){rt=requestAnimationFrame(()=>{rt=0;if(!cur)return;const r=cur.getBoundingClientRect();if(!pop.classList.contains("sheet")&&(r.bottom<0||r.top>innerHeight)){if(performance.now()-uiAt>1200){const y=Math.min(Math.max(0,uiY||innerHeight*0.45),innerHeight*0.6);W.scrollBy({top:r.top-y,behavior:"instant"});const r2=cur.getBoundingClientRect();if(r2.bottom>=0&&r2.top<=innerHeight){place(cur);return}}close()}else{uiY=r.top;place(cur)}})}};
W.addEventListener("scroll",re,{passive:true});W.addEventListener("resize",re,{passive:true});
D.addEventListener("pointerover",e=>{if(!data&&e.target.closest&&e.target.closest(".sv"))load().catch(()=>{})},{passive:true});
W.SV={open,close,load};
})();
/* v5.3 L1 动画短片：进入视野才播放；年代进度条 + 字幕逐句淡入；可手动切镜 */
(()=>{const D=document;const RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
D.querySelectorAll("[data-film]").forEach(f=>{const S=[...f.querySelectorAll(".f5s")],C=[...f.querySelectorAll(".f5c")],B=[...f.querySelectorAll(".f5d")],Y=[...f.querySelectorAll(".f5yr")],pb=f.querySelector(".f5play"),pi=f.querySelector(".f5prog i"),fl=f.querySelector(".f5fill");let i=0,t=0,on=false,vis=false,user=false;const dur=6500;f.style.setProperty("--dur",dur+"ms");
const go=n=>{i=(n+S.length)%S.length;[S,C,B,Y].forEach(a=>a.forEach((e,k)=>e.classList.toggle("on",k===i)));Y.forEach((e,k)=>e.classList.toggle("done",k<i));if(fl)fl.style.width=(S.length>1?(i/(S.length-1))*100:100)+"%";if(pi){pi.style.animation="none";void pi.offsetWidth;pi.style.animation=""}const ci=C[i];if(ci&&!RM){const ls=ci.querySelectorAll(".f5line");ls.forEach(el=>el.style.animation="none");void ci.offsetWidth;ls.forEach(el=>el.style.animation="")}};
const tick=()=>{clearTimeout(t);if(on&&vis)t=setTimeout(()=>{go(i+1);tick()},dur)};
const play=p=>{on=p;f.classList.toggle("play",p&&vis);pb.textContent=p?"⏸":"▶";tick()};
f.addEventListener("click",e=>{const d=e.target.closest(".f5d,.f5yr");if(d){user=true;go(+d.dataset.i);tick();return}const b=e.target.closest("[data-f]");if(!b)return;user=true;const a=b.dataset.f;if(a==="play")play(!on);else{go(i+(a==="next"?1:-1));tick()}});
new IntersectionObserver(es=>es.forEach(e=>{vis=e.isIntersecting;f.classList.toggle("off",!vis);if(vis&&!on&&!user&&!RM)play(true);else{f.classList.toggle("play",on&&vis);tick()}}),{threshold:.35}).observe(f)})})();
/* v5 图标坞导航 */
document.addEventListener("click",e=>{const b=e.target.closest&&e.target.closest("[data-nav]");if(!b)return;const k=b.dataset.nav,de=document.documentElement;
 if(k==="back")history.back();else if(k==="fwd")history.forward();else if(k==="top")scrollTo({top:0,behavior:"smooth"});else if(k==="bot")scrollTo({top:de.scrollHeight,behavior:"smooth"});else if(k==="home")location.href="index.html";
 const m=document.getElementById("thm");if(m){m.classList.remove("open");document.getElementById("thmb").setAttribute("aria-expanded","false")}});
/* v5 性能：①屏幕外的无限循环动画暂停（Web Animations API，不触发样式重算）；②空闲时预渲染 content-visibility 区块一次，记住真实高度，消除滚动条跳动与锚点偏移 */
(()=>{const W=window,D=document;const idle=W.requestIdleCallback||(f=>setTimeout(()=>f({timeRemaining:()=>8}),60));
let io=null;const box=new Map();
function scan(){if(!D.getAnimations)return;const seen=new Set();
 for(const a of D.getAnimations()){const t=a.effect&&a.effect.target;if(!t||!a.effect.getTiming||a.effect.getTiming().iterations!==Infinity)continue;
  const c=(t.closest&&t.closest("figure,svg,.wall,.metro,section.l3,section.l2"))||t;if(c===D.body||c===D.documentElement)continue;
  if(!box.has(c))box.set(c,new Set());box.get(c).add(a);seen.add(c)}
 if(!io)io=new IntersectionObserver(es=>es.forEach(e=>{const s=box.get(e.target);if(!s)return;s.forEach(a=>{try{e.isIntersecting?a.play():a.pause()}catch(x){}})}),{rootMargin:"200px"});
 seen.forEach(c=>{io.unobserve(c);io.observe(c)})}
/* v5.1：动画（尤其 SVG 示意图里的）往往在 load 之后才建立，单次扫描会漏掉；改为多次补扫 + 动画开始事件触发的合并扫描 */
if(!W.__nopause){const rs=()=>idle(scan);W.addEventListener("load",()=>{setTimeout(rs,1500);[3500,6500,10000].forEach(t=>setTimeout(rs,t))});
 let at=0;D.addEventListener("animationstart",()=>{if(at)return;at=setTimeout(()=>{at=0;rs()},400)},{passive:true});
 let st=0;W.addEventListener("scroll",()=>{clearTimeout(st);st=setTimeout(rs,900)},{passive:true});}
D.addEventListener("themechange",()=>setTimeout(scan,300));
new MutationObserver(()=>{clearTimeout(scan.t);scan.t=setTimeout(scan,500)}).observe(D.documentElement,{attributes:true,attributeFilter:["data-theme"]});
/* ② 预渲染：每个空闲片渲染一个区块并读一次高度；随后撤回，浏览器记住 auto 尺寸 */
let lastS=0;W.addEventListener("scroll",()=>{lastS=performance.now()},{passive:true});
const q=[];function pre(dl){if(performance.now()-lastS<1500){setTimeout(()=>idle(pre),1600);return}
 while(q.length&&dl.timeRemaining()>8){const e=q.shift();if(!e.isConnected||e.dataset.cvm)continue;e.dataset.cvm=1;const P=e.parentElement&&e.parentElement.closest("section.l2");const all=[e,...e.querySelectorAll(".secd,.icm,.tw,figure,img,.ldc")];if(P&&P!==e)all.push(P);all.forEach(x=>x.classList.add("cv-on"));void e.offsetHeight;requestAnimationFrame(()=>requestAnimationFrame(()=>all.forEach(x=>x.classList.remove("cv-on"))));break}
 if(q.length)idle(pre)}
if(!W.__nopre)W.addEventListener("load",()=>setTimeout(()=>{D.querySelectorAll("main section.l2").forEach(e=>{const l3=e.querySelectorAll(":scope section.l3");if(l3.length)l3.forEach(x=>q.push(x));else q.push(e)});idle(pre)},2500));
})();
/* v5.1：向下滚动时把右下角浮动按钮（两点启动器、目录按钮）滑出屏幕；停止滚动或向上滚动时恢复 */
(()=>{const H=document.documentElement;let last=scrollY,idle=0,raf=0;
const show=()=>{clearTimeout(idle);H.classList.remove("fk-hide")};
const wake=()=>{show();H.classList.remove("fk-idle")};
addEventListener("scroll",()=>{if(raf)return;raf=requestAnimationFrame(()=>{raf=0;const y=scrollY,dy=y-last;last=y;
 if(dy>6&&y>240){const t=document.getElementById("thm");if(!(t&&t.classList.contains("open")))H.classList.add("fk-hide")}
 else if(dy<-4)wake();
 clearTimeout(idle);idle=setTimeout(()=>{show();if(scrollY>240)H.classList.add("fk-idle")},900)})},{passive:true});
setTimeout(()=>{if(scrollY>240)H.classList.add("fk-idle")},2500);
addEventListener("pointermove",e=>{if(e.pointerType==="mouse")H.classList.toggle("fk-peek",innerWidth-e.clientX<90)},{passive:true});
document.addEventListener("pointerdown",e=>{if(H.classList.contains("fk-idle")&&innerWidth-e.clientX<40){H.classList.add("fk-peek");setTimeout(()=>H.classList.remove("fk-peek"),3000)}},{passive:true});
document.addEventListener("focusin",e=>{if(e.target.closest&&e.target.closest("#thm,#tocbtn,.fab"))wake()});
})();
/* v5.2 H2：默认收起的折叠块（details 未展开）内容先放进 <template>，展开时才插入 DOM；打印、页内查找、锚点跳转前全部放回 */
(()=>{const D=document;let lazy=[];
const fill=d=>{const t=d.__lz;if(!t)return;d.__lz=null;d.appendChild(t.content);t.remove();lazy=lazy.filter(x=>x!==d);d.querySelectorAll("details:not([open])").forEach(x=>{if(allOpen)x.open=true;else stash(x)})};
const fillAll=()=>{lazy.slice().forEach(fill)};
const stash=d=>{if(d.open||d.__lz||d.hasAttribute("open"))return;const ks=[...d.children].filter(c=>c.tagName!=="SUMMARY");if(!ks.length)return;
 const t=D.createElement("template");t.className="lz";ks.forEach(k=>t.content.appendChild(k));d.appendChild(t);d.__lz=t;lazy.push(d)};
const init=()=>{D.querySelectorAll("main details:not([open])").forEach(stash)};
if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",init);else init();
D.addEventListener("toggle",e=>{const d=e.target;if(d&&d.tagName==="DETAILS"&&d.open){let p=d;while(p){if(p.__lz)fill(p);p=p.parentElement&&p.parentElement.closest("details")}}},true);
D.addEventListener("click",e=>{const s=e.target.closest&&e.target.closest("summary");if(s&&s.parentElement.__lz)fill(s.parentElement);
 const b=e.target.closest&&e.target.closest("[data-speak],button,[data-all],[data-open]");if(b&&lazy.length)fillAll()},true);
D.addEventListener("keydown",e=>{if((e.ctrlKey||e.metaKey)&&e.key==="f")fillAll()},true);
let allOpen=false,tn=0,tt=0;
D.addEventListener("toggle",e=>{if(e.target&&e.target.tagName==="DETAILS"&&e.target.open){tn++;clearTimeout(tt);tt=setTimeout(()=>{if(tn>=8){allOpen=true;lazy.slice().forEach(d=>{fill(d);d.open=true})}tn=0},0)}},true);
const hash=()=>{const id=decodeURIComponent(location.hash.slice(1));if(!id||!lazy.length)return;for(const d of lazy.slice()){if([...d.__lz.content.querySelectorAll("[id]")].some(x=>x.id===id)||d.__lz.content.getElementById&&d.__lz.content.getElementById(id)){fill(d);const el=D.getElementById(id);if(el){const p=el.closest("details");if(p)p.open=true;el.scrollIntoView()}}}};
addEventListener("hashchange",hash);addEventListener("load",()=>setTimeout(hash,50));
addEventListener("beforeprint",()=>{fillAll();D.querySelectorAll("main details:not([open])").forEach(d=>{d.dataset.printOpened="1";d.open=true})});addEventListener("afterprint",()=>{D.querySelectorAll("main details[data-print-opened]").forEach(d=>{d.open=false;delete d.dataset.printOpened})});addEventListener("beforematch",fillAll,true);
const mo=new MutationObserver(ms=>{for(const m of ms){const d=m.target;if(d.tagName==="DETAILS"&&d.open&&d.__lz)fill(d)}});
D.addEventListener("DOMContentLoaded",()=>mo.observe(D.body,{attributes:true,attributeFilter:["open"],subtree:true}));
window.__lzFill=fillAll;
})();
/* v8: 辅助区展开/折叠已统一整合至右上角设置面板 */
/* v5.2 M8：间隔复习队列（37 条钩子）＋ 进度导出 / 导入。进度只存在本机。 */
(()=>{if(document.body.dataset.page!=="memory")return;const D=document;
const K="bc52.sr",IV=[0,1,3,7,14,30,60],DAY=864e5;
const ld=()=>{try{return JSON.parse(localStorage.getItem(K))||{}}catch(e){return {}}};
const sv=m=>{try{localStorage.setItem(K,JSON.stringify(m))}catch(e){}};
const today=()=>{const d=new Date();return new Date(d.getFullYear(),d.getMonth(),d.getDate()).getTime()};
const go=()=>{const sec=D.getElementById("mem-hooks");if(!sec)return;const items=[...sec.querySelectorAll(".mi[data-k]")];if(!items.length)return;
 const info=items.map(e=>({k:e.dataset.k,t:(e.querySelector("b")||{}).textContent||"",n:(e.querySelector("a")||e).childNodes[1]?((e.querySelector("a")||e).childNodes[1].textContent||"").trim():"",h:(e.querySelector("small")||{}).textContent||"",href:(e.querySelector("a")||{getAttribute:()=>"#"}).getAttribute("href")}));
 const box=D.createElement("section");box.className="srs";box.id="mem-srs";
 box.innerHTML='<h3 class="srs-h">🔁 间隔复习 <small>答错的条目第二天再出现；答对的间隔逐步拉长（1→3→7→14→30→60 天）</small></h3><div class="srs-stat" aria-live="polite"></div><div class="srs-card" hidden></div><div class="srs-ctl"><button type="button" class="btn" data-srs="start">开始复习</button><button type="button" class="btn ghost" data-srs="all">复习全部 37 条</button><button type="button" class="btn ghost" data-srs="exp">导出进度</button><label class="btn ghost srs-imp">导入进度<input type="file" accept="application/json,.json" hidden></label><span class="srs-msg" aria-live="polite"></span></div><details class="srs-list"><summary>各条复习状态</summary><div class="srs-grid"></div></details>';
 const h2=sec.querySelector("h2");h2.insertAdjacentElement("afterend",box);
 const stat=box.querySelector(".srs-stat"),card=box.querySelector(".srs-card"),grid=box.querySelector(".srs-grid"),msg=box.querySelector(".srs-msg");
 let queue=[],mode="due";
 const dueList=m=>info.filter(x=>{const s=m[x.k];return !s||s.due<=today()});
 function paint(){const m=ld(),due=dueList(m),learned=info.filter(x=>m[x.k]).length;
  stat.textContent=`今天待复习 ${due.length} 条 · 已进入复习 ${learned} / ${info.length} 条`;
  grid.innerHTML=info.map(x=>{const s=m[x.k];let st="未复习";if(s){const d=Math.round((s.due-today())/DAY);st=d<=0?"今天复习":d+" 天后"}return `<span class="srs-i${s&&s.due<=today()?" due":""}" title="${x.n}">${x.t}<small>${st}</small></span>`}).join("")}
 function show(){if(!queue.length){card.hidden=false;card.innerHTML='<p class="srs-done">✅ 本轮复习完成。</p>';paint();return}
  const x=queue[0];card.hidden=false;card.innerHTML=`<div class="srs-q"><b>${x.t}</b> ${x.n}<small>剩 ${queue.length} 条</small></div><button type="button" class="btn ghost" data-srs="reveal">显示记忆钩</button><p class="srs-a" hidden>${x.h} <a href="${x.href}">去看本条 ↗</a></p><div class="srs-ans" hidden><button type="button" class="btn" data-srs="ok">记得 ✓</button><button type="button" class="btn ghost" data-srs="no">忘了 ✗（明天再来）</button></div>`}
 function grade(ok){const x=queue.shift(),m=ld(),s=m[x.k]||{b:0,due:0};
  if(ok){s.b=Math.min((s.b||0)+1,IV.length-1);s.due=today()+IV[s.b]*DAY}else{s.b=0;s.due=today()+DAY;queue.push(x)}
  s.n=(s.n||0)+1;m[x.k]=s;sv(m);show();paint()}
 box.addEventListener("click",e=>{const b=e.target.closest("[data-srs]");if(!b)return;const a=b.dataset.srs,m=ld();
  if(a==="start"){queue=dueList(m).slice();show()}
  else if(a==="all"){queue=info.slice();show()}
  else if(a==="reveal"){card.querySelector(".srs-a").hidden=false;card.querySelector(".srs-ans").hidden=false;b.hidden=true}
  else if(a==="ok")grade(true);else if(a==="no")grade(false);
  else if(a==="exp"){const o={app:"belgic-confession-grokstudy",v:1,at:new Date().toISOString(),data:{}};for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);o.data[k]=localStorage.getItem(k)}
   const u=URL.createObjectURL(new Blob([JSON.stringify(o,null,1)],{type:"application/json"}));const l=D.createElement("a");l.href=u;l.download="belgic-progress-"+new Date().toISOString().slice(0,10)+".json";D.body.appendChild(l);l.click();l.remove();setTimeout(()=>URL.revokeObjectURL(u),2000);msg.textContent="已导出本机进度。"}});
 box.querySelector(".srs-imp input").addEventListener("change",e=>{const f=e.target.files[0];if(!f)return;const r=new FileReader();r.onload=()=>{try{const o=JSON.parse(r.result);const dd=o&&o.data;if(!dd||typeof dd!=="object")throw 0;let n=0;Object.keys(dd).forEach(k=>{if(typeof dd[k]==="string"){localStorage.setItem(k,dd[k]);n++}});msg.textContent=`已导入 ${n} 项进度，正在刷新…`;setTimeout(()=>location.reload(),700)}catch(x){msg.textContent="导入失败：文件格式不对。"}e.target.value=""};r.readAsText(f)});
 paint()};
if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",go);else go();
})();

/* v5.3 L2：经文版图点击书卷展开 BC 条文列表 */
(()=>{const D=document;const dataEl=D.getElementById("v5bk-data"),panel=D.getElementById("v5bk-panel");
if(!dataEl||!panel)return;let db={};try{db=JSON.parse(dataEl.textContent||"{}")}catch(e){return}
const bars=[...D.querySelectorAll(".v5bar .b5[data-bk]")];let active=null;
const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
function close(){active=null;bars.forEach(g=>{g.classList.remove("on");g.setAttribute("aria-expanded","false")});panel.hidden=true;panel.innerHTML=""}
function open(bk){const info=db[bk];if(!info)return;if(active===bk){close();return}
 active=bk;bars.forEach(g=>{const on=g.dataset.bk===bk;g.classList.toggle("on",on);g.setAttribute("aria-expanded",String(on))});
 const cards=info.arts.map(a=>{const refs=a.r.join("、")+(a.m>0?" 等"+(a.r.length+a.m)+"处":"");
  return '<div class="v5bk-card"><a class="v5bk-a" href="bc_study.html#bx-'+a.n+'"><b>第 '+a.n+' 条</b><span>'+esc(a.t)+'</span><small>×'+a.c+'</small></a><div class="v5bk-refs">'+esc(refs)+'</div></div>'}).join("");
 panel.innerHTML='<div class="v5bk-hd"><div><b>'+esc(info.name)+'</b><small>共 '+info.total+' 处引用 · 涉及 '+info.arts.length+' 条《比利时信条》</small></div><button type="button" class="v5bk-close" aria-label="收起条文列表">收起 ✕</button></div><div class="v5bk-grid">'+cards+'</div>';
 panel.hidden=false;panel.querySelector(".v5bk-close").onclick=close}
bars.forEach(g=>{g.addEventListener("click",()=>open(g.dataset.bk));g.addEventListener("keydown",e=>{if(e.key==="Enter"||e.key===" "){e.preventDefault();open(g.dataset.bk)}})})})();

/* v5.3 L3：记录上次阅读页面与小节，并在首页显示「继续上次阅读」 */
(()=>{const D=document,PG=D.body.dataset.page,K="bc.last";
const pages=(window.TEC&&window.TEC.pages)||[];
const pmap=Object.fromEntries(pages.map(p=>[p.k,p]));
if(PG&&PG!=="index"&&pmap[PG]){
 const save=(secId,secTitle)=>{try{localStorage.setItem(K,JSON.stringify({pg:PG,f:pmap[PG].f,t:pmap[PG].t,h:secId||"",s:secTitle||"",at:Date.now()}))}catch(e){}};
 const curSec=()=>{const id=decodeURIComponent(location.hash.slice(1));if(id){const el=D.getElementById(id);if(el){const hd=el.querySelector("h2,h3,h4");return [id,hd?hd.textContent.trim().slice(0,40):""]}}return ["",""]};
 const init=curSec();save(init[0],init[1]);
 addEventListener("hashchange",()=>{const s=curSec();save(s[0],s[1])});
 let st=0;addEventListener("scroll",()=>{if(st)return;st=setTimeout(()=>{st=0;const secs=[...D.querySelectorAll("main section.l2[id],main section.l3[id]")];let hit=null;for(const x of secs){const r=x.getBoundingClientRect();if(r.top<=160&&r.bottom>40)hit=x}if(hit){const hd=hit.querySelector("h3,h4");save(hit.id,hd?hd.textContent.trim().slice(0,40):"")}},600)},{passive:true});
}else if(PG==="index"){
 const box=D.getElementById("resume-box");if(!box)return;
 let rec=null;try{rec=JSON.parse(localStorage.getItem(K)||"null")}catch(e){}
 if(!rec||!rec.f||rec.pg==="index")return;
 const url=rec.f+(rec.h?"#"+encodeURIComponent(rec.h):"");
 const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
 box.innerHTML='<div class="resume-meta"><small>上次阅读</small><b>'+esc(rec.t)+(rec.s?' · '+esc(rec.s):'')+'</b></div><div class="resume-act"><a class="btn resume-go" href="'+url+'">继续上次阅读 →</a></div>';
 box.hidden=false;
}})();

/* v5.3 L5：全站键盘翻页（← / →）与快捷键帮助（?） */
(()=>{const D=document;let modal=null,lastFocus=null;
function buildModal(){if(modal)return modal;modal=D.createElement("div");modal.id="kb-modal";modal.setAttribute("role","dialog");modal.setAttribute("aria-modal","true");modal.setAttribute("aria-labelledby","kb-title");modal.hidden=true;
 modal.innerHTML='<div class="kb-card"><div class="kb-hd"><h3 id="kb-title">⌨ 键盘快捷键</h3><button type="button" class="kb-x" aria-label="关闭快捷键帮助">✕</button></div><ul class="kb-list">'
  +'<li><span>上一页 / 下一页</span><span class="kb-keys"><kbd>←</kbd><kbd>→</kbd></span></li>'
  +'<li><span>打开或关闭本帮助</span><span class="kb-keys"><kbd>?</kbd></span></li>'
  +'<li><span>关闭弹窗、帮助或全屏地图</span><span class="kb-keys"><kbd>Esc</kbd></span></li>'
  +'<li><span>页内查找（自动展开折叠块）</span><span class="kb-keys"><kbd>Ctrl</kbd>+<kbd>F</kbd></span></li>'
  +'<li><span>展开经文弹窗或书卷条文</span><span class="kb-keys"><kbd>Enter</kbd> / <kbd>Space</kbd></span></li>'
  +'</ul></div>';
 D.body.appendChild(modal);
 modal.querySelector(".kb-x").onclick=closeModal;
 modal.addEventListener("click",e=>{if(e.target===modal)closeModal()});
 return modal}
function openModal(){const m=buildModal();lastFocus=D.activeElement;m.hidden=false;m.querySelector(".kb-x").focus()}
function closeModal(){if(!modal||modal.hidden)return;modal.hidden=true;if(lastFocus&&lastFocus.focus)lastFocus.focus({preventScroll:true})}
D.addEventListener("click",e=>{if(e.target.closest&&e.target.closest("[data-kb-open]"))openModal()});
const isEditable=el=>{if(!el)return false;const tag=el.tagName;return tag==="INPUT"||tag==="TEXTAREA"||tag==="SELECT"||el.isContentEditable||!!(el.closest&&el.closest("[contenteditable]"))};
D.addEventListener("keydown",e=>{
 if(e.key==="Escape"&&modal&&!modal.hidden){e.preventDefault();closeModal();return}
 if(isEditable(e.target))return;
 if(e.key==="?"&&!e.ctrlKey&&!e.metaKey&&!e.altKey){e.preventDefault();if(modal&&!modal.hidden)closeModal();else openModal();return}
 if(e.ctrlKey||e.metaKey||e.altKey||e.shiftKey)return;
 if(e.key!=="ArrowLeft"&&e.key!=="ArrowRight")return;
 if(modal&&!modal.hidden)return;
 const sv=D.getElementById("svpop");if(sv&&!sv.hidden)return;
 if(D.querySelector(".lm-full"))return;
 if(e.target&&e.target.closest&&e.target.closest('#tocgrip,[role="tablist"],[role="slider"],.leaflet-container,[data-film],.v5bar'))return;
 const sel=e.key==="ArrowLeft"?".pager a.pg.prev":".pager a.pg.next";
 const link=D.querySelector(sel);
 if(link&&link.href){e.preventDefault();location.href=link.href}
})})();

/* v5.3 L6：atlas 示意图横向滚动渐隐与左右滑动提示 */
(()=>{const D=document;
function sync(fig){const sc=fig.querySelector(".sche-sc");if(!sc)return;
 const can=sc.scrollWidth>sc.clientWidth+4;
 const end=!can||sc.scrollLeft+sc.clientWidth>=sc.scrollWidth-8;
 fig.classList.toggle("can-scroll",can);fig.classList.toggle("at-end",end)}
function init(){const figs=[...D.querySelectorAll("figure.sche")];if(!figs.length)return;
 figs.forEach(fig=>{const sc=fig.querySelector(".sche-sc");if(!sc)return;
  sc.addEventListener("scroll",()=>sync(fig),{passive:true});sync(fig)});
 addEventListener("resize",()=>figs.forEach(sync),{passive:true});
 addEventListener("load",()=>figs.forEach(sync))}
if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",init);else init()})();
