/* v7.0.0 — 10+1 欧陆改革宗语义标记切换器、垂直两点菜单、移动端顶栏视口防裁切 */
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
