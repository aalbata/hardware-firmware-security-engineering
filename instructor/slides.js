"use strict";
const slides=Array.from(document.querySelectorAll(".slide"));
const week=document.getElementById("week");
const at=id=>document.getElementById(id);
let position=0;
function render(){
  position=Math.max(0,slides.findIndex(s=>s.id===location.hash.slice(1)));
  const active=slides[position];
  slides.forEach(s=>{s.hidden=s!==active;s.querySelector("details").open=false;});
  week.value=active.dataset.week;
  at("position").textContent="Slide "+(1+position%5)+" of 5";
  at("prev").disabled=position===0;
  at("next").disabled=position===slides.length-1;
  document.title=active.querySelector("h2").textContent+" | Week "+week.value;
  window.scrollTo(0,0);
}
function move(i){
  if(slides[i])location.hash=slides[i].id;
}
week.onchange=()=>move((Number(week.value)-1)*5);
at("prev").onclick=()=>move(position-1);
at("next").onclick=()=>move(position+1);
at("print").onclick=()=>window.print();
window.addEventListener("beforeprint",()=>slides.forEach(s=>s.hidden=s.dataset.week!==week.value));
window.addEventListener("afterprint",render);
window.addEventListener("keydown",e=>{
  if(e.altKey||e.ctrlKey||e.metaKey||e.target.tagName==="SELECT")return;
  if(e.key==="ArrowRight"||e.key==="ArrowLeft"){e.preventDefault();move(position+(e.key==="ArrowRight"?1:-1));}
});
window.addEventListener("hashchange",render);
render();
