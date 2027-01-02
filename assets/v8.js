/* v8.0.0：统一右上角设置面板（16 主题 · 12+1 标记体系 × 12 标记配色 · 6 圣经来源 · 阅读辅助） */
(function(){
  var d=document,de=d.documentElement,W=window,ls;
  try{ls=localStorage}catch(e){ls={getItem:function(){return null},setItem:function(){},removeItem:function(){}}}

  var THEMES=[
    {k:"dawn",   n:"晨曦米白", m:"light", bg:"#f7f1e6", tx:"#2c3140", bd:"#d8be8a", ac:"#b98314"},
    {k:"parch",  n:"羊皮纸",   m:"light", bg:"#f3e9d2", tx:"#2f2618", bd:"#cbb07c", ac:"#9e6918"},
    {k:"ivory",  n:"雅致象牙", m:"light", bg:"#faf8f3", tx:"#242933", bd:"#d8ceb8", ac:"#8f6d2e"},
    {k:"celadon",n:"青瓷淡绿", m:"light", bg:"#eef6f1", tx:"#1e332b", bd:"#a6d2be", ac:"#1f7a5c"},
    {k:"mist",   n:"海雾浅蓝", m:"light", bg:"#eef4fa", tx:"#1d2f45", bd:"#acc8e5", ac:"#2466a8"},
    {k:"sakura", n:"樱粉轻纱", m:"light", bg:"#fbf1f4", tx:"#38222b", bd:"#e5b5c6", ac:"#b5476e"},
    {k:"sand",   n:"暖沙杏黄", m:"light", bg:"#f9f0e1", tx:"#36291a", bd:"#e0bd88", ac:"#b86b1a"},
    {k:"lilac",  n:"丁香浅紫", m:"light", bg:"#f4f0fa", tx:"#2c223f", bd:"#c8b6e6", ac:"#754db5"},
    {k:"bamboo", n:"竹影素笺", m:"light", bg:"#f2f5ec", tx:"#26321f", bd:"#bdd1a5", ac:"#4d7a2d"},
    {k:"silver", n:"雪松银灰", m:"light", bg:"#f1f3f6", tx:"#232a35", bd:"#bcc8d6", ac:"#4a6482"},
    {k:"night",  n:"深邃夜空", m:"dark",  bg:"#070d22", tx:"#e8ecf6", bd:"#304578", ac:"#d4af37"},
    {k:"jade",   n:"静谧森林", m:"dark",  bg:"#03201e", tx:"#e2f2ee", bd:"#1b6058", ac:"#5ed6aa"},
    {k:"ocean",  n:"深海幽蓝", m:"dark",  bg:"#04182b", tx:"#e2eef8", bd:"#1d5480", ac:"#58b6ff"},
    {k:"grape",  n:"暗夜葡萄", m:"dark",  bg:"#140a26", tx:"#ece5f8", bd:"#4f2e82", ac:"#c7a0ff"},
    {k:"obsidian",n:"墨玉青石",m:"dark",  bg:"#0e1418", tx:"#e4edf0", bd:"#2b5359", ac:"#5ec4c6"},
    {k:"walnut", n:"胡桃暖棕", m:"dark",  bg:"#1c140f", tx:"#f2e8dc", bd:"#6b482c", ac:"#e0a458"}
  ];
  var THEME_MAP={};THEMES.forEach(function(t){THEME_MAP[t.k]=t});

  var MKS=[
    {k:"pastel", n:"🌸 清雅荧光"},
    {k:"ink",    n:"🖋️ 神学彩墨"},
    {k:"pill",   n:"💊 结构胶囊"},
    {k:"dual",   n:"📰 双色底纹"},
    {k:"pen",    n:"✏️ 手账划线"},
    {k:"scale",  n:"🔠 层级缩放"},
    {k:"morandi",n:"🎨 日系莫兰迪"},
    {k:"flash",  n:"⚡ 高对比速背"},
    {k:"rubric", n:"📜 古卷朱批"},
    {k:"glow",   n:"✨ 极简微光"},
    {k:"dline",  n:"📏 逻辑双线"},
    {k:"pulpit", n:"🏛️ 讲台大纲"},
    {k:"off",    n:"🧽 纯净无标"}
  ];

  var MKP=[
    {k:"reformed", n:"经典改革宗", c:["#b98314","#125296","#0e6b5e","#9e2444"], bg:"rgba(185,131,20,.11)", bd:"rgba(185,131,20,.4)"},
    {k:"warm",     n:"暖阳书卷",   c:["#d97706","#9a3412","#65a30d","#be123c"], bg:"rgba(217,119,6,.11)",  bd:"rgba(217,119,6,.4)"},
    {k:"forest",   n:"清新森系",   c:["#15803d","#0f766e","#4d7c0f","#b45309"], bg:"rgba(21,128,61,.11)",  bd:"rgba(21,128,61,.4)"},
    {k:"jewel",    n:"宝石典雅",   c:["#c2410c","#1d4ed8","#047857","#7e22ce"], bg:"rgba(29,78,216,.1)",   bd:"rgba(29,78,216,.38)"},
    {k:"morandi",  n:"莫兰迪柔雾", c:["#8c7151","#53738f","#538075","#96616a"], bg:"rgba(140,113,81,.11)", bd:"rgba(140,113,81,.38)"},
    {k:"ocean",    n:"海洋微风",   c:["#0284c7","#2563eb","#0d9488","#4f46e5"], bg:"rgba(2,132,199,.11)",  bd:"rgba(2,132,199,.38)"},
    {k:"lavender", n:"薰衣草紫",   c:["#7c3aed","#4f46e5","#0d9488","#db2777"], bg:"rgba(124,58,237,.1)",  bd:"rgba(124,58,237,.38)"},
    {k:"autumn",   n:"秋叶琥珀",   c:["#b45309","#c2410c","#4d7c0f","#b91c1c"], bg:"rgba(180,83,9,.11)",   bd:"rgba(180,83,9,.38)"},
    {k:"inkmono",  n:"极简雅墨",   c:["#1f2937","#4b5563","#64748b","#991b1b"], bg:"rgba(75,85,99,.1)",    bd:"rgba(75,85,99,.35)"},
    {k:"cinnabar", n:"复古朱砂",   c:["#b91c1c","#92400e","#0f766e","#6b21a8"], bg:"rgba(185,28,28,.1)",   bd:"rgba(185,28,28,.38)"},
    {k:"neon",     n:"高对比霓虹", c:["#ca8a04","#0284c7","#059669","#e11d48"], bg:"rgba(234,179,8,.14)",  bd:"rgba(202,138,4,.45)"},
    {k:"porcelain",n:"青花瓷韵",   c:["#1e40af","#0369a1","#0f766e","#4338ca"], bg:"rgba(30,64,175,.1)",   bd:"rgba(30,64,175,.38)"}
  ];

  var BSRCS=[
    {k:"local-rcuv", n:"本地离线 · 和合本修订版 2010 (RCUV)", s:"默认 · 零延迟 · 断网可用"},
    {k:"fhl-rcuv",   n:"信望爱在线 · 和合本修订版 2010 (FHL)", s:"在线实时 · 失败自动回退离线 RCUV"},
    {k:"fhl-unv",    n:"信望爱在线 · 和合本 (FHL CUV)",       s:"在线实时 · 失败自动回退离线 RCUV"},
    {k:"bolls-cuvs", n:"Bolls 在线 · 和合本神版 (CUVS)",      s:"在线实时 · 失败自动回退离线 RCUV"},
    {k:"bolls-cnvs", n:"Bolls 在线 · 中文新译本 (CNVS)",      s:"在线实时 · 失败自动回退离线 RCUV"},
    {k:"bolls-esv",  n:"Bolls 在线 · ESV 英文对照",           s:"在线英文 · 失败自动回退离线 RCUV"}
  ];

  function getTheme(){var t=de.getAttribute("data-theme")||ls.getItem("ui.theme")||"dawn";return THEME_MAP[t]?t:"dawn"}
  function setTheme(k){
    var t=THEME_MAP[k]||THEME_MAP.dawn;
    de.classList.add("thx");
    de.setAttribute("data-theme",t.k);
    de.setAttribute("data-mode",t.m);
    ls.setItem("ui.theme",t.k);
    var mc=d.querySelector('meta[name="theme-color"]');if(mc)mc.setAttribute("content",t.bg);
    d.dispatchEvent(new CustomEvent("themechange",{detail:t.k}));
    syncUI();
    clearTimeout(setTheme._t);
    setTheme._t=setTimeout(function(){de.classList.remove("thx")},450);
  }

  function getMks(){return de.getAttribute("data-mks")||ls.getItem("bc.mks")||"pastel"}
  function setMks(k){
    if(!MKS.some(function(x){return x.k===k}))k="pastel";
    de.setAttribute("data-mks",k);
    if(k==="off"){de.classList.add("mkoff");ls.setItem("mk.off","1")}
    else{de.classList.remove("mkoff");ls.setItem("mk.off","0")}
    ls.setItem("bc.mks",k);
    syncUI();
  }

  function getMkp(){return de.getAttribute("data-mkp")||ls.getItem("bc.mkp")||"reformed"}
  function setMkp(k){
    if(!MKP.some(function(x){return x.k===k}))k="reformed";
    de.setAttribute("data-mkp",k);
    ls.setItem("bc.mkp",k);
    syncUI();
  }

  function getBsrc(){return ls.getItem("ui.bsrc")||"local-rcuv"}
  function setBsrc(k){
    if(!BSRCS.some(function(x){return x.k===k}))k="local-rcuv";
    ls.setItem("ui.bsrc",k);
    W.__BC_BSRC=k;
    syncUI();
  }
  W.__BC_BSRC=getBsrc();
  W.__BC_BSRCS=BSRCS;

  function setAttr(attr,key,val){de.setAttribute(attr,val);ls.setItem(key,val);syncUI()}
  function toggleFocus(){
    var on=de.classList.toggle("focus-mode");
    ls.setItem("ui.focus",on?"1":"0");
    syncUI();
  }
  function setAllNotes(open){
    if(W.__lzFill)W.__lzFill();
    [].forEach.call(d.querySelectorAll("main details.secd, main details.rfx"),function(el){el.open=open});
  }
  function resetAll(){
    ["ui.theme","bc.mks","bc.mkp","mk.off","ui.bsrc","ui.fs","ui.lh","ui.ls","ui.focus"].forEach(function(k){ls.removeItem(k)});
    de.removeAttribute("data-fs");de.removeAttribute("data-lh");de.removeAttribute("data-ls");
    de.classList.remove("focus-mode");
    setTheme("dawn");setMks("pastel");setMkp("reformed");setBsrc("local-rcuv");
  }

  // 构建 #cfgPanel
  var panel=null,curTab="th";
  function buildPanel(){
    if(panel)return panel;
    panel=d.createElement("div");
    panel.id="cfgPanel";
    panel.setAttribute("role","dialog");
    panel.setAttribute("aria-label","外观与阅读设置");
    panel.hidden=true;

    var lightHtml=THEMES.filter(function(t){return t.m==="light"}).map(function(t){
      return '<button type="button" class="cfg-th" role="menuitemradio" data-v8-th="'+t.k+'" style="--th-bg:'+t.bg+';--th-tx:'+t.tx+';--th-bd:'+t.bd+';--th-ac:'+t.ac+'"><span class="sw"></span><span>'+t.n+'</span></button>';
    }).join("");
    var darkHtml=THEMES.filter(function(t){return t.m==="dark"}).map(function(t){
      return '<button type="button" class="cfg-th" role="menuitemradio" data-v8-th="'+t.k+'" style="--th-bg:'+t.bg+';--th-tx:'+t.tx+';--th-bd:'+t.bd+';--th-ac:'+t.ac+'"><span class="sw"></span><span>'+t.n+'</span></button>';
    }).join("");

    var mksHtml=MKS.map(function(m){
      return '<button type="button" class="cfg-chip" role="menuitemradio" data-v8-mks="'+m.k+'">'+m.n+'</button>';
    }).join("");
    var mkpHtml=MKP.map(function(p){
      var dots=p.c.map(function(hex){return '<i style="background:'+hex+'"></i>'}).join("");
      return '<button type="button" class="cfg-mkp" role="menuitemradio" data-v8-mkp="'+p.k+'" style="--p-bg:'+p.bg+';--p-bd:'+p.bd+'"><span>'+p.n+'</span><span class="cfg-dots">'+dots+'</span></button>';
    }).join("");

    var bsrcHtml=BSRCS.map(function(b){
      return '<button type="button" class="cfg-src-btn" role="menuitemradio" data-v8-bsrc="'+b.k+'"><span>'+b.n+'<br><small>'+b.s+'</small></span></button>';
    }).join("");

    panel.innerHTML=
      '<div class="cfg-hd"><b>🎨 外观、标记与阅读设置</b><button type="button" class="cfg-x" data-cfg-close aria-label="关闭设置">✕</button></div>'+
      '<div class="cfg-tabs" role="tablist">'+
        '<button type="button" class="cfg-tab" role="tab" data-cfg-tab="th" aria-selected="true">🎨 主题 (16)</button>'+
        '<button type="button" class="cfg-tab" role="tab" data-cfg-tab="mk" aria-selected="false">🖍️ 标记 (12×12)</button>'+
        '<button type="button" class="cfg-tab" role="tab" data-cfg-tab="rd" aria-selected="false">📖 阅读 &amp; 经文</button>'+
      '</div>'+
      '<div class="cfg-body">'+
        '<div class="cfg-pane" data-cfg-pane="th">'+
          '<div class="cfg-sec"><p class="cfg-lbl">☀️ 浅色高级系（10 套 · 默认晨曦米白）</p><div class="cfg-th-grid">'+lightHtml+'</div></div>'+
          '<div class="cfg-sec"><p class="cfg-lbl">🌙 深色沉浸系（6 套）</p><div class="cfg-th-grid">'+darkHtml+'</div></div>'+
        '</div>'+
        '<div class="cfg-pane" data-cfg-pane="mk" hidden>'+
          '<div class="cfg-sec"><p class="cfg-lbl">🖍️ 标记体系（12 套 + 纯净无标）<small>按 M 键循环切换</small></p><div class="cfg-mks-grid">'+mksHtml+'</div></div>'+
          '<div class="cfg-sec"><p class="cfg-lbl">🎨 标记配色（12 套 · 144 种组合）</p><div class="cfg-mkp-grid">'+mkpHtml+'</div></div>'+
        '</div>'+
        '<div class="cfg-pane" data-cfg-pane="rd" hidden>'+
          '<div class="cfg-sec"><p class="cfg-lbl">📖 圣经经文来源（6 源可切 · 断网自动回退本地 RCUV）</p><div class="cfg-bsrc">'+bsrcHtml+'</div></div>'+
          '<div class="cfg-sec"><p class="cfg-lbl">🔤 字号大小</p><div class="cfg-seg" data-v8-group="fs">'+
            '<button type="button" data-v8-fs="sm">小</button><button type="button" data-v8-fs="md">标准</button><button type="button" data-v8-fs="lg">舒适</button><button type="button" data-v8-fs="xl">大</button><button type="button" data-v8-fs="xxl">特大</button>'+
          '</div></div>'+
          '<div class="cfg-sec"><p class="cfg-lbl">↕️ 行距</p><div class="cfg-seg" data-v8-group="lh">'+
            '<button type="button" data-v8-lh="tight">紧凑</button><button type="button" data-v8-lh="norm">标准</button><button type="button" data-v8-lh="loose">舒朗</button>'+
          '</div></div>'+
          '<div class="cfg-sec"><p class="cfg-lbl">↔️ 字距</p><div class="cfg-seg" data-v8-group="ls">'+
            '<button type="button" data-v8-ls="norm">标准</button><button type="button" data-v8-ls="mid">适中</button><button type="button" data-v8-ls="wide">宽松</button>'+
          '</div></div>'+
          '<div class="cfg-sec"><p class="cfg-lbl">🧭 阅读辅助</p><div class="cfg-row">'+
            '<button type="button" class="cfg-act" data-v8-focus>🎯 阅读聚焦：关</button>'+
            '<button type="button" class="cfg-act" data-v8-notes="open">📂 展开本页辅助区</button>'+
            '<button type="button" class="cfg-act" data-v8-notes="close">📁 折叠本页辅助区</button>'+
            '<button type="button" class="cfg-act" data-kb-open>⌨ 快捷键说明 (?)</button>'+
            '<button type="button" class="cfg-act" data-v8-reset>↺ 恢复默认设置</button>'+
          '</div></div>'+
        '</div>'+
      '</div>';

    d.body.appendChild(panel);
    panel.addEventListener("click",function(e){
      var t=e.target.closest("[data-cfg-tab]");
      if(t){switchTab(t.getAttribute("data-cfg-tab"));return}
      if(e.target.closest("[data-cfg-close]")){closePanel();return}
      var th=e.target.closest("[data-v8-th]");if(th){setTheme(th.getAttribute("data-v8-th"));return}
      var mk=e.target.closest("[data-v8-mks]");if(mk){setMks(mk.getAttribute("data-v8-mks"));return}
      var mp=e.target.closest("[data-v8-mkp]");if(mp){setMkp(mp.getAttribute("data-v8-mkp"));return}
      var bs=e.target.closest("[data-v8-bsrc]");if(bs){setBsrc(bs.getAttribute("data-v8-bsrc"));return}
      var fs=e.target.closest("[data-v8-fs]");if(fs){setAttr("data-fs","ui.fs",fs.getAttribute("data-v8-fs"));return}
      var lh=e.target.closest("[data-v8-lh]");if(lh){setAttr("data-lh","ui.lh",lh.getAttribute("data-v8-lh"));return}
      var lsv=e.target.closest("[data-v8-ls]");if(lsv){setAttr("data-ls","ui.ls",lsv.getAttribute("data-v8-ls"));return}
      if(e.target.closest("[data-v8-focus]")){toggleFocus();return}
      var nt=e.target.closest("[data-v8-notes]");if(nt){setAllNotes(nt.getAttribute("data-v8-notes")==="open");return}
      if(e.target.closest("[data-v8-reset]")){resetAll();return}
    });
    syncUI();
    return panel;
  }

  function switchTab(tab){
    curTab=tab;
    if(!panel)return;
    [].forEach.call(panel.querySelectorAll("[data-cfg-tab]"),function(b){b.setAttribute("aria-selected",String(b.getAttribute("data-cfg-tab")===tab))});
    [].forEach.call(panel.querySelectorAll("[data-cfg-pane]"),function(p){p.hidden=(p.getAttribute("data-cfg-pane")!==tab)});
  }

  function syncUI(){
    if(!panel)return;
    var th=getTheme(),mk=getMks(),mp=getMkp(),bs=getBsrc();
    var fs=de.getAttribute("data-fs")||"md",lh=de.getAttribute("data-lh")||"norm",lsv=de.getAttribute("data-ls")||"norm";
    var foc=de.classList.contains("focus-mode");
    [].forEach.call(panel.querySelectorAll("[data-v8-th]"),function(b){b.setAttribute("aria-checked",String(b.getAttribute("data-v8-th")===th))});
    [].forEach.call(panel.querySelectorAll("[data-v8-mks]"),function(b){b.setAttribute("aria-checked",String(b.getAttribute("data-v8-mks")===mk))});
    [].forEach.call(panel.querySelectorAll("[data-v8-mkp]"),function(b){b.setAttribute("aria-checked",String(b.getAttribute("data-v8-mkp")===mp))});
    [].forEach.call(panel.querySelectorAll("[data-v8-bsrc]"),function(b){b.setAttribute("aria-checked",String(b.getAttribute("data-v8-bsrc")===bs))});
    [].forEach.call(panel.querySelectorAll("[data-v8-fs]"),function(b){b.setAttribute("aria-pressed",String(b.getAttribute("data-v8-fs")===fs))});
    [].forEach.call(panel.querySelectorAll("[data-v8-lh]"),function(b){b.setAttribute("aria-pressed",String(b.getAttribute("data-v8-lh")===lh))});
    [].forEach.call(panel.querySelectorAll("[data-v8-ls]"),function(b){b.setAttribute("aria-pressed",String(b.getAttribute("data-v8-ls")===lsv))});
    var fb=panel.querySelector("[data-v8-focus]");if(fb)fb.textContent=foc?"🎯 阅读聚焦：开":"🎯 阅读聚焦：关";
  }

  function openPanel(tab){
    var p=buildPanel();
    if(tab)switchTab(tab);
    p.hidden=false;
    var btn=d.getElementById("cfgBtn");if(btn)btn.setAttribute("aria-expanded","true");
    syncUI();
  }
  function closePanel(){
    if(panel)panel.hidden=true;
    var btn=d.getElementById("cfgBtn");if(btn)btn.setAttribute("aria-expanded","false");
  }

  d.addEventListener("click",function(e){
    var btn=e.target.closest&&e.target.closest("#cfgBtn,[data-cfg-open]");
    if(btn){
      e.stopPropagation();
      var thm=d.getElementById("thm");if(thm)thm.classList.remove("open");
      if(panel&&!panel.hidden)closePanel();else openPanel();
      return;
    }
    if(panel&&!panel.hidden&&!panel.contains(e.target))closePanel();
  });

  // 快捷键 M 循环切换 12+1 标记体系，Esc 关闭面板
  d.addEventListener("keydown",function(e){
    if(e.key==="Escape"&&panel&&!panel.hidden){closePanel();return}
    if(e.ctrlKey||e.metaKey||e.altKey)return;
    var tag=(e.target&&e.target.tagName)||"";
    if(tag==="INPUT"||tag==="TEXTAREA"||tag==="SELECT"||(e.target&&e.target.isContentEditable))return;
    if(e.key==="m"||e.key==="M"){
      e.preventDefault();
      var ks=MKS.map(function(x){return x.k});
      setMks(ks[(ks.indexOf(getMks())+1)%ks.length]);
    }
  });

  // 确保首次加载未保存主题时强制浅色 dawn
  if(!de.getAttribute("data-theme"))setTheme(getTheme());
  W.BC8={setTheme:setTheme,setMks:setMks,setMkp:setMkp,setBsrc:setBsrc,openPanel:openPanel,closePanel:closePanel,switchTab:switchTab,THEMES:THEMES,MKS:MKS,MKP:MKP,BSRCS:BSRCS};
})();
