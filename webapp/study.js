"use strict";
window.study = (() => {
  const memory = new Map();
  const key = "hfse-learning";
  function read(name, fallback = {}) {
    if(memory.has(name)) return memory.get(name) ?? fallback;
    try { return JSON.parse(localStorage.getItem(name)) ?? fallback; }
    catch { return memory.get(name) ?? fallback; }
  }
  function write(name, data) {
    try { localStorage.setItem(name, JSON.stringify(data)); memory.delete(name); return true; }
    catch {
      memory.set(name, data);
      const warn=document.getElementById("portable");
      if(warn) warn.textContent="Browser storage unavailable. Export your work before leaving this page.";
      return false;
    }
  }
  function data() { return read(key); }
  function update(part, id, value) {
    const all=data();
    all[part] ||= {};
    all[part][id]=value;
    return write(key,all);
  }
  function save(name,value,mime="text/plain") {
    const a=document.createElement("a");
    a.href=URL.createObjectURL(new Blob([value],{type:mime}));
    a.download=name; a.click();
    setTimeout(()=>URL.revokeObjectURL(a.href),15000);
  }
  function report(id) {
    const record=data().notes?.[id];
    if(!record)return;
    const esc=s=>String(s??"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
    const bits=["<!doctype html><html lang='en'><meta charset='utf-8'><meta name='viewport' content='width=device-width'><title>Lab "+Number(id)+" report</title>",
      "<style>body{max-width:48rem;margin:auto;color:#152826;padding:4%;font:1.1rem/1.55 Georgia;overflow-wrap:anywhere}small,h2,th{font:600 1rem system-ui;color:#105c54}section{break-inside:avoid}td,th{padding:.4em;text-align:left;border-bottom:1px solid #abc}table{border-collapse:collapse;width:100%;font-size:.87rem}p{white-space:pre-wrap}svg{max-width:100%;height:auto}</style>",
      "<small>ENGINEERING NOTEBOOK &nbsp; / &nbsp; LAB "+Number(id)+"</small><h1>"+esc(record.title)+"</h1>"];
    for(const [label,k] of [["Student","author"],["Prediction","prediction"],["Observations","observation"],["Design decision","decision"],["Limits and next test","limit"]]){
      bits.push("<section><h2>"+label+"</h2><p>"+esc(record[k]||"No entry")+"</p></section>");
    }
    for(const capture of record.captures||[]){
      bits.push("<h2>"+esc(capture.label)+"</h2><p>"+esc(capture.comment)+"</p>");
      const vals=capture.rows.map(r=>Number(r[r.length-1]));
      if(vals.length>1&&vals.every(Number.isFinite)){
        const min=Math.min(...vals),max=Math.max(...vals);
        const pts=vals.map((y,j)=>(20+540*j/(vals.length-1))+","+(105-85*(y-min)/(max-min||1))).join(" ");
        bits.push("<p>"+esc(capture.columns.at(-1))+" in record order, range "+min+" to "+max+"</p><svg viewBox='0 0 580 120' aria-hidden='true'><polyline points='"+pts+"' stroke='#075853' fill='none' stroke-width='2'/></svg>");
      }
      bits.push("<table><thead><tr>"+capture.columns.map(v=>"<th>"+esc(v)+"</th>").join("")+"</tr></thead><tbody>");
      for(const row of capture.rows)bits.push("<tr>"+row.map(v=>"<td>"+esc(v)+"</td>").join("")+"</tr>");
      bits.push("</tbody></table>");
    }
    save("lab-"+id+"-report.html",bits.join("")+"</html>","text/html");
  }
  function notebook(node,id,title,readTrace) {
    const previous=data().notes?.[id]||{};
    let record={...previous,title,captures:previous.captures||[]};
    node.innerHTML='<h2>Engineering notebook</h2><p>Capture a run with its settings. Add your own interpretation before you save the report.</p>';
    const fields={};
    for(const [k,label] of [["author","Name or group (optional)"],["prediction","My prediction"],["observation","What changed? Cite a record."],["decision","My decision and proposed change"],["limit","One limitation and a test that could change my decision"]]){
      const l=document.createElement("label"),field=document.createElement(k==="author"?"input":"textarea");
      l.textContent=label;field.value=record[k]||"";field.id="entry-"+k;
      field.oninput=()=>{record[k]=field.value;update("notes",id,record)};
      l.append(field);node.append(l);fields[k]=field;
    }
    const list=document.createElement("ol"),status=document.createElement("p");
    status.role="status";
    function render(){
      list.replaceChildren();
      record.captures.forEach((r,i)=>{
        const li=document.createElement("li");li.textContent=r.label+" · "+r.rows.length+" records ";
        const undo=document.createElement("button");undo.textContent="Remove run "+(i+1);
        undo.onclick=()=>{record.captures.splice(i,1);render()};
        li.append(undo);list.append(li);
      });
      update("notes",id,record);
    }
    const capture=document.createElement("button"),download=document.createElement("button");
    capture.textContent="Capture this run";download.textContent="Download report";
    capture.onclick=()=>{
      const r=readTrace();
      if(!r){status.textContent="Run the experiment first.";return;}
      if(record.captures.length>=12){status.textContent="Save a report or remove a run before adding more.";return;}
      record.captures.push({...r,comment:record.observation||""});render();
      status.textContent="Added "+r.label;
    };
    download.onclick=()=>{update("notes",id,record);report(id);status.textContent="Open the HTML report and print to save a PDF."};
    node.append(list,capture," ",download,status);
    if(previous.title)render();
    return (k,v)=>{fields[k].value=v;fields[k].dispatchEvent(new Event("input"))};
  }
  function attempt(id,lab,pass) {
    const old=data().tries?.[id]||{};
    const day=86400000;
    update("tries",id,{lab,correct:pass,first:old.first??pass,count:(old.count||0)+1,
      due:Date.now()+(pass?old.correct?7:3:1)*day});
  }
  return {read,write,data,update,save,notebook,report,attempt};
})();
