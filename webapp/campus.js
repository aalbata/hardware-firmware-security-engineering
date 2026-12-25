"use strict";
const find=document.getElementById("find"), theme=document.getElementById("theme");
function renderTheme(dark){
  document.documentElement.classList.toggle("dark",dark);
  theme.setAttribute("aria-label","Dark mode");theme.setAttribute("aria-pressed",String(dark));
  theme.textContent=dark?"Dark mode on":"Dark mode";
}
let dark=matchMedia("(prefers-color-scheme:dark)").matches;
try{dark=JSON.parse(localStorage.getItem("logger-dark"))??dark;}catch{}
renderTheme(dark);
theme.onclick=()=>{dark=!dark;renderTheme(dark);try{localStorage.setItem("logger-dark",JSON.stringify(dark));}catch{}};
function search(){
  const term=find.value.toLowerCase().trim();
  let n=0,k=0;
  for(const chapter of document.querySelectorAll("[data-chapter]")){
    const whole=chapter.dataset.chapter.toLowerCase().includes(term);
    let count=0;
    for(const lab of chapter.querySelectorAll("[data-index]")){
      lab.hidden=!whole&&!lab.dataset.index.toLowerCase().includes(term);
      if(!lab.hidden)count++;
    }
    chapter.hidden=!count;
    k+=count;
    if(count)n++;
  }
  document.getElementById("none").hidden=k!==0;
  document.getElementById("total").value=n+(n===1?" chapter":" chapters")+" · "+k+(k===1?" laboratory":" laboratories");
}
if(location.protocol==="file:"){
  for(const link of document.querySelectorAll('a[download][href$=".pdf"]')) {
    link.removeAttribute("download");
    link.removeAttribute("aria-label");
    if(link.closest(".files"))link.textContent="Open "+link.textContent.replace("Textbook","textbook").replace("Workbook","workbook");
    else if(link.getAttribute("href")==="textbook/design-workbook.pdf")link.textContent="open the 32-page student workbook (PDF)";
  }
  document.querySelector('a[href="CITATION.cff"]').textContent="Citation file";
}
find.oninput=search;
document.getElementById("reset").onclick=()=>{find.value="";search();find.focus();};
for(const a of document.querySelectorAll('#routes .paths a')) a.onclick=()=>{find.value="";search();};
search();
