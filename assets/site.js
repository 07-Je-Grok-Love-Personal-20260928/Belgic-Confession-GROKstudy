/* v4 目录：三级折叠（记忆状态）、拖宽（鼠标/触摸/笔，记忆宽度）、搜索过滤、滚动高亮、移动端抽屉 */
(function(){
var d=document,de=d.documentElement,nav=d.getElementById('toc');if(!nav)return;
var $=function(s,r){return (r||d).querySelector(s)},$$=function(s,r){return [].slice.call((r||d).querySelectorAll(s))};
var body=$('#tkbody'),grip=$('#tocgrip'),back=$('#tkback'),q=$('#tkq'),qn=$('#tkn'),none=$('.tk-none',nav);
var LS=window.localStorage,KO='tk4.open',KW='tk4.w',KM='tk4.wm',KH='tk4.hide';
function ld(k){try{return LS.getItem(k)}catch(e){return null}}function sv(k,v){try{if(v==null)LS.removeItem(k);else LS.setItem(k,v)}catch(e){}}
var wide=function(){return innerWidth>=1100};
function sidOf(li){var a=li.firstChild.lastChild;return a.getAttribute('data-s')}
/* ---------- 开合（每一级都可折叠，状态按 id 记忆） ---------- */
var open={};try{(JSON.parse(ld(KO))||[]).forEach(function(i){open[i]=1})}catch(e){}
var first=ld(KO)==null;
var items=$$('.tk-i.has',nav);
function setOpen(li,on,save){li.classList.toggle('open',!!on);var b=li.firstChild.firstChild;if(b&&b.tagName==='BUTTON')b.setAttribute('aria-expanded',on?'true':'false');var id=sidOf(li);if(on)open[id]=1;else delete open[id];if(save!==false)persist()}
var pt=0;function persist(){clearTimeout(pt);pt=setTimeout(function(){sv(KO,JSON.stringify(Object.keys(open)))},120)}
var KC='tk4.cur',onlyCur=ld(KC)==='1';
(function(){var tools=$('.tk-tools',nav);if(!tools)return;var b=d.createElement('button');b.type='button';b.className='tk-b';b.setAttribute('data-tk','only');tools.appendChild(b);
 b.addEventListener('click',function(){onlyCur=!onlyCur;sv(KC,onlyCur?'1':null);applyOnly()});
 window.__tkOnlyPaint=function(){b.setAttribute('aria-pressed',onlyCur?'true':'false');b.textContent=onlyCur?'◉ 只看当前部分：开':'◎ 只看当前部分'};})();
function applyOnly(){nav.classList.toggle('tk-only',onlyCur);if(window.__tkOnlyPaint)window.__tkOnlyPaint()}
applyOnly();
/* v5：当前部分置顶并展开，其余部分收起到一级 */items.forEach(function(li){var id=sidOf(li);var top=li.classList.contains('tk1');var on=top?li.classList.contains('is-cur'):(first?false:!!open[id]);if(top&&!on)delete open[id];if(on){li.classList.add('open');li.firstChild.firstChild.setAttribute('aria-expanded','true')}});
if(first){var c=$('.tk1.is-cur',nav);if(c)open[sidOf(c)]=1}
nav.addEventListener('click',function(e){
  var t=e.target.closest('.tk-tg');if(t){var li=t.closest('.tk-i');setOpen(li,!li.classList.contains('open'));e.preventDefault();return}
  var bt=e.target.closest('[data-tk]');if(bt){var k=bt.getAttribute('data-tk');
    if(k==='open')TK.expandAll();else if(k==='close')TK.collapseAll();else if(k==='cur')reveal(true);
    return}
  var a=e.target.closest('a');if(a&&!wide())hide();
});
/* ---------- 显示 / 隐藏 ---------- */
function isOpen(){return wide()?!de.classList.contains('tk-hide'):de.classList.contains('tk-open')}
function show(){if(wide()){de.classList.remove('tk-hide');sv(KH,null)}else{de.classList.add('tk-open');back.setAttribute('aria-hidden','false')}reveal(false)}
function hide(){if(wide()){de.classList.add('tk-hide');sv(KH,'1')}else{de.classList.remove('tk-open');back.setAttribute('aria-hidden','true')}}
function toggle(){isOpen()?hide():show()}
var tb=$('#tocbtn');if(tb)tb.addEventListener('click',toggle);$('#tocx').addEventListener('click',hide);back.addEventListener('click',hide);
d.addEventListener('keydown',function(e){if(e.key==='Escape'&&!wide()&&de.classList.contains('tk-open'))hide()});
/* ---------- 拖宽 ---------- */
function lim(){return wide()?[240,Math.max(240,Math.min(760,innerWidth-420))]:[260,Math.max(260,innerWidth-12)]}
function curW(){return Math.round(nav.getBoundingClientRect().width)}
function clamp(v){var l=lim();return Math.max(l[0],Math.min(l[1],Math.round(v)))}
function aria(v){var l=lim();grip.setAttribute('aria-valuemin',l[0]);grip.setAttribute('aria-valuemax',l[1]);grip.setAttribute('aria-valuenow',v)}
function apply(v,save){v=clamp(v);de.style.setProperty(wide()?'--tkw':'--tkwm',v+'px');aria(v);if(save)sv(wide()?KW:KM,v);return v}
function reset(){de.style.removeProperty(wide()?'--tkw':'--tkwm');sv(wide()?KW:KM,null);aria(curW())}
var drag=null,raf=0,want=0;
grip.addEventListener('pointerdown',function(e){if(e.button>0)return;drag={x:e.clientX,w:curW(),id:e.pointerId};try{grip.setPointerCapture(e.pointerId)}catch(x){}de.classList.add('tk-drag');nav.style.width=drag.w+'px';e.preventDefault()});
grip.addEventListener('pointermove',function(e){if(!drag)return;want=clamp(drag.w+e.clientX-drag.x);if(!raf)raf=requestAnimationFrame(function(){raf=0;nav.style.width=want+'px';aria(want)})});
function end(){if(!drag)return;var v=want||drag.w;drag=null;cancelAnimationFrame(raf);raf=0;nav.style.width='';apply(v,true);de.classList.remove('tk-drag');want=0}
grip.addEventListener('pointerup',end);grip.addEventListener('pointercancel',end);grip.addEventListener('lostpointercapture',end);
grip.addEventListener('dblclick',reset);
grip.addEventListener('keydown',function(e){var st=e.shiftKey?64:16,v=curW(),l=lim();
  if(e.key==='ArrowLeft')v-=st;else if(e.key==='ArrowRight')v+=st;else if(e.key==='Home')v=l[0];else if(e.key==='End')v=l[1];else if(e.key==='Enter'){reset();return}else return;e.preventDefault();apply(v,true)});
var rt=0;addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(function(){var v=curW(),c=clamp(v);if(c!==v)apply(c,false);else aria(v)},120)},{passive:true});
(function(){var k=wide()?KW:KM,sw=+ld(k);if(sw){var c=clamp(sw);de.style.setProperty(wide()?'--tkw':'--tkwm',c+'px')}aria(curW())})();
/* v5.2 M6：搜索结果高亮匹配的字 */
function unmark(li){var a=li.firstChild.lastChild;if(!a)return;[].slice.call(a.querySelectorAll('mark.tkm')).forEach(function(m){m.replaceWith(d.createTextNode(m.textContent))});a.normalize()}
function mark(li,s){var a=li.firstChild.lastChild;if(!a||!s)return;var w=d.createTreeWalker(a,NodeFilter.SHOW_TEXT),nodes=[],x;while((x=w.nextNode()))nodes.push(x);
  nodes.forEach(function(nd){var t=nd.nodeValue,low=t.toLowerCase(),i=low.indexOf(s);if(i<0||/\s/.test(s))return;var f=d.createDocumentFragment();f.appendChild(d.createTextNode(t.slice(0,i)));var m=d.createElement('mark');m.className='tkm';m.textContent=t.slice(i,i+s.length);f.appendChild(m);f.appendChild(d.createTextNode(t.slice(i+s.length)));nd.replaceWith(f)})}
/* ---------- 只看当前部分 ---------- */
/* ---------- 搜索过滤 ---------- */
var all=$$('.tk-i',nav).map(function(li){var t=li.firstChild.textContent;return {li:li,t:t.toLowerCase().replace(/\s+/g,'')}});
var qt=0;if(q)q.addEventListener('input',function(){clearTimeout(qt);qt=setTimeout(filter,90)});
function filter(){var s=(q.value||'').toLowerCase().replace(/\s+/g,'');
  if(!s){nav.classList.remove('tk-filter');all.forEach(function(o){o.li.classList.remove('m','mh');unmark(o.li)});qn.textContent='';none.hidden=true;return}
  nav.classList.add('tk-filter');var n=0;
  all.forEach(function(o){o.li.classList.remove('m','mh')});
  all.forEach(function(o){unmark(o.li);if(o.t.indexOf(s)>=0){n++;o.li.classList.add('m','mh');mark(o.li,s);var p=o.li.parentElement.closest('.tk-i');while(p){p.classList.add('m');p=p.parentElement.closest('.tk-i')}}});
  qn.textContent=n?n+' 项':'0';none.hidden=n>0}
/* ---------- 滚动高亮（由 app.js 的观察器调用） ---------- */
var page=d.body.getAttribute('data-page'),links={};
$$('.tk1.is-cur a[data-s]',nav).forEach(function(a){links[a.getAttribute('data-s')]=a});
var cur=null;
function act(id){var a=links[id];if(!a||a===cur)return;
  if(cur){cur.classList.remove('on');cur.removeAttribute('aria-current')}
  $$('.tk-i.on-p',nav).forEach(function(x){x.classList.remove('on-p')});
  a.classList.add('on');a.setAttribute('aria-current','location');cur=a;
  var p=a.closest('.tk-i').parentElement.closest('.tk-i');while(p){p.classList.add('on-p');p=p.parentElement.closest('.tk-i')}
  if(isOpen())reveal(false)}
function visibleTarget(){if(!cur)return null;var t=cur,li=cur.closest('.tk-i');var p=li.parentElement.closest('.tk-i');
  while(p){if(!p.classList.contains('open'))t=p.querySelector('a');p=p.parentElement.closest('.tk-i')}return t}
var rv=0;function reveal(force){if(!cur)return;
  if(force){var p=cur.closest('.tk-i').parentElement.closest('.tk-i');while(p){setOpen(p,1,false);p=p.parentElement.closest('.tk-i')}persist()}
  cancelAnimationFrame(rv);rv=requestAnimationFrame(function(){var t=visibleTarget();if(!t)return;var br=body.getBoundingClientRect(),r=t.getBoundingClientRect();
    if(force||r.top<br.top+8||r.bottom>br.bottom-8)body.scrollTop+=r.top-br.top-br.height*0.35})}
var xa=0;window.TK={act:act,show:show,hide:hide,isOpen:isOpen,setWidth:function(v){return apply(v,false)},limits:lim,
  expandAll:function(sync){var q=items.filter(function(li){return li.classList.contains('has')&&!li.classList.contains('open')});cancelAnimationFrame(xa);
    if(sync||q.length<60){q.forEach(function(li){setOpen(li,1,false)});persist();return}
    var i=0;(function step(){var e=Math.min(q.length,i+48);for(;i<e;i++)setOpen(q[i],1,false);if(i<q.length)xa=requestAnimationFrame(step);else persist()})()},
  collapseAll:function(){cancelAnimationFrame(xa);items.forEach(function(li){setOpen(li,0,false)});persist()}};
})();

;(function(){
var d=document,b=d.body,rm=matchMedia('(prefers-reduced-motion: reduce)').matches,$=function(s,r){return (r||d).querySelector(s)},$$=function(s,r){return [].slice.call((r||d).querySelectorAll(s))};
var T=window.TEC||{pages:[]},PG=b.dataset.page,KEY='tfu1.read',QK='tfu1.quiz';
function ld(k,def){try{var v=JSON.parse(localStorage.getItem(k));return v==null?def:v}catch(e){return def}}
function sv(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
/* reveal */ /* v8 perf */
if(!rm&&'IntersectionObserver'in window){d.documentElement.classList.add('js');var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -6% 0px'});$$('.reveal').forEach(function(el){io.observe(el)})}
/* toc：v4 见 toc4.js */
var wide=function(){return innerWidth>=1100};
var links={};$$('#toc .tk1.is-cur a[data-s]').forEach(function(a){links[a.getAttribute('data-s')]=a});
var secs=$$('section.l1[id],section.l2[id],section.l3[id]');
var rd=ld(KEY,{}),mine=rd[PG]||[];
function markRead(id){if(mine.indexOf(id)<0){mine.push(id);rd[PG]=mine;sv(KEY,rd);var a=links[id];if(a)a.classList.add('done');upd()}}
function upd(){var c=$('#pgread');if(c)c.textContent=mine.length}
mine.forEach(function(id){var a=links[id];if(a)a.classList.add('done')});
var cur=null,band=new Set(),order=new Map();secs.forEach(function(x,i){order.set(x,i)});
/* v4：跳过 content-visibility 尚未渲染的区块（位置是过期估计，会让高亮跳错） */
function live(x){return !x.checkVisibility||x.checkVisibility({contentVisibilityAuto:true})}
function setAct(id){if(id===cur)return;if(window.TK)TK.act(id);cur=id}
if('IntersectionObserver'in window){
 var rtry=0,rt=0;function pick(){var best=null,bi=-1;var lim=Math.max(64,innerHeight*.08);band.forEach(function(x){var i=order.get(x);if(i>bi&&live(x)&&x.getBoundingClientRect().top<=lim){bi=i;best=x}});if(!best)band.forEach(function(x){var i=order.get(x);if(i>bi&&live(x)){bi=i;best=x}});if(best){rtry=0;setAct(best.id)}else if(band.size&&rtry<8){rtry++;clearTimeout(rt);rt=setTimeout(pick,90)}}
 var ioA=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)band.add(e.target);else band.delete(e.target)});rtry=0;pick()},{rootMargin:'0px 0px -75% 0px'});
 addEventListener('scrollend',function(){rtry=0;pick()},{passive:true});
 var ioR=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){markRead(e.target.id);ioR.unobserve(e.target)}})},{rootMargin:'0px 0px -40% 0px'});
 secs.forEach(function(x){ioA.observe(x);if(x.classList.contains('l2'))ioR.observe(x)})}
var p=$('#prog'),H=0,de=d.documentElement;function measure(){H=Math.max(1,de.scrollHeight-innerHeight)}measure();
if('ResizeObserver'in window)new ResizeObserver(function(){measure();prog()}).observe(b);addEventListener('resize',measure,{passive:true});
var SDA=!rm&&window.CSS&&CSS.supports&&CSS.supports('animation-timeline: scroll()');function prog(){if(SDA)return;if(p)p.style.transform='scaleX('+Math.min(1,scrollY/H).toFixed(4)+')'}
var tk=0;addEventListener('scroll',function(){if(!tk){tk=1;requestAnimationFrame(function(){prog();tk=0})}},{passive:true});prog();upd();

/* counters */
var cs=$$('[data-count]');if(!rm&&cs.length){cs.forEach(function(c){var n=+c.dataset.count,t0=null;c.textContent='0';function st(t){if(!t0)t0=t;var p=Math.min(1,(t-t0)/1400);c.textContent=Math.round(n*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(st);else c.textContent=n}requestAnimationFrame(st);setTimeout(function(){c.textContent=n},2500)})}
/* tabs: scroll active into view */
var ta=$('.ptabs a.on');if(ta&&ta.parentNode)ta.parentNode.scrollLeft=Math.max(0,ta.offsetLeft-20);
/* exegesis open/close */
$$('[data-open]').forEach(function(x){x.onclick=function(){x.parentNode.previousElementSibling.querySelectorAll('details').forEach(function(e){e.open=true})}});
$$('[data-close]').forEach(function(x){x.onclick=function(){x.parentNode.previousElementSibling.querySelectorAll('details').forEach(function(e){e.open=false})}});
/* readers */
$$('[data-reader]').forEach(function(r){var zs=$$('.zh',r);
$$('[data-mode]',r).forEach(function(btn){btn.onclick=function(){var m=btn.dataset.mode;$$('[data-mode]',r).forEach(function(o){o.classList.toggle('ghost',o!==btn)});zs.forEach(function(z){z.classList.remove('masked','cue');if(m==='hide')z.classList.add('masked');if(m==='cue')z.classList.add('cue')})}});
$$('.verses li',r).forEach(function(li){li.onclick=function(){var z=$('.zh',li);if(z.classList.contains('masked')||z.classList.contains('cue'))z.classList.remove('masked','cue');else z.classList.add('masked')}})});
/* flip cards */
var fc=$('#fc'),seen={};$$('.flip').forEach(function(f,i){f.onclick=function(){f.classList.toggle('on');f.setAttribute('aria-pressed',f.classList.contains('on'));seen[i]=1;if(fc)fc.textContent=Object.keys(seen).length}});
/* quiz */
var qs=$('#qs');function score(){var n=$$('.opt.ok.picked').length;if(qs)qs.textContent=n;if(qs)sv(QK,{s:n,t:$$('.qq').length,d:$$('.qq').filter(function(q){return q.dataset.done}).length})}
$$('.qq').forEach(function(q){var a=+q.dataset.ans;$$('.opt',q).forEach(function(o){o.onclick=function(){if(q.dataset.done)return;q.dataset.done=1;var i=+o.dataset.i;o.classList.add('picked',i===a?'ok':'no');$$('.opt',q)[a].classList.add('ok');score()}})});
var qr=$('#qreset');if(qr)qr.onclick=function(){$$('.qq').forEach(function(q){delete q.dataset.done;$$('.opt',q).forEach(function(o){o.classList.remove('ok','no','picked')})});score()};
/* layers slider */
$$('[data-layers]').forEach(function(w){var r=$('input[type=range]',w),o=$('output',w),g=$('.lyrgrid',w),names=['只看第1层：使徒信经','叠到第2层：加上尼西亚新增','三层全开'];
function ap(){var v=+r.value;$$('.lyi',w).forEach(function(i){i.classList.toggle('off',+i.dataset.l>v)});if(o)o.textContent=names[v-1];w.dataset.v=v}
r.addEventListener('input',ap);ap()});
/* venn */
$$('.venn .vr').forEach(function(g){function go(){var t=d.getElementById('vreg-'+g.dataset.r);if(!t)return;t.scrollIntoView({behavior:rm?'auto':'smooth',block:'center'});$$('.vreg.hl').forEach(function(x){x.classList.remove('hl')});t.classList.add('hl');setTimeout(function(){t.classList.remove('hl')},2200)}
g.addEventListener('click',go);g.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();go()}})});
/* dort layers tabs */
$$('[data-dl]').forEach(function(w){var ps=$$('.dpan',w),ns=$$('.dnav a',w);if(!ps.length)return;w.classList.add('dl-js');function show(id){var ok=false;ps.forEach(function(p){var on=p.id===id;p.classList.toggle('on',on);if(on)ok=true});ns.forEach(function(a){a.classList.toggle('on',a.dataset.p===id)});return ok}
ns.forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();show(a.dataset.p)})});
function hash(){var h=location.hash.slice(1);if(h&&d.getElementById(h)&&w.contains(d.getElementById(h))&&d.getElementById(h).classList.contains('dpan')){show(h);d.getElementById(h).scrollIntoView()}}
show(ps[0].id);hash();addEventListener('hashchange',hash)});
/* recite */
$$('[data-rtool]').forEach(function(tb){var rc=tb.nextElementSibling;if(!rc||!rc.hasAttribute('data-recite'))return;var ls=$$('.rls li',rc),timer=null,i=0,btn=$('[data-rplay]',tb);
function mode(m){rc.classList.remove('m-hide','m-cue');ls.forEach(function(l){l.classList.remove('show')});if(m==='hide')rc.classList.add('m-hide');if(m==='cue')rc.classList.add('m-cue');$$('[data-rm]',tb).forEach(function(x){x.classList.toggle('ghost',x.dataset.rm!==m)})}
$$('[data-rm]',tb).forEach(function(x){x.onclick=function(){stop();mode(x.dataset.rm)}});
ls.forEach(function(l){l.addEventListener('click',function(){if(rc.classList.contains('m-hide')||rc.classList.contains('m-cue'))l.classList.toggle('show')})});
function stop(){if(timer){clearInterval(timer);timer=null}ls.forEach(function(l){l.classList.remove('now')});if(btn)btn.textContent='▶ 跟读'}
function step(){ls.forEach(function(l){l.classList.remove('now')});if(i>=ls.length){stop();return}var l=ls[i++];l.classList.add('now');l.classList.add('show');var r=l.getBoundingClientRect();if(r.top<80||r.bottom>innerHeight-60)l.scrollIntoView({block:'center',behavior:rm?'auto':'smooth'})}
if(btn)btn.onclick=function(){if(timer){stop();return}i=0;var sp=+($('[data-rspeed]',tb).value)||1700;btn.textContent='■ 停止';step();timer=setInterval(step,sp)}});
/* mastery */
(function(){var MK='tfu1.mas',m=ld(MK,{});var items=$$('.mi[data-k]');if(!items.length&&!$$('.cseg').length)return;
function paint(){items.forEach(function(e){var k=e.dataset.k,on=!!m[k];e.classList.toggle('done',on);var c=$('input',e);if(c)c.checked=on});
$$('[data-mring]').forEach(function(r){var p=r.dataset.mring,all=items.filter(function(e){return e.dataset.k.indexOf(p)===0}),n=all.filter(function(e){return m[e.dataset.k]}).length;var a=$('.mn1',r),z=$('.mn2',r),f=$('.rf',r);if(a)a.textContent=n;if(z)z.textContent=all.length;if(f)f.setAttribute('stroke-dasharray',(all.length?n/all.length*100:0)+' 100')});
$$('.cseg').forEach(function(s){s.classList.toggle('done',!!m['hc'+s.dataset.n])})}
items.forEach(function(e){var c=$('input',e);if(c)c.onchange=function(){if(c.checked)m[e.dataset.k]=1;else delete m[e.dataset.k];sv(MK,m);paint()}});paint()})();
/* index progress */
var steps=$$('.step');if(steps.length){var tot=0,got=0;(T.pages||[]).forEach(function(p){var n=p.n,c=(rd[p.k]||[]).length;if(c>n)c=n;tot+=n;got+=c;var st=$('.step[data-pg="'+p.k+'"]');if(st){var i=$('.bar i',st),e=$('.pc',st);if(i)i.style.width=(n?c/n*100:0)+'%';if(e)e.textContent=c?(c>=n?'✓ 已读完':'已读 '+c+'/'+n):'未读';if(c>=n&&n)st.classList.add('done')}});
var pct=tot?Math.round(got/tot*100):0;var rf=$('#ringf'),rn=$('#ringn');if(rf)rf.setAttribute('stroke-dasharray',pct+' 100');if(rn)rn.textContent=pct+'%';var a=$('#readn'),z=$('#readt');if(a)a.textContent=got;if(z)z.textContent=tot;
var q=ld(QK,null),qe=$('#quizs');if(qe&&q)qe.textContent=q.s+' / '+q.t+(q.d<q.t?'（未答完）':'');
var rp=$('#resetp');if(rp)rp.onclick=function(){try{localStorage.removeItem(KEY);localStorage.removeItem(QK)}catch(e){}location.reload()}}

/* v6 辅助区块：目录/链接/哈希跳转时自动展开所在的 <details>；全部展开/收起 */
(function(){function openFor(el){var o=false,p=el;while(p&&p!==d.body){if(p.tagName==='DETAILS'&&!p.open){p.open=true;o=true}p=p.parentElement}return o}
function tgt(h){if(!h)return null;try{h=decodeURIComponent(h)}catch(e){}return d.getElementById(h)}
function go(){var t=tgt(location.hash.slice(1));if(t&&openFor(t)){setTimeout(function(){t.scrollIntoView()},40);setTimeout(function(){t.scrollIntoView()},400)}}
addEventListener('hashchange',go);go();
d.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*="#"]');if(!a)return;var h=a.getAttribute('href'),i=h.indexOf('#');if(i<0)return;var f=h.slice(0,i);if(f&&f!==location.pathname.split('/').pop())return;var t=tgt(h.slice(i+1));if(t)openFor(t)});
$$('[data-secall]').forEach(function(x){x.onclick=function(){var on=x.dataset.secall==='open';$$('details.secd').forEach(function(e){e.open=on})}});
})();
})();
/* ===== v7 START ===== */
(function(){var rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
document.querySelectorAll('[data-sline]').forEach(function(box){var st=[].slice.call(box.querySelectorAll('.sl-st')),n=st.length,cur=-1,tm=null,bar=box.querySelector('.sl-bar i'),pos=box.querySelector('.sl-pos'),pb=box.querySelector('[data-sl=play]');
 function show(i){cur=(i+n)%n;st.forEach(function(s,j){s.classList.toggle('on',j===cur);s.classList.toggle('done',j<cur)});if(bar)bar.style.setProperty('--p',(n>1?cur/(n-1)*100:100)+'%');if(pos)pos.textContent=(cur+1)+' / '+n}
 function stop(){if(tm){clearInterval(tm);tm=null}if(pb)pb.textContent='▶ 播放'}
 function play(){stop();if(cur>=n-1)show(0);else show(cur+1);if(pb)pb.textContent='⏸ 暂停';tm=setInterval(function(){if(cur>=n-1){stop();return}show(cur+1)},rm?3200:2300)}
 box.classList.add('armed');show(0);
 box.addEventListener('click',function(e){var b=e.target.closest('[data-sl]');if(!b)return;var a=b.getAttribute('data-sl');if(a==='play'){tm?stop():play()}else{stop();show(cur+(a==='next'?1:-1))}});
 st.forEach(function(s,j){s.addEventListener('click',function(e){if(e.target.closest('a'))return;stop();show(j)})});
 if(!rm&&'IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){io.disconnect();play()}})},{threshold:.35});io.observe(box)}
});})();
/* ===== v7 END ===== */

/* v8 笔记标记开关（存于本机浏览器） */
(function(){var de=document.documentElement,K='mk.off';function paint(){var off=de.classList.contains('mkoff');document.querySelectorAll('[data-mktog]').forEach(function(b){b.setAttribute('aria-pressed',String(!off));b.textContent=off?'标记：关':'标记：开'})}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-mktog]');if(!b)return;de.classList.toggle('mkoff');try{localStorage.setItem(K,de.classList.contains('mkoff')?'1':'0')}catch(x){}paint()});paint()})();

/* v4：重点标记悬停/长按提示其含义（与图例一致），首次悬停时才设置，零开销 */
(function(){var M={'mk-hl':'必背·荧光（核心句）','mk-core':'必背·荧光（核心句）','mk-u':'重点·金实线','mk-x':'难点·红波浪','mk-w':'误读·橙双线','mk-d':'年代·青点线','mk-a':'应用·绿底','mk-k':'术语·领域色','mk-ref':'经文·蓝虚线'};
document.addEventListener('pointerover',function(e){var t=e.target;if(!t.classList||t.title)return;for(var k in M){if(t.classList.contains(k)){t.title=M[k];break}}},{passive:true})})();

;/* t87：主题切换 + 背诵版全部展开/收起 */
(function(){var d=document,de=d.documentElement,K='ui.theme',C={night:'#070d22',dawn:'#f7f1e6',jade:'#03201e',ocean:'#04182b',grape:'#140a26',parch:'#f3e9d2'};
var box=d.getElementById('thm'),btn=d.getElementById('thmb');
function cur(){return de.getAttribute('data-theme')||'night'}
function mark(){[].forEach.call(d.querySelectorAll('[data-theme-set]'),function(b){b.setAttribute('aria-checked',b.getAttribute('data-theme-set')===cur())})}
function set(t){de.classList.add('thx');if(t==='night')de.removeAttribute('data-theme');else de.setAttribute('data-theme',t);try{localStorage.setItem(K,t)}catch(e){}var m=d.querySelector('meta[name="theme-color"]');if(m)m.setAttribute('content',C[t]);mark();clearTimeout(set._t);set._t=setTimeout(function(){var r=function(){de.classList.remove('thx')};if(window.requestIdleCallback)requestIdleCallback(r,{timeout:3000});else r()},600)}
if(box&&btn){btn.addEventListener('click',function(e){e.stopPropagation();var o=box.classList.toggle('open');btn.setAttribute('aria-expanded',o)});
 [].forEach.call(d.querySelectorAll('[data-theme-set]'),function(b){b.addEventListener('click',function(){set(b.getAttribute('data-theme-set'));box.classList.remove('open');btn.setAttribute('aria-expanded','false')})});
 d.addEventListener('click',function(e){if(!box.contains(e.target)){box.classList.remove('open');btn.setAttribute('aria-expanded','false')}});
 d.addEventListener('keydown',function(e){if(e.key==='Escape'){box.classList.remove('open');btn.setAttribute('aria-expanded','false')}});mark()}
[].forEach.call(d.querySelectorAll('[data-rx]'),function(b){b.addEventListener('click',function(){var o=b.getAttribute('data-rx')==='open';[].forEach.call(d.querySelectorAll('details.rfx'),function(x){x.open=o})})});
})();
;(function(){var de=document.documentElement,K='ui.core';try{if(localStorage.getItem(K)==='1')de.classList.add('coreonly')}catch(x){}
function paint(){var on=de.classList.contains('coreonly');document.querySelectorAll('[data-coreonly]').forEach(function(b){b.setAttribute('aria-pressed',String(on));b.textContent=on?'只看核心：开':'只看核心：关'})}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-coreonly]');if(!b)return;de.classList.toggle('coreonly');try{localStorage.setItem(K,de.classList.contains('coreonly')?'1':'0')}catch(x){}paint();b.scrollIntoView({block:'center'})});paint()})();

;/* 比利时信条深读：朗读、填空、交互地图 */
(function(){
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
/* TTS */
var syn=window.speechSynthesis,curEl=null;
if(!syn||!window.SpeechSynthesisUtterance){document.documentElement.classList.add('nospeech')}
function stop(){if(syn)syn.cancel();if(curEl)curEl.classList.remove('speaking');curEl=null}
document.addEventListener('click',function(e){
  var b=e.target.closest&&e.target.closest('[data-speak]');
  if(b&&syn){var el=$(b.dataset.speak);if(!el)return;stop();var c=el.cloneNode(true);$$('sup,.fnref',c).forEach(function(x){x.remove()});
    var txt=c.textContent.replace(/\s+/g,' ').trim(),parts=txt.match(/[^。！？；]{1,180}[。！？；]?/g)||[txt];
    var d=el.closest('details');if(d)d.open=true;curEl=el;el.classList.add('speaking');
    var vs=syn.getVoices().filter(function(v){return /zh[-_]?CN|cmn|Chinese/i.test(v.lang+v.name)});
    parts.forEach(function(p,i){var u=new SpeechSynthesisUtterance(p);u.lang='zh-CN';u.rate=.95;if(vs[0])u.voice=vs[0];if(i===parts.length-1)u.onend=function(){if(curEl===el){el.classList.remove('speaking');curEl=null}};syn.speak(u)});return}
  if(e.target.closest&&e.target.closest('[data-stop]')){stop();return}
  var z=e.target.closest&&e.target.closest('button.cz');
  if(z){var on=z.classList.toggle('on');z.textContent=on?z.dataset.a:'＿'.repeat(z.dataset.a.length)}
});
var ca=$('#czall'),ch=$('#czhide');
if(ca)ca.onclick=function(){$$('button.cz').forEach(function(z){z.classList.add('on');z.textContent=z.dataset.a})};
if(ch)ch.onclick=function(){$$('button.cz').forEach(function(z){z.classList.remove('on');z.textContent='＿'.repeat(z.dataset.a.length)})};
})();

;/* v4：锚点精确跳转。content-visibility 让远处区块只有估计高度，原生跳转会落偏；
   这里先强制渲染目标及其祖先，再逐帧校正（瞬时滚动，直到目标稳定在顶部）；用户一滚动/触摸就停止。 */
(function(){var raf=0,stop=0,d=document;
function off(el){return parseFloat(getComputedStyle(el).scrollMarginTop)||0}
function fix(id){var el;try{el=d.getElementById(decodeURIComponent(id))}catch(x){}if(!el)return;cancelAnimationFrame(raf);stop=0;
 [].forEach.call(d.querySelectorAll('.cv-on'),function(x){x.classList.remove('cv-on')});for(var p=el;p&&p!==d.body;p=p.parentElement)p.classList.add('cv-on');
 var ok=0,n=0,m=off(el);
 (function f(){if(stop)return;var t=el.getBoundingClientRect().top-m;
  if(Math.abs(t)>1.5){window.scrollTo({top:window.scrollY+t,behavior:'instant'});ok=0}else ok++;
  if(ok<6&&++n<120)raf=requestAnimationFrame(f)})()}
['wheel','touchstart','keydown'].forEach(function(e){addEventListener(e,function(){stop=1},{passive:true})});
d.addEventListener('click',function(e){if(e.defaultPrevented||e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
 var a=e.target.closest&&e.target.closest('a[href*="#"]');if(!a||a.target)return;var u=new URL(a.href,location.href);
 if(u.pathname!==location.pathname||u.hash.length<2)return;var id;try{id=decodeURIComponent(u.hash.slice(1))}catch(x){return}
 if(!d.getElementById(id))return;e.preventDefault();
 if(location.hash!==u.hash){history.pushState(null,'',u.hash);try{dispatchEvent(new HashChangeEvent('hashchange'))}catch(x){}}
 fix(id)});
addEventListener('popstate',function(){if(location.hash.length>1)fix(location.hash.slice(1))});
if(location.hash.length>1){fix(location.hash.slice(1));addEventListener('load',function(){fix(location.hash.slice(1))})}
})();

;/* v3：本地 Leaflet + 多底图切换与自动回退；离线示意 SVG 始终可见 */
(function(){
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var TILES=[
  {id:'osm',n:'OpenStreetMap',url:'https://tile.openstreetmap.org/{z}/{x}/{y}.png',a:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>',max:19},
  {id:'osmde',n:'OSM 德国',url:'https://tile.openstreetmap.de/{z}/{x}/{y}.png',a:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>',max:18},
  {id:'osmfr',n:'OSM France',url:'https://{s}.tile.openstreetmap.fr/osmfr/{z}/{x}/{y}.png',s:'abc',a:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> / OSM France',max:20},
  {id:'hot',n:'OSM HOT',url:'https://{s}.tile.openstreetmap.fr/hot/{z}/{x}/{y}.png',s:'abc',a:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>, HOT',max:20},
  {id:'carto',n:'CARTO 浅色',url:'https://{s}.basemaps.cartocdn.com/light_all/{z}/{x}/{y}.png',s:'abcd',a:'&copy; OSM &copy; <a href="https://carto.com/attributions">CARTO</a>',max:20},
  {id:'voyager',n:'CARTO Voyager',url:'https://{s}.basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}.png',s:'abcd',a:'&copy; OSM &copy; <a href="https://carto.com/attributions">CARTO</a>',max:20},
  {id:'dark',n:'CARTO 深色',url:'https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}.png',s:'abcd',a:'&copy; OSM &copy; <a href="https://carto.com/attributions">CARTO</a>',max:20},
  {id:'esri',n:'Esri 街道',url:'https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}',a:'Tiles &copy; Esri',max:19},
  {id:'topo',n:'Esri 地形',url:'https://server.arcgisonline.com/ArcGIS/rest/services/World_Topo_Map/MapServer/tile/{z}/{y}/{x}',a:'Tiles &copy; Esri',max:19},
  {id:'sat',n:'Esri 卫星',url:'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',a:'Tiles &copy; Esri',max:19},
  {id:'otm',n:'OpenTopoMap',url:'https://{s}.tile.opentopomap.org/{z}/{x}/{y}.png',s:'abc',a:'&copy; OSM, SRTM &copy; <a href="https://opentopomap.org">OpenTopoMap</a> (CC-BY-SA)',max:17},
  {id:'gaode',n:'高德（中国备用，GCJ-02 有偏移）',url:'https://webrd0{s}.is.autonavi.com/appmaptile?lang=zh_cn&size=1&scale=1&style=8&x={x}&y={y}&z={z}',s:'1234',a:'&copy; 高德地图（GCJ-02 火星坐标，欧洲位置会偏移；仅作网络备用）',max:18}
];
var KEY='ui.tiles', st={ready:0,q:[]};
function loadLib(cb){
  if(window.L){st.ready=2;return cb()}
  if(st.ready===1){st.q.push(cb);return}
  st.ready=1;st.q.push(cb);
  var l=document.createElement('link'),cssOk=0,jsOk=0;l.rel='stylesheet';l.href='assets/leaflet/leaflet.css';l.onload=l.onerror=function(){cssOk=1;go()};document.head.appendChild(l);
  function go(){if(!cssOk||!jsOk)return;st.ready=2;st.q.forEach(function(f){try{f()}catch(e){}});st.q=[]}
  var s=document.createElement('script');s.src='assets/leaflet/leaflet.js';s.async=true;
  s.onload=function(){jsOk=1;go()};
  s.onerror=function(){st.ready=0;st.q.forEach(function(f){try{f()}catch(e){}});st.q=[]};
  document.head.appendChild(s);
}
function pref(){try{var v=localStorage.getItem(KEY);if(v){for(var i=0;i<TILES.length;i++)if(TILES[i].id===v)return i}}catch(e){}return 0}
function save(id){try{localStorage.setItem(KEY,id)}catch(e){}}
function layerOf(i){
  var t=TILES[i];
  return L.tileLayer(t.url,{maxZoom:t.max||18,attribution:t.a,subdomains:t.s||'abc',updateWhenIdle:true,keepBuffer:2,className:'tl-'+t.id});
}
function attach(map, sel, stat, start){
  var cur=-1, lyr=null, loaded=0, tmr=0, auto=1, tries=0;
  function use(i, fromUser){
    i=((i%TILES.length)+TILES.length)%TILES.length;
    if(i===cur&&lyr)return;
    if(lyr){map.removeLayer(lyr);lyr=null}
    cur=i;loaded=0;tries++;
    if(sel)sel.value=TILES[i].id;
    if(stat)stat.textContent='正在加载「'+TILES[i].n+'」…';
    lyr=layerOf(i);
    lyr.on('tileload',function(){loaded++;if(stat&&loaded===1){stat.textContent='底图：'+TILES[i].n;save(TILES[i].id)}});
    lyr.on('tileerror',function(){if(auto&&loaded===0){clearTimeout(tmr);tmr=setTimeout(function(){if(loaded===0)fail()},400)}});
    lyr.addTo(map);
    clearTimeout(tmr);
    tmr=setTimeout(function(){if(loaded===0)fail()}, fromUser?8000:5500);
  }
  function fail(){
    if(!auto||loaded>0){if(stat&&loaded===0)stat.textContent='底图暂时无法显示，请换一个来源，或看左侧/上方示意图。';return}
    if(tries>=TILES.length){if(stat)stat.textContent='所有在线底图都未能加载。示意图仍可阅读。';auto=0;return}
    use(cur+1,false);
  }
  if(sel){
    TILES.forEach(function(t){var o=document.createElement('option');o.value=t.id;o.textContent=t.n;sel.appendChild(o)});
    sel.addEventListener('change',function(){auto=0;tries=0;use(TILES.findIndex(function(t){return t.id===sel.value}),true)});
  }
  use(start,false);
  return {switch:function(id){var i=TILES.findIndex(function(t){return t.id===id});if(i>=0)use(i,true)}};
}
function boot(box){
  if(box.dataset.ok)return;
  var js=$(box.getAttribute('data-src')||('script.mapdata[data-map="'+box.getAttribute('data-map')+'"]'));
  var wrap=box.closest('.livemap')||box.parentElement;
  var fail=function(msg){box.innerHTML='<p class="lfail">'+(msg||'交互地图未能加载。请看示意图与地点表——无需网络。')+'</p>';box.dataset.ok='fail'};
  if(!window.L){return fail('Leaflet 未能从本站加载。示意图仍可阅读。')}
  if(!js){return fail()}
  var d;try{d=JSON.parse(js.textContent)}catch(e){return fail()}
  box.dataset.ok=1;box.innerHTML='';
  var m=L.map(box,{scrollWheelZoom:false,worldCopyJump:true,zoomControl:true,attributionControl:true});
  var pts=[];(d.p||[]).forEach(function(p){pts.push([p.la,p.lo])});
  (d.r||[]).forEach(function(x){if(x&&x.length===2&&typeof x[0]==='number')pts.push(x)});
  if(d.view){m.setView(d.view,d.z||5)}else if(pts.length){m.setView(pts[0],5)}else m.setView([50.2,4.2],5);
  var sel=wrap&&wrap.querySelector('.tilesel');
  var stat=wrap&&wrap.querySelector('.mapstat');
  attach(m,sel,stat,pref());
  (d.lines||[]).forEach(function(ln){
    L.polyline(ln.latlngs,{color:ln.c||'#d4af37',weight:ln.w||3,dashArray:ln.dash||'6 8',opacity:.9}).addTo(m);
  });
  if(d.r&&d.r.length>1&&!(d.lines&&d.lines.length)){
    L.polyline(d.r,{color:'#d4af37',weight:3,dashArray:'6 8',opacity:.9}).addTo(m);
  }
  (d.p||[]).forEach(function(p){
    var r=p.k==='core'?11:p.k==='hub'?10:8;
    var c=L.circleMarker([p.la,p.lo],{radius:r,color:'#fff',weight:2,fillColor:p.c||'#d4af37',fillOpacity:.95}).addTo(m);
    c.bindPopup('<b>'+p.n+'</b><br>'+p.t);
    if(p.k==='core'||p.k==='hub'){var mob=matchMedia('(max-width:640px)').matches&&!wrap.classList.contains('lm-full');
      c.bindTooltip((p.n.split(' ')[0]||p.n),{permanent:!mob,direction:mob?'top':'right',offset:mob?[0,-8]:[8,0],className:'mtip'});
      if(mob)c.on('click',function(){c.openTooltip()});}
  });
  if(pts.length>1)try{m.fitBounds(pts,{padding:[28,28],maxZoom:d.maxZ||8})}catch(e){}
  m.on('focus',function(){m.scrollWheelZoom.enable()});
  m.on('blur',function(){m.scrollWheelZoom.disable()});
  setTimeout(function(){m.invalidateSize()},200);
  box._map=m;
  if(wrap&&!wrap.querySelector('.lm-tools')){
    var bar=wrap.querySelector('.mapbar'), tools=document.createElement('span');tools.className='lm-tools';
    var bs=document.createElement('button');bs.type='button';bs.className='lm-btn lm-base';bs.textContent='🗺 底图';bs.setAttribute('aria-expanded','false');bs.title='切换在线底图';
    var fs=document.createElement('button');fs.type='button';fs.className='lm-btn lm-fs';fs.textContent='⛶ 全屏';fs.setAttribute('aria-pressed','false');
    tools.appendChild(bs);tools.appendChild(fs);
    if(bar){bar.appendChild(tools);bs.addEventListener('click',function(){var on=wrap.classList.toggle('lm-pick');bs.setAttribute('aria-expanded',on?'true':'false')});}
    var setFull=function(on){if(on&&!wrap._ph){var ph=document.createComment('lm');wrap.parentNode.insertBefore(ph,wrap);wrap._ph=ph;document.body.appendChild(wrap)}
      else if(!on&&wrap._ph){wrap._ph.parentNode.insertBefore(wrap,wrap._ph);wrap._ph.remove();wrap._ph=null}
      wrap.classList.toggle('lm-full',on);document.documentElement.classList.toggle('lm-fullpage',!!document.querySelector('.livemap.lm-full'));fs.textContent=on?'✕ 退出全屏':'⛶ 全屏';fs.setAttribute('aria-pressed',on?'true':'false');
      setTimeout(function(){try{m.invalidateSize();if(pts.length>1)m.fitBounds(pts,{padding:[28,28],maxZoom:d.maxZ||8})}catch(e){}},80)};
    fs.addEventListener('click',function(){setFull(!wrap.classList.contains('lm-full'))});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&wrap.classList.contains('lm-full'))setFull(false)});
    if(!bar)wrap.appendChild(tools);
  }
}
function watch(){
  var els=$$('.livebox');
  if(!els.length)return;
  var go=function(el){loadLib(function(){boot(el)})};
  if(!('IntersectionObserver' in window)){els.forEach(go);return}
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){io.unobserve(e.target);go(e.target)}})},{rootMargin:'350px 0px'});
  els.forEach(function(el){io.observe(el)});
  /* v5.2：页面只有 1–2 张实时地图时（如 hist），空闲时预先初始化；content-visibility 的估算高度可能让程序化跳转落偏，地图会一直停在“等待加载”。多地图页（atlas）仍按需懒加载。 */
  if(els.length<=2){var pre=function(){els.forEach(function(el){if(!el._map&&el.dataset.ok!=='fail'){io.unobserve(el);go(el)}})};if(window.requestIdleCallback)requestIdleCallback(pre,{timeout:2500});else setTimeout(pre,1500)}
  /* v5.2 H1：离屏地图暂停渲染（隐藏瓦片与图层，停止动画）；同时只保留最近使用的 2 张地图处于活动状态，其余销毁，回到附近时再重建。 */
  var lru=[];
  function pause(el,on){var m=el._map;if(!m)return;var c=m.getContainer();c.classList.toggle('mp-paused',on);if(!on){try{m.invalidateSize()}catch(e){}}}
  function destroy(el){var m=el._map;if(!m)return;
    /* v5.2：不销毁地图实例，只卸载底图瓦片以释放渲染与内存；回到附近时重新装上。这样所有地图始终保持已初始化状态。 */
    /* 保留瓦片图层：卸载后离屏地图会显示“无瓦片”，且回到附近时需重新请求 */
    pause(el,true);lru=lru.filter(function(x){return x!==el})}
  var po=new IntersectionObserver(function(es){es.forEach(function(e){var el=e.target;
    if(e.isIntersecting){if(el._map){pause(el,false);lru=lru.filter(function(x){return x!==el});lru.push(el)}}
    else if(el._map){pause(el,true)}
  })},{rootMargin:'200px 0px'});
  els.forEach(function(el){po.observe(el)});
  var lruSet=function(){els.forEach(function(el){if(el._map&&lru.indexOf(el)<0)lru.push(el)})};
  var trim=function(){lruSet();
    var act=lru.filter(function(el){return el._map&&!el._map.getContainer().classList.contains('mp-paused')});
    var idle=lru.filter(function(el){return el._map&&el._map.getContainer().classList.contains('mp-paused')});
    while(act.length+idle.length>2&&idle.length){destroy(idle.shift())}
  };
  var t=0,tk=function(){clearTimeout(t);t=setTimeout(trim,900)};
  addEventListener('scroll',tk,{passive:true});
  setInterval(function(){if(els.some(function(e){return e._map}))trim()},2500);
  window.__mapStat=function(){return {maps:els.filter(function(e){return e._map}).length,paused:els.filter(function(e){return e._map&&e._map.getContainer().classList.contains('mp-paused')}).length}};
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',watch);else watch();
})();

;/* v5 经文弹窗：点击经文引用 → 和合本修订版（RCUV 2010）经文；再点关闭；Esc / 点外部关闭；手机为底部抽屉。 */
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
 if(cur!==el)return;const ks=el.dataset.r.split("|").filter(Boolean);b.innerHTML=body(ks);
 /* v5.2 M7：多个出处时加标签，点标签只看该出处；“全部”显示所有 */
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
let rt=0;/* v5.2：区分用户滚动与布局引起的滚动。content-visibility / 预渲染可能在弹窗打开后改变上方区块高度，使经文被推出视口；此时不关闭弹窗，而是把经文带回原位并重新定位。 */
let uiAt=0,uiY=0;["wheel","touchmove","keydown"].forEach(t=>W.addEventListener(t,()=>{uiAt=performance.now()},{passive:true,capture:true}));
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
/* v5.2 M5：背诵版页面的“干净背诵”模式，隐藏每条下面重复的“经文参考”“原文页 · 学习课程”折叠条 */
(()=>{const pg=document.body.dataset.page;if(!["bct","hct","dtt","creedsx"].includes(pg))return;const H=document.documentElement,K="ui.clean";
try{if(localStorage.getItem(K)==="1")H.classList.add("cleanrec")}catch(e){}
const go=()=>{const bar=document.querySelector("main .secbar")||document.querySelector("main .mklegend")||document.querySelector("main nav.ptabs");if(!bar)return;
 const b=document.createElement("button");b.type="button";b.className="btn ghost cleanbtn";b.setAttribute("data-clean","");
 const paint=()=>{const on=H.classList.contains("cleanrec");b.setAttribute("aria-pressed",String(on));b.textContent=on?"干净背诵：开":"干净背诵：关"};
 b.addEventListener("click",()=>{H.classList.toggle("cleanrec");try{localStorage.setItem(K,H.classList.contains("cleanrec")?"1":"0")}catch(e){}paint()});
 paint();
 if(bar.classList.contains("secbar"))bar.appendChild(b);else bar.insertAdjacentElement("afterend",b)};
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go();
})();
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

;/* v6.0 顶部参照 whole-bible-study 的分组下拉导航 + 目录层级按钮 + 5模式图标记忆图 */
(function(){
var d=document,de=d.documentElement;
/* 1. 顶部 ☰ 按钮联动侧边目录 */
var topBtn=d.getElementById('tocBtnTop');
if(topBtn){topBtn.addEventListener('click',function(){if(window.TK){window.TK.isOpen()?window.TK.hide():window.TK.show()}})}

/* 2. 顶部分组下拉菜单（视口边界防溢出） */
var ngs=[].slice.call(d.querySelectorAll('header.top .ng'));
function closeAll(except){
  ngs.forEach(function(g){
    if(g===except)return;
    g.classList.remove('open');
    var b=g.querySelector('.ngb');if(b)b.setAttribute('aria-expanded','false');
  });
}
function posMenu(g){
  var b=g.querySelector('.ngb'),m=g.querySelector('.ndd');if(!b||!m)return;
  var r=b.getBoundingClientRect(),topH=d.getElementById('topbar')?d.getElementById('topbar').getBoundingClientRect().height:52;
  m.style.top=Math.round(topH+4)+'px';
  var mw=Math.min(320,innerWidth-24);
  var left=Math.max(12,Math.min(r.left,innerWidth-mw-12));
  m.style.left=Math.round(left)+'px';
}
ngs.forEach(function(g){
  var b=g.querySelector('.ngb');if(!b)return;
  b.addEventListener('click',function(e){
    e.stopPropagation();
    var willOpen=!g.classList.contains('open');
    closeAll(willOpen?g:null);
    if(willOpen){posMenu(g);g.classList.add('open');b.setAttribute('aria-expanded','true')}
    else{g.classList.remove('open');b.setAttribute('aria-expanded','false')}
  });
});
d.addEventListener('click',function(e){if(!e.target.closest('header.top .ng'))closeAll(null)});
d.addEventListener('keydown',function(e){if(e.key==='Escape')closeAll(null)});
addEventListener('resize',function(){ngs.forEach(function(g){if(g.classList.contains('open'))posMenu(g)})},{passive:true});

/* 3. 目录层级快捷按钮（1级 / 2级 / 3级 / 全部） */
var lvBar=d.querySelector('.toclv');
if(lvBar){
  var lvBtns=[].slice.call(lvBar.querySelectorAll('button[data-lv]'));
  lvBar.addEventListener('click',function(e){
    var b=e.target.closest('button[data-lv]');if(!b)return;
    var lv=+b.getAttribute('data-lv');
    lvBtns.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
    var nav=d.getElementById('toc');if(!nav)return;
    var items=[].slice.call(nav.querySelectorAll('.tk-i.has'));
    items.forEach(function(li){
      var isL1=li.classList.contains('tk1'),isL2=li.classList.contains('tk2');
      var open=(lv>=9)||(lv===3&&(isL1||isL2))||(lv===2&&isL1);
      li.classList.toggle('open',open);
      var tg=li.firstChild&&li.firstChild.firstChild;
      if(tg&&tg.tagName==='BUTTON')tg.setAttribute('aria-expanded',open?'true':'false');
    });
  });
}

/* 4. 五模式图标记忆图切换 + 自测翻卡 */
[].slice.call(d.querySelectorAll('.mm[data-mm]')).forEach(function(box){
  var tabs=[].slice.call(box.querySelectorAll('.mm-tab'));
  var panels=[].slice.call(box.querySelectorAll('.mm-p'));
  tabs.forEach(function(t){
    t.addEventListener('click',function(){
      var mode=t.getAttribute('data-mm-mode');
      tabs.forEach(function(x){var on=x===t;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on?'true':'false')});
      panels.forEach(function(p){p.hidden=(p.getAttribute('data-mm-p')!==mode)});
    });
  });
  box.addEventListener('click',function(e){
    var qa=e.target.closest('[data-mm-qall]');
    if(qa){
      var cards=[].slice.call(box.querySelectorAll('.mk'));
      var anyClosed=cards.some(function(c){return !c.classList.contains('rev')});
      cards.forEach(function(c){c.classList.toggle('rev',anyClosed);c.setAttribute('aria-expanded',anyClosed?'true':'false')});
      return;
    }
    if(e.target.closest('.mk-go'))return;
    var mk=e.target.closest('.mk');
    if(mk){
      var on=!mk.classList.contains('rev');
      mk.classList.toggle('rev',on);mk.setAttribute('aria-expanded',on?'true':'false');
    }
  });
  box.addEventListener('keydown',function(e){
    if(e.key==='Enter'||e.key===' '){
      var mk=e.target.closest('.mk');
      if(mk&&!e.target.closest('.mk-go')){e.preventDefault();mk.click()}
    }
  });
});
})();

;/* v7.0.0 — 10+1 欧陆改革宗语义标记切换器、垂直两点菜单、移动端顶栏视口防裁切 */
(function(){
  var d=document,de=d.documentElement;
  var LIST=[
    ["pastel","🌸 清雅荧光","柔和底纹 · 默认"],
    ["ink","🖋️ 神学彩墨","纯色字重 · 无底框"],
    ["pill","💊 结构胶囊","圆角描边胶囊"],
    ["editorial","📰 双色底纹","左侧色条 · 编排风"],
    ["pen","✏️ 手账划线","双线/虚线/波浪线"],
    ["typo","🔠 层级缩放","字号与字重梯度"],
    ["morandi","🎨 日系莫兰迪","低饱和沉静底色"],
    ["flash","⚡ 高对比速背","强视觉速记模式"],
    ["rubric","📜 古卷朱批","古典衬线朱砂批注"],
    ["glow","✨ 极简微光","下半行荧光笔触"],
    ["off","🧽 纯净无标","关闭全部语义标记"]
  ];
  var KEYS=LIST.map(function(x){return x[0]});
  var NAMES={};LIST.forEach(function(x){NAMES[x[0]]=x[1]});

  function getMks(){
    var m=de.getAttribute("data-mks");
    return KEYS.indexOf(m)>=0?m:"pastel";
  }
  function setMks(m,say){
    if(KEYS.indexOf(m)<0)m="pastel";
    de.setAttribute("data-mks",m);
    de.classList.toggle("mkoff",m==="off");
    try{localStorage.setItem("bc.mks",m);localStorage.setItem("mk.off",m==="off"?"1":"0");}catch(e){}
    var btns=d.querySelectorAll("[data-mks-set]");
    for(var i=0;i<btns.length;i++)btns[i].setAttribute("aria-checked",btns[i].getAttribute("data-mks-set")===m?"true":"false");
    var mb=d.getElementById("mksbtn");
    if(mb)mb.title="标记体系："+NAMES[m]+"（按 M 切换）";
    if(say)toast("标记体系："+NAMES[m]);
  }
  function toast(msg){
    var t=d.getElementById("v7toast");
    if(!t){
      t=d.createElement("div");t.id="v7toast";
      t.style.cssText="position:fixed;left:50%;bottom:24px;transform:translateX(-50%);z-index:120;padding:8px 16px;border-radius:999px;background:rgba(12,20,46,.92);color:#fff;font:600 13px/1.3 system-ui,sans-serif;box-shadow:0 8px 24px rgba(0,0,0,.35);pointer-events:none;opacity:0;transition:opacity .18s";
      d.body.appendChild(t);
    }
    t.textContent=msg;t.style.opacity="1";
    clearTimeout(t._tm);t._tm=setTimeout(function(){t.style.opacity="0"},1500);
  }

  /* 构建 #mkspop 标记体系切换面板 */
  function ensurePop(){
    var p=d.getElementById("mkspop");
    if(p)return p;
    p=d.createElement("div");p.id="mkspop";p.setAttribute("role","menu");p.setAttribute("aria-label","标记体系切换");p.hidden=true;
    var cur=getMks();
    var h='<div class="mksp-h"><b>🖍️ 标记体系（10+1）</b><button type="button" data-mks-close aria-label="关闭">✕</button></div><div class="mksp-g">';
    LIST.forEach(function(x){
      h+='<button type="button" class="mksp-b" role="menuitemradio" data-mks-set="'+x[0]+'" aria-checked="'+(x[0]===cur?'true':'false')+'"><span>'+x[1]+'</span><small>'+x[2]+'</small></button>';
    });
    h+='</div><div class="mksp-f">快捷键 <b>M</b> 循环切换 · 自动记忆</div>';
    p.innerHTML=h;
    d.body.appendChild(p);
    return p;
  }

  function closePop(){
    var p=d.getElementById("mkspop");if(p)p.hidden=true;
    var b=d.getElementById("mksbtn");if(b)b.setAttribute("aria-expanded","false");
  }

  /* 初始化当前状态 */
  try{
    var saved=localStorage.getItem("bc.mks");
    if(saved&&KEYS.indexOf(saved)>=0)setMks(saved,false);
    else setMks(de.classList.contains("mkoff")?"off":"pastel",false);
  }catch(e){setMks("pastel",false)}

  d.addEventListener("click",function(e){
    var mb=e.target.closest&&e.target.closest("#mksbtn");
    if(mb){
      e.stopPropagation();
      var p=ensurePop();
      var open=p.hidden;
      p.hidden=!open;
      mb.setAttribute("aria-expanded",open?"true":"false");
      return;
    }
    var item=e.target.closest&&e.target.closest("[data-mks-set]");
    if(item){
      e.stopPropagation();
      setMks(item.getAttribute("data-mks-set"),true);
      closePop();
      return;
    }
    if(e.target.closest&&e.target.closest("[data-mks-close]")){closePop();return}
    var p=d.getElementById("mkspop");
    if(p&&!p.hidden&&!p.contains(e.target))closePop();
  });

  /* 快捷键 M 循环切换标记体系（输入框内避让） */
  d.addEventListener("keydown",function(e){
    if(e.ctrlKey||e.metaKey||e.altKey)return;
    var tag=(e.target&&e.target.tagName)||"";
    if(tag==="INPUT"||tag==="TEXTAREA"||tag==="SELECT"||(e.target&&e.target.isContentEditable))return;
    if(e.key==="m"||e.key==="M"){
      e.preventDefault();
      var idx=(KEYS.indexOf(getMks())+1)%KEYS.length;
      setMks(KEYS[idx],true);
    }else if(e.key==="Escape"){
      closePop();
    }
  });

  /* 顶部导航下拉在手机窄屏下视口居中/防裁切 */
  d.addEventListener("click",function(e){
    var btn=e.target.closest&&e.target.closest("header.top .ngb");
    if(!btn)return;
    setTimeout(function(){
      var ng=btn.closest(".ng"),dd=ng&&ng.querySelector(".ndd");
      if(!ng||!dd||!ng.classList.contains("open"))return;
      var r=btn.getBoundingClientRect(),dw=Math.min(dd.offsetWidth||280,innerWidth-16);
      var left=Math.max(8,Math.min(r.left,innerWidth-dw-8));
      dd.style.left=left+"px";
      dd.style.top=(r.bottom+6)+"px";
    },0);
  });

  /* Netlify 徽标避让：按域名预先定位，并在宿主注入徽标时同步。 */
  (function(){
    function mark(){de.classList.add("on-netlify")}
    if(/(^|\.)netlify\.app$/i.test(location.hostname))mark();
    if(d.getElementById("nl-badge-frame"))mark();
    else if(!de.classList.contains("on-netlify") && window.MutationObserver){
      var ob=new MutationObserver(function(){
        if(d.getElementById("nl-badge-frame")){mark();ob.disconnect();}
      });
      if(d.body)ob.observe(d.body,{childList:true});
      setTimeout(function(){ob.disconnect()},15000);
    }
  })();
})();
