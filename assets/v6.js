/* v6.0 顶部参照 whole-bible-study 的分组下拉导航 + 目录层级按钮 + 5模式图标记忆图 */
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
