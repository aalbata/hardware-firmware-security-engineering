"use strict";
const find=document.getElementById("find");
const quick=document.getElementById("query");
const normalize=value=>value.toLowerCase().trim().replace(/[-\s]+/g," ");
const catalog=Array.from(document.querySelectorAll("[data-chapter]"),chapter=>({
  chapter, number:Number(chapter.id.slice(2)), fields:normalize(chapter.dataset.chapter),
  labs:Array.from(chapter.querySelectorAll("[data-index]"),lab=>({
    lab, number:Number(lab.querySelector(".lab span").textContent), fields:normalize(lab.dataset.index)
  }))
}));
function search(){
  const term=normalize(find.value);
  const numbered=term.match(/^(lab(?:oratory)?|ch(?:apter)?)?\.?\s*0*(\d+)$/);
  const byChapter=numbered&&numbered[1]?.startsWith("ch");
  const words=term.split(" ");
  let n=0,k=0;
  for(const {chapter,number,fields,labs} of catalog){
    let count=0;
    for(const entry of labs){
      const show=numbered ? (byChapter?number:entry.number)===Number(numbered[2])
        : words.every(w=>fields.includes(w)||entry.fields.includes(w));
      entry.lab.hidden=!show;
      if(show) count++;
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

function filter(value) {
  find.value=quick.value=value;
  search();
}
find.oninput=()=>filter(find.value);
document.getElementById("reset").onclick=()=>{filter("");find.focus();};
document.getElementById("quick").hidden=false;
document.getElementById("quick").onsubmit=e=>{
  e.preventDefault();
  filter(quick.value.trim());
  const target=document.getElementById("course");
  location.hash="course";
  target.focus({preventScroll:true});
  target.querySelector('.finder').scrollIntoView();
};
for(const a of document.querySelectorAll('#routes .paths a, a[href="#course"]')) a.onclick=()=>filter("");
function restoreTarget(){
  if(/^#ch\d+$/.test(location.hash))filter("");
}
window.addEventListener("hashchange",restoreTarget);
function bookmark(){
  const link=document.getElementById("return");
  link.hidden=true;
  try{
    const saved=JSON.parse(localStorage.getItem("hfse-page"));
    if(!saved||!/^s[1-9]\d*$/.test(saved.id)||Number(saved.id.slice(1))>Number(link.dataset.pages))return;
    link.href="textbook/book.html#"+saved.id;
    link.textContent="Return to page "+saved.folio+" · "+saved.title;
    link.hidden=false;
  }catch{}
}
window.addEventListener("pageshow",()=>{bookmark();search();restoreTarget();});
window.addEventListener("storage",bookmark);
bookmark();
search();
