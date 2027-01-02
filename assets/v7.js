/* v7->v8 精简保留：移动端顶部下拉定位 + Netlify 徽标避让 */
(function(){
  var d=document,de=d.documentElement;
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
