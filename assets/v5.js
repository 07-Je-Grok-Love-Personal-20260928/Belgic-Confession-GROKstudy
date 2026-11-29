/* v5 经文弹窗：点击经文引用 → 和合本修订版（RCUV 2010）经文；再点关闭；Esc / 点外部关闭；手机为底部抽屉。 */
(()=>{
const D=document,W=window;let data=null,loading=null,pop=null,cur=null;
const TR={"创":"創","书":"書","诗":"詩","传":"傳","赛":"賽","结":"結","弥":"彌","鸿":"鴻","该":"該","亚":"亞","玛":"瑪","约":"約","罗":"羅","林后":"林後","帖后":"帖後","提后":"提後","门":"門","来":"來","彼后":"彼後","约壹":"約一","约贰":"約二","约叁":"約三","犹":"猶","启":"啟"};
const load=()=>data?Promise.resolve(data):(loading||(loading=new Promise((ok,no)=>{if(W.RCUV){data=W.RCUV;return ok(data)}const s=D.createElement("script");s.src=(D.querySelector('script[src*="site.js"]')||{src:"assets/x"}).src.replace(/site\.js.*$/,"rcuv.js?v="+(W.TEC&&TEC.v||""));s.onload=()=>{data=W.RCUV;data?ok(data):no()};s.onerror=()=>{loading=null;no()};D.head.appendChild(s)})));
const parse=k=>{const m=k.match(/^(\D+)(\d+)(?::(\d+))?(?:-(\d+)(?::(\d+))?)?$/);if(!m)return null;const b=m[1],c1=+m[2];let v1=m[3]?+m[3]:null,c2=c1,v2=null;if(v1==null){c2=m[4]?+m[4]:c1}else if(m[5]){c2=+m[4];v2=+m[5]}else v2=m[4]?+m[4]:v1;return{b,c1,v1,c2,v2}};
const esc=s=>s.replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const label=r=>{const f=data.b[r.b]||r.b;if(r.v1==null)return f+" "+r.c1+(r.c2!==r.c1?"–"+r.c2:"")+(r.b==="诗"?" 篇":" 章");return f+" "+r.c1+":"+r.v1+(r.c2!==r.c1?"–"+r.c2+":"+r.v2:(r.v2!==r.v1?"–"+r.v2:""))};
const url=(b,c)=>"https://bible.fhl.net/new/read.php?VERSION1=rcuv&strongflag=0&TABFLAG=1&gb=1&chineses="+encodeURIComponent(TR[b]||b)+"&chap="+c;
function body(keys){let h="",miss=0;for(const k of keys){const r=parse(k);if(!r)continue;h+='<section class="svs"><h4><span>'+esc(label(r))+'</span><a href="'+url(r.b,r.c1)+'" target="_blank" rel="noopener" title="在信望爱站打开整章（和合本修订版）">整章 ↗</a></h4><div class="svt">';
 for(let c=r.c1;c<=r.c2;c++){const ch=data.c[r.b+c]||{},n=data.n[r.b+c]||0;const a=(c===r.c1&&r.v1!=null)?r.v1:1,z=(c===r.c2&&r.v2!=null)?r.v2:n;if(r.c2!==r.c1||r.v1==null)h+='<b class="svc">'+c+(r.b==="诗"?" 篇":" 章")+'</b>';
  for(let v=a;v<=z;v++){const t=ch[v];if(t==null){miss++;continue}h+='<p><sup>'+v+'</sup>'+esc(t).replace(/\n/g,"<br>")+'</p>'}}
 h+='</div></section>'}
 if(!h||miss)h+='<p class="svmiss">'+(h?"部分经文":"这段经文")+'未收入离线经文库，请点“整章 ↗”在线阅读。</p>';return h}
function close(back){if(!pop||!cur)return;pop.classList.remove("on");cur.classList.remove("svon");cur.setAttribute("aria-expanded","false");const c=cur;cur=null;if(back)c.focus({preventScroll:true});setTimeout(()=>{if(!cur&&pop)pop.hidden=true},220)}
function place(el){const sheet=innerWidth<640;pop.classList.toggle("sheet",sheet);if(sheet){pop.style.left=pop.style.top="";return}
 const r=el.getBoundingClientRect(),w=Math.min(460,innerWidth-24);pop.style.width=w+"px";let x=Math.max(12,Math.min(r.left+r.width/2-w/2,innerWidth-w-12));pop.style.left=x+"px";
 const ph=pop.offsetHeight,below=innerHeight-r.bottom,y=(below>=ph+14||below>r.top)?r.bottom+10:r.top-ph-10;pop.style.top=Math.max(10,Math.min(y,innerHeight-ph-10))+"px";pop.style.setProperty("--ax",Math.max(18,Math.min(r.left+r.width/2-x,w-18))+"px");pop.classList.toggle("up",y<r.top)}
function make(){pop=D.createElement("div");pop.id="svpop";pop.setAttribute("role","dialog");pop.setAttribute("aria-modal","false");pop.hidden=true;pop.innerHTML='<div class="svh"><i class="svgrab" aria-hidden="true"></i><span class="svv">📖 和合本修订版 · 2010</span><button type="button" class="svcopy" title="复制经文">复制</button><button type="button" class="svx" aria-label="关闭经文">✕</button></div><div class="svb" tabindex="-1"></div>';D.body.appendChild(pop);
 pop.querySelector(".svx").onclick=()=>close(true);
 pop.querySelector(".svcopy").onclick=e=>{const t=[...pop.querySelectorAll(".svs")].map(s=>s.querySelector("h4 span").textContent+"\n"+[...s.querySelectorAll("p")].map(p=>p.textContent).join(""));navigator.clipboard&&navigator.clipboard.writeText(t.join("\n\n")+"\n（和合本修订版）").then(()=>{e.target.textContent="已复制";setTimeout(()=>e.target.textContent="复制",1400)})};
 let y0=null;pop.addEventListener("touchstart",e=>{if(pop.classList.contains("sheet")&&e.target.closest(".svh"))y0=e.touches[0].clientY},{passive:true});pop.addEventListener("touchend",e=>{if(y0!=null&&e.changedTouches[0].clientY-y0>60)close();y0=null},{passive:true})}
async function open(el){if(cur===el){close();return}if(cur)close();if(!pop)make();cur=el;el.classList.add("svon");el.setAttribute("aria-expanded","true");
 const b=pop.querySelector(".svb");b.innerHTML='<p class="svload">正在载入经文…</p>';pop.hidden=false;place(el);requestAnimationFrame(()=>pop.classList.add("on"));
 try{await load()}catch(e){b.innerHTML='<p class="svmiss">经文库载入失败，请检查网络后重试。</p>';return}
 if(cur!==el)return;const ks=el.dataset.r.split("|");b.innerHTML=body(ks);pop.setAttribute("aria-label","经文 "+el.textContent);b.scrollTop=0;place(el)}
D.addEventListener("click",e=>{const el=e.target.closest(".sv");if(el){e.preventDefault();open(el);return}if(pop&&cur&&!pop.contains(e.target))close()});
D.addEventListener("keydown",e=>{if(e.key==="Escape"&&cur){close(true);return}const el=e.target.closest&&e.target.closest(".sv");if(el&&(e.key==="Enter"||e.key===" ")){e.preventDefault();open(el)}});
let rt=0;const re=()=>{if(cur&&!rt){rt=requestAnimationFrame(()=>{rt=0;if(!cur)return;const r=cur.getBoundingClientRect();if(!pop.classList.contains("sheet")&&(r.bottom<0||r.top>innerHeight))close();else place(cur)})}};
W.addEventListener("scroll",re,{passive:true});W.addEventListener("resize",re,{passive:true});
D.addEventListener("pointerover",e=>{if(!data&&e.target.closest&&e.target.closest(".sv"))load().catch(()=>{})},{passive:true});
W.SV={open,close,load};
})();
