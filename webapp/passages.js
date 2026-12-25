"use strict";
(() => {
  const reader=document.querySelector("main");
  const library=document.getElementById("passages");
  const key=reader.id==="reading"?"hfse-quotes-core":"hfse-quotes-extension";
  const tag="p,li,td,figcaption,blockquote";
  const create=(type,words)=>{const el=document.createElement(type);el.textContent=words;return el};
  const dialog=create("dialog","");
  dialog.setAttribute("aria-label","Highlighted passages");
  const close=create("button","Close"),list=create("ol","");
  close.onclick=()=>dialog.close();
  dialog.append(close,create("h2","Highlighted passages"),create("p","Select text inside a paragraph or table cell, then choose Highlight selection or press Alt + H. Highlights stay in this browser."),list);
  dialog.style.cssText="width:min(92vw,42rem);max-height:80vh;overflow:auto;overflow-wrap:anywhere;box-sizing:border-box";
  const action=create("button","Highlight selection");
  action.id="highlight-selection";action.hidden=true;
  action.style.cssText="position:fixed;inset:auto 5vw 1.5rem auto;z-index:100;background:#075e54;color:white;border:2px solid white;border-radius:.5rem;padding:.8rem;font:600 1rem system-ui";
  const status=create("div","");status.setAttribute("role","status");
  status.style.cssText="position:fixed;bottom:1rem;left:5vw;max-width:88vw;z-index:101;background:#163c36;color:white;border-radius:.4rem";
  document.body.append(dialog,action,status);
  let entries=[],selection,timer;
  function message(text){
    status.textContent=text;status.style.padding=".6rem";
    clearTimeout(timer);timer=setTimeout(()=>{status.textContent="";status.style.padding="0"},3200);
  }
  const pageOf=id=>document.getElementById(id);
  function paragraph(entry){
    const page=pageOf(entry.id);
    if(!page||!reader.contains(page)||!page.matches("section"))return;
    const node=page.querySelectorAll(tag)[entry.index];
    if(node&&node.textContent.slice(entry.start,entry.start+entry.quote.length)===entry.quote)return node;
  }
  function paint(){
    for(const mark of reader.querySelectorAll("mark.quote")){
      const host=mark.parentNode;mark.replaceWith(document.createTextNode(mark.textContent));host.normalize();
    }
    for(const entry of entries){
      const node=paragraph(entry);if(!node)continue;
      const walker=document.createTreeWalker(node,NodeFilter.SHOW_TEXT);
      let child,pos=0,parts=[];
      while((child=walker.nextNode())){
        const a=Math.max(0,entry.start-pos),b=Math.min(child.length,entry.start+entry.quote.length-pos);
        if(a<b)parts.push([child,a,b]);pos+=child.length;
      }
      for(const [text,a,b] of parts){
        const r=document.createRange();r.setStart(text,a);r.setEnd(text,b);
        const mark=create("mark","");mark.className="quote";mark.style.cssText="color:#172819;background:#ffe194";
        r.surroundContents(mark);
      }
    }
    library.textContent=entries.length?"Passages ("+entries.length+")":"Passages";
  }
  function load(){
    try{
      const raw=JSON.parse(localStorage.getItem(key));
      entries=Array.isArray(raw)?raw.filter(e=>typeof e?.quote==="string"&&typeof e.id==="string"&&Number.isInteger(e.start)&&e.start>=0&&Number.isInteger(e.index)&&paragraph(e)):[];
    }catch{entries=[]}
    paint();
  }
  function save(next){
    try{localStorage.setItem(key,JSON.stringify(next));entries=next;paint();return true}
    catch{message("Storage unavailable. Copy your selection before leaving.");return false}
  }
  function show(){
    list.replaceChildren();
    if(!entries.length)list.append(create("li","No passages saved yet."));
    for(const e of entries){
      const item=create("li",""),open=create("button","Go to text"),remove=create("button","Remove");
      item.append(create("strong",pageOf(e.id).querySelector("h1,h2")?.textContent||"Reading"),create("p",e.quote),open," ",remove);
      item.style.marginBottom="1.2rem";
      open.onclick=()=>{
        dialog.close();const node=paragraph(e);
        if(node){node.closest("details")?.setAttribute("open","");node.tabIndex=-1;node.focus({preventScroll:true});node.scrollIntoView({block:"center"})}
      };
      remove.onclick=()=>{if(save(entries.filter(x=>x!==e)))show()};
      list.append(item);
    }
    if(!dialog.open)dialog.showModal();
    close.focus();
  }
  library.onclick=()=>{library.closest("dialog")?.close();show()};
  document.addEventListener("selectionchange",()=>{
    if(document.activeElement===action)return;
    const s=window.getSelection();selection=null;action.hidden=true;
    if(!s||s.isCollapsed||!s.rangeCount||!reader.contains(s.anchorNode))return;
    const range=s.getRangeAt(0),first=range.startContainer;
    const node=(first.nodeType===1?first:first.parentElement)?.closest(tag);
    const page=node?.closest("section[id]");
    if(!page||!node.contains(range.endContainer)||node.closest("nav")||!s.toString().trim())return;
    const before=range.cloneRange();before.selectNodeContents(node);before.setEnd(first,range.startOffset);
    selection={id:page.id,index:[...page.querySelectorAll(tag)].indexOf(node),start:before.toString().length,quote:range.toString()};
    action.hidden=false;
  });
  action.onmousedown=e=>e.preventDefault();
  action.onclick=()=>{
    const e=selection;if(!e||!paragraph(e))return;
    const next=entries.filter(x=>x.id!==e.id||x.index!==e.index||x.start+x.quote.length<=e.start||x.start>=e.start+e.quote.length);
    if(save([...next,e]))message("Saved in Passages.");
    selection=null;action.hidden=true;window.getSelection().removeAllRanges();
  };
  document.addEventListener("keydown",e=>{
    if(selection&&e.altKey&&e.key.toLowerCase()==="h"){e.preventDefault();action.click()}
  });
  window.addEventListener("storage",e=>{if(e.key===key||e.key===null){load();if(dialog.open)show()}});
  load();
})();
