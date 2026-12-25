"use strict";
(() => {
  const el=id=>document.getElementById(id);
  el("volume-controls").hidden=false;
  el("jump").onchange=()=>location.hash=el("jump").value;
  function current(){
    let active=el("begin");
    for(const s of document.querySelectorAll("main section")){
      if(s.getBoundingClientRect().top>innerHeight*.35)break;
      active=s;
    }
    return active;
  }
  function apply(size,spacing){
    const s=current(),y=s.getBoundingClientRect().top;
    document.querySelector("main").style.setProperty("--scale",size);
    document.body.classList.toggle("extra",spacing);
    el("space").setAttribute("aria-pressed",String(spacing));
    el("minus").disabled=size<=.9;el("plus").disabled=size>=2;
    window.scrollBy(0,s.getBoundingClientRect().top-y);
  }
  let size=1,spacing=false;
  el("minus").onclick=()=>apply(size=Math.max(.9,Math.round((size-.1)*10)/10),spacing);
  el("plus").onclick=()=>apply(size=Math.min(2,Math.round((size+.1)*10)/10),spacing);
  el("space").onclick=()=>apply(size,spacing=!spacing);
  el("voice").hidden=!("speechSynthesis" in window);
  el("voice").onclick=()=>{
    if(speechSynthesis.speaking){speechSynthesis.cancel();el("voice").textContent="Read section";return}
    const speech=new SpeechSynthesisUtterance(current().innerText);speech.lang="en";
    speech.onend=speech.onerror=()=>el("voice").textContent="Read section";
    el("voice").textContent="Stop";speechSynthesis.speak(speech)
  };
  let anchor=null,oldWidth=document.documentElement.clientWidth;
  function remember(){
    const s=current();
    const rect=s.getBoundingClientRect();
    anchor={s,progress:(el("volume-controls").offsetHeight+16-rect.top)/rect.height};
    if(el("jump")!==document.activeElement)el("jump").value=s.id;
  }
  function adjust(){
    if(oldWidth!==document.documentElement.clientWidth&&anchor&&scrollY>0){
      const rect=anchor.s.getBoundingClientRect();
      window.scrollBy(0,rect.top+anchor.progress*rect.height-el("volume-controls").offsetHeight-16);
    }
    oldWidth=document.documentElement.clientWidth;
    remember();
  }
  window.addEventListener("resize",adjust);
  window.addEventListener("scroll",adjust,{passive:true});
  window.addEventListener("pageshow",remember);
  window.addEventListener("pagehide",()=>window.speechSynthesis?.cancel());
})();
