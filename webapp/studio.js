"use strict";
(() => {
const {labs,chapters,core,cases,projects,review,questions}=window.courseStudio;
const $=id=>document.getElementById(id);
const store=study.data, set=study.update;
const esc=v=>String(v??"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const link=(url,label)=>'<a href="'+esc(url)+'">'+esc(label)+'</a>';
const short=n=>String(n).padStart(2,"0");
const labUrl=n=>n>60?"#lab-"+n:"Start%20Here.html#lab-"+short(n);
const list=items=>'<ul class="listing">'+items.map(x=>'<li>'+x+'</li>').join("")+'</ul>';
const links=(...items)=>'<div class="links">'+items.join("")+'</div>';
const box=s=>'<div class="callout">'+s+'</div>';
const button=(id,s,cls="")=>'<button id="'+id+'" class="'+cls+'">'+s+'</button>';
const toggle=(title,desc)=>'<details><summary>'+title+'</summary>'+desc+'</details>';
const p=s=>'<p>'+esc(s)+'</p>';
const range=(id,label,v)=>'<label>'+esc(label)+' · <output id="'+id+'V">'+v+'</output><input id="'+id+'" type="range" min="0" max="7" value="'+v+'"></label>';
const toggleVal=id=>{const v=+$(id).value;$(id+"V").value=v;return v};
const options=(a,v)=>a.map(x=>'<option value="'+x.id+'" '+(x.id===v?"selected":"")+'>'+short(x.id)+' · '+esc(x.title)+'</option>').join("");
const html=(id,v)=>$(id).innerHTML=v;
const work=v=>html("work",v);
const text=(id,s)=>$(id).textContent=s;
const table=(label,head,rows,index=-1)=>'<div class="overflow" tabindex="0"><table><caption>'+esc(label)+'</caption><thead><tr>'+head.map(v=>'<th scope="col">'+esc(v)+'</th>').join("")+'</tr></thead><tbody>'+rows.map((row,i)=>'<tr'+(i===index?' class="active"':'')+'>'+row.map(v=>'<td>'+esc(v)+'</td>').join("")+'</tr>').join("")+'</tbody></table></div>';
const head=(tag,title)=>'<small>'+esc(tag)+'</small><h1 tabindex="-1">'+esc(title)+'</h1>';
const byLab=n=>labs.find(l=>l.id===n);
const allCh=[...core,...chapters];
const chOf=n=>allCh.find(c=>c.labs.includes(n));
const done=()=>[...new Set([...(study.read("logger-course").done||[]),...Object.keys(store().finished||{}).filter(k=>store().finished[k]).map(Number)])];
const makeDate=days=>new Date(Date.now()+days*864e5).toLocaleDateString();
const savedKeys=["hfse-learning","hfse-workbook","hfse-quotes-core","hfse-quotes-extension","hfse-marked","hfse-access-reader","hfse-page","hfse-type","logger-course","logger-dark","hfse-skip","hfse-access"];
function home(){
  const info=store(),tries=Object.values(info.tries||{}),completed=done();
  const last=info.recent?.lab||1, target=Array.from({length:90},(_,i)=>i+1).find(n=>!completed.includes(n))||1;
  const focus=[...new Set(tries.filter(t=>!t.correct).map(t=>t.lab))];
  const due=tries.filter(t=>t.due<=Date.now()).length;
  const counts=[[completed.length+" / 90","Labs marked complete"],[Object.values(info.read||{}).filter(Boolean).length+" / 30","Chapters reviewed"],[tries.length,"Scored items tried"],[tries.length?Math.round(100*tries.filter(t=>t.first).length/tries.length)+"%":"—","First attempts correct"]];
  work(head("Hardware and Firmware Security Engineering","My study desk")+
  '<p>Choose what to practice and keep your evidence together. Work stays in this browser. Use a private device and export a copy before clearing your data.</p>'+
  links(link(labUrl(last),"Continue Lab "+short(last)),link("#chapters","Choose a chapter"),link("#notes","My reports"),link("#settings","Back up or restore"))+
  '<div class="measure">'+counts.map(([v,k])=>'<div><strong>'+v+'</strong>'+k+'</div>').join("")+'</div>'+
  '<div class="cols">'+box('<h2>Next step</h2>'+p(focus.length?"Revisit the first question you missed. Explain why your choice failed, then try a new item.":completed.length===90?"Use a project to test your decisions on a different system.":"Start with a prediction. Keep the first observation that could prove you wrong.")+
  links(link(focus.length?"#review":completed.length===90?"#projects":labUrl(target),focus.length?"Review missed items":completed.length===90?"Choose a project":"Open Lab "+short(target)),link("#review",due+" due for review"))+
  (focus.length?p("Revisit Labs "+focus.map(short).join(", ")):p("No outstanding errors recorded.")))+
  box('<h2>Study plan</h2><label for="pace">Sessions per week</label><select id="pace">'+[1,2,3,4,5,6,7].map(i=>'<option>'+i+'</option>').join("")+'</select><p id="plan"></p>'+links(link("#worksheets","60 worksheets"),link("#projects","10 projects")))+'</div>'+
  '<h2>Choose a starting point</h2>'+list([
  link("#chapter-1","Foundation · first hardware course")+"Read a switch rule and test Lab 01.",
  link("#chapter-11","Engineering · firmware design")+"Trace a program and defend a memory estimate.",
  link("#chapter-26","Advanced · integrated investigations")+"Use the second volume to test a design decision.",
  link("#instruments","Instrument room")+"Try addition, register timing, serial sampling, memory or estimation.",
  link("#board","Virtual board demonstration")+"Connect a sensor, memory, CPU and actuator.",
  link("#cases","25 case studies")+"Distinguish published evidence from assumptions."])+
  '<p>Practice records include numerical and multiple-choice attempts made with this edition. Completion is self-reported. Review intervals are study suggestions. When opening local files, browsers may keep separate storage for each page.</p>');
  $("pace").value=info.plan?.pace||3;
  const plan=()=>{const days=Math.ceil(7/+$("pace").value);
    text("plan","Assuming one lab per session, allow about "+Math.ceil((90-completed.length)/+$("pace").value)+" more weeks. Next session by "+makeDate(days)+".")};
  $("pace").onchange=()=>{set("plan","pace",+$("pace").value);plan()};plan();
}
function directory(){
  const marked=store().read||{};
  work(head("Volumes I and II","Chapter guide")+'<label>Search titles or numbers<input id="filter" type="search"></label><div id="catalog"></div>');
  ($("filter").oninput=()=>{
    const q=$("filter").value.trim().toLowerCase();
    const matches=allCh.filter(c=>(short(c.id)+" "+c.title).toLowerCase().includes(q));
    html("catalog",matches.length?list(matches.map(c=>link("#chapter-"+c.id,short(c.id)+" · "+c.title)+"<span>"+(marked[c.id]?"Reviewed · ":"")+"Labs "+c.labs.map(short).join(", ")+"</span>")):p("No matches. Try a chapter number."));
  })();
}
function chapter(id){
  const c=allCh[id-1];if(!c)return directory();
  const base=id<=25, first=c.labs[0];
  const assignments=cases.filter(a=>+a.chapter===id);
  work(head("Chapter "+short(id),c.title)+p(c.goal)+
    box("<h2>Foundation · before reading</h2>"+p(c.prepare||c.review)+p(c.predict||"Write the reason for your answer before checking.")+
    (base?link("#review-"+first,"Try a diagnostic question"):toggle("Check the prerequisite",p(c.diagnostic))))+
    links(link(base?"textbook/book.html#s"+c.page:"textbook/volume-two.html#ch"+id,"Read the chapter"),link(base?"textbook/workbook.html#item-"+id:"#sheet-"+first,"Start the worksheet"))+
    "<h2>Engineering · investigate</h2>"+list(c.labs.map(n=>link(labUrl(n),"Lab "+short(n)+(n>60?" · "+byLab(n).title:""))+"<span>"+(done().includes(n)?"Complete":"Predict and test")+"</span>"))+
    toggle("Check a common mistake",p(c.help||byLab(first).trap))+toggle("Review the main idea",p(c.summary||c.example))+
    "<h2>Advanced · defend a claim</h2>"+p(c.extension||c.limit+" Propose a test that addresses this limit.")+
    links(...assignments.map(a=>link("#case-"+a.id,a.title)),link("#review-"+c.labs.at(-1),"Practice and self-check"))+
    button("reviewed","Mark chapter reviewed")+" "+link("#chapters","Return to guide"));
  const status=()=>text("reviewed",store().read?.[id]?"Reviewed ✓ · Undo":"Mark chapter reviewed");
  $("reviewed").onclick=()=>{set("read",id,!store().read?.[id]);status()};status();
}
function notebook(){
  const recs=Object.entries(store().notes||{}).filter(([id,r])=>/^\d{1,2}$/.test(id)&&(r.captures?.length||r.prediction||r.observation||r.decision));
  work(head("Your evidence","Engineering notebook")+p("Open the original lab to edit a report. Download an HTML copy, then use the browser print command for PDF.")+
  (recs.length?list(recs.map(([n,r])=>link(labUrl(+n),"Lab "+n+" · "+r.title)+button("report"+n,"Report · "+r.captures.length+" runs"))):box(p("Your first saved prediction or captured observation will appear here.")+link(labUrl(1),"Open Lab 01")))+
  links(link("#settings","Export all progress"),link("#worksheets","Open worksheets")));
  recs.forEach(([n])=>$("report"+n).onclick=()=>study.report(n));
}
function settings(){
  work(head("Local storage","Preferences and backup")+
    '<label><input type="checkbox" id="contrast"> High contrast for the desk and new labs</label><label><input type="checkbox" id="fast"> Open Labs 01–60 directly in exploration mode</label>'+
    '<h2>Move work between devices</h2>'+p("A backup includes notes, practice history, drafts, bookmarks and preferences saved on this site. Keep it private. If you use separate local files, browser storage may also be separate. Use the website for shared progress or export each report directly.")+
    button("backup","Download my backup","primary")+'<label>Choose a backup to review <input id="restore" type="file" accept=".json"></label><p id="summary" role="status"></p><button id="apply" disabled>Restore the selected backup</button>');
  $("contrast").checked=study.read("hfse-access",false)===true;
  $("contrast").onchange=()=>{study.write("hfse-access",$("contrast").checked);contrast()};
  $("fast").checked=study.read("hfse-skip",false)===true;
  $("fast").onchange=()=>study.write("hfse-skip",$("fast").checked);
  $("backup").onclick=()=>study.save("study-backup.json",JSON.stringify({course:"hfse",version:2,values:Object.fromEntries(savedKeys.map(k=>[k,study.read(k,null)]))}),"application/json");
  let draft;
  $("restore").onchange=async()=>{
    $("apply").disabled=true;
    try{
      const file=$("restore").files[0];if(!file||file.size>6000000)throw Error();
      const d=JSON.parse(await file.text(),(k,v)=>{if(["__proto__","constructor","prototype"].includes(k))throw Error();return v});
      if(d.course!=="hfse"||d.version!==2||!d.values||!savedKeys.every(k=>Object.hasOwn(d.values,k)))throw Error();
      draft=d.values;
      if(draft["logger-course"]&&!Array.isArray(draft["logger-course"].done))throw Error();
      text("summary","This will replace saved work on this site. Download your existing backup first. Incoming lab reports: "+Object.keys(draft["hfse-learning"]?.notes||{}).length);
      $("apply").disabled=false;
    }catch{text("summary","Choose a valid course backup under 6 MB.")}
  };
  $("apply").onclick=()=>{
    const before=Object.fromEntries(savedKeys.map(k=>[k,study.read(k,null)]));
    if(!savedKeys.every(k=>study.write(k,draft[k]))){
      savedKeys.forEach(k=>study.write(k,before[k]));text("summary","Restore could not finish. Check storage space.");return;
    }
    location.hash="home";location.reload();
  };
}
function contrast(){document.documentElement.dataset.contrast=study.read("hfse-access",false)===true?"high":"standard"}
function plot(a,b,k,j,label,digital=false) {
  const min=Math.min(0,...a,...b),max=Math.max(1,...a,...b);
  const px=i=>46+76*i, py=v=>157-126*(v-min)/(max-min);
  const line=values=>values.map((v,i)=>(i?(digital?" H"+px(i)+" V":" L"+px(i)+" "):"M46 ")+py(v)).join("");
  let paths="";
  for(let i=0;i<8;i++){
    paths+='<path d="M'+px(i)+' 21V163" stroke="'+(i===k?"#ffca90":i===j?"#98e4d5":"#355558")+'" stroke-width="'+(i===k?3:1)+'"/><text x="'+px(i)+'" y="186">'+i+'</text>';
  }
  for(const v of new Set([min,0,max]))paths+='<path d="M41 '+py(v)+' H588" stroke="#6a8b8b" stroke-dasharray="3 5"/><text x="19" y="'+(py(v)+5)+'">'+v+'</text>';
  return '<div class="instrument"><p><strong>A · solid</strong> &nbsp; <b>B · dashed</b> &nbsp; '+esc(label)+'</p><div class="overflow" tabindex="0"><svg viewBox="0 0 620 202" role="img" aria-label="Outputs at eight records. Exact values in the table below."><g fill="#ebfff8" font-family="system-ui" font-size="15" text-anchor="middle">'+paths+'</g><g fill="none" stroke-width="3"><path d="'+line(a)+'" stroke="#ffd19b"/><path d="'+line(b)+'" stroke="#8ce8d5" stroke-dasharray="6 5"/></g><circle cx="'+px(k)+'" cy="'+py(a[k])+'" r="6" fill="#ffce91"/><circle cx="'+px(j)+'" cy="'+py(b[j])+'" r="5" fill="#a8ffe8"/></svg></div><p>Record index · 0 to 7</p></div>';
}
function bench(n){
  const l=byLab(n);if(!l)return bench(61);
  set("recent","lab",n);
  const note=store().notes?.[n];
  work(head("Volume II · Chapter "+l.ch,l.title)+
    '<label>Investigation <select id="which">'+options(labs,n)+'</select></label>'+p(l.context)+
    links(link("#chapter-"+l.ch,"Chapter guide"),link("textbook/volume-two.html#lab"+n,"Read the method"),link("#sheet-"+n,"Open worksheet"),link("#review-"+n,"Practice"))+
    '<div id="intro">'+box('<h2>Predict before running</h2>'+p(l.rule)+p("Compare x = "+l.a+" with x = "+l.b+". Predict the first differing record.")+
    '<label>Prediction and reason<textarea id="prediction"></textarea></label>'+button("predict","Save prediction and run","primary")+" "+button("skip","Explore freely")+" "+button("challenge","Challenge mode")+'<p id="brief" role="status"></p>')+'</div>'+
    '<div id="bench" hidden><h2>'+esc(l.control)+'</h2><div class="scope">'+range("a","Setting A",l.a)+range("b","Setting B",l.b)+'</div><p id="explain"></p><div id="chart"></div>'+
    '<div class="scope">'+range("k","Record cursor A",0)+range("j","Record cursor B",1)+'</div>'+
    '<div class="row">'+button("left","Previous")+button("right","Next")+button("both","Align cursors")+button("reset","Reset")+'</div><p id="readings" role="status"></p><div id="instrument"></div>'+
    '<div id="values"></div>'+links(button("csv","Download CSV"),button("all","All settings"),button("new","New prediction"))+
    '<div id="sweep"></div><h2>Explain and validate</h2>'+p(l.task)+
    '<div id="hints">'+button("hint","Show a hint")+'<p role="status" id="coach"></p></div>'+
    '<div id="notebook"></div>'+links(button("captureB","Capture run B"),button("finish","Mark complete","primary"),link("#review-"+n,"Check understanding"),n<90?link("#lab-"+(n+1),"Next lab"):link("#projects","Apply your work"))+
    toggle("Compare with the worked example",p(l.example)+p(l.trap)+p(l.limit))+'</div>');
  $("which").onchange=()=>location.hash="lab-"+$("which").value;
  $("prediction").value=note?.prediction||"";
  let hints=0,challenge=false;
  const capture=x=>({label:l.control+" = "+x,columns:["Record",l.stimulus,l.metric],rows:l.runs[x]});
  const add=study.notebook($("notebook"),n,l.title,()=>capture(+$("a").value));
  const runButton=Array.from($("notebook").querySelectorAll("button")).find(b=>b.textContent==="Capture this run");
  runButton.textContent="Capture run A";
  $("captureB").onclick=()=>{const val=$("a").value;$("a").value=$("b").value;runButton.click();$("a").value=val};
  function start(save){
    if(save&&!$("prediction").value.trim()){text("brief","Give a reason or choose Explore freely.");return}
    if(save)add("prediction",$("prediction").value);
    $("intro").hidden=true;$("bench").hidden=false;
    $("hints").hidden=challenge;text("explain",challenge?l.task:l.rule);
    $("a").focus();draw();
  }
  $("new").onclick=()=>{$("intro").hidden=false;$("bench").hidden=true;$("prediction").focus()};
  $("skip").onclick=()=>{challenge=false;start(false)};
  $("predict").onclick=()=>start(true);
  $("challenge").onclick=()=>{challenge=true;text("brief","No hints in this round. "+l.task+" Write your plan and choose Save prediction and run.");$("prediction").focus()};
  $("hint").onclick=()=>{text("coach",[l.rule,l.trap,l.example][Math.min(2,hints++)]);if(hints>=3)$("hint").disabled=true};
  function draw(){
    const [a,b,k,j]=["a","b","k","j"].map(toggleVal);
    const A=l.runs[a],B=l.runs[b],v=r=>r[2],u=A.map(v),w=B.map(v);
    html("chart",plot(u,w,k,j,l.metric,u.concat(w).every(x=>x===0||x===1)));
    const units=[73,74,75].includes(n)?" ms":Math.abs(j-k)===1?" record":" records";
    text("readings","A at "+k+" = "+u[k]+" · B at "+j+" = "+w[j]+" · B minus A = "+(w[j]-u[k])+" · Cursor offset "+(j-k)+units);
    const sample=A[k][1];
    const cells=values=>'<div class="instrument"><div class="timerow">'+values.map((z,i)=>'<span class="'+(i===k?"selected ":"")+(z?"lit":"")+'">'+z+"</span>").join("")+'</div></div>';
    const strip=u.map((val,i)=>val===w[i]?"=":"≠");
    if(l.view==="G")html("instrument",table("Three-bit register view",["Register","4","2","1"],[["Control A",...a.toString(2).padStart(3,"0")],["Stimulus",...sample.toString(2).padStart(3,"0")],["Control B",...b.toString(2).padStart(3,"0")]]));
    else if(l.view==="M")html("instrument",p("Memory inspector · values in record order. The outline follows cursor A.")+cells(u));
    else if(l.view==="T")html("instrument",p("Timing view · adjacent comparisons A versus B")+cells(strip));
    else if(l.view==="S")html("instrument",p("State after each record · A")+cells(u)+p("Previous output "+(k?u[k-1]:"initial state")+" → current output "+u[k]));
    else html("instrument",p("Input "+sample+" → "+l.control+" "+a+" → "+l.metric+" "+u[k]));
    const data=A.map((r,i)=>[i,r[1],r[2],w[i],w[i]-r[2]]);
    html("values",table("Two runs with identical stimuli",["Record",l.stimulus,"A","B","B − A"],data,k));
    $("csv").onclick=()=>study.save("lab-"+n+"-comparison.csv",["Record,"+l.stimulus+",A x="+a+",B x="+b+",Difference",...data.map(r=>r.join(","))].join("\n"),"text/csv");
  }
  ["a","b","k","j"].forEach(id=>$(id).oninput=draw);
  $("left").onclick=()=>{$("k").stepDown();draw()};$("right").onclick=()=>{$("k").stepUp();draw()};
  $("both").onclick=()=>{$("j").value=$("k").value;draw()};
  $("reset").onclick=()=>{$("a").value=l.a;$("b").value=l.b;$("k").value=0;$("j").value=1;draw()};
  $("all").onclick=()=>html("sweep",$("sweep").children.length?"":table(l.metric+" · columns are record indices",["x",0,1,2,3,4,5,6,7],l.runs.map((r,i)=>[i,...r.map(v=>v[2])])));
  const label=()=>text("finish",done().includes(n)?"Completed ✓ · Undo":"Mark complete");
  $("finish").onclick=()=>{set("finished",n,!done().includes(n));label()};label();
}
function board(){
  work(head("Virtual development board","Follow one sample")+
  p("A simplified board samples a temperature input once per millisecond, applies a signed calibration and compares the result with an alarm limit. Step through a frame and inspect the same decision in the display, serial stream and memory.")+
  '<div class="scope">'+range("bias","Calibration code (subtract 3)",3)+range("threshold","Alarm limit (°C)",5)+'</div>'+
  '<div class="row">'+button("power","Power")+button("button","Hold mute button")+button("standby","Stage image B")+button("confirm","Confirm image")+button("restart","Reset CPU")+'</div>'+
  '<div id="boardview"></div><div class="scope">'+range("tick","CPU tick (ms)",0)+range("edge","Second cursor (ms)",4)+'</div>'+
  links(button("prev","Step back"),button("next","Step forward"),button("play","Play"),button("restore","Reset demonstration"))+
  '<p id="status" role="status"></p><div id="exposure"></div><div id="scope"></div><div id="registers"></div>'+
  '<h2>Investigate</h2>'+p("Start with image A, then stage B. Image B requires two consecutive high readings. Find the first differing tick. Reset before and after confirmation. Predict which policy survives the restart.")+
  toggle("Scope and assumptions",p("Each input change recomputes an eight-tick frame from an empty buffer. Stepping back selects a record in that replay. Image selection is a two-state teaching model. Confirmation is explicit. Power loss clears RAM and the unconfirmed selection. No physical timing or firmware execution is claimed."))+
  links(link("#instruments","Instrument room"),link("#lab-63","Hysteresis"),link("#lab-73","Sampling"),link(labUrl(37),"Update recovery")));
  $("exposure").insertAdjacentHTML("afterend","  <details id=\"logic\"><summary>Inspect the alarm circuit</summary><div id=\"logicDiagram\"></div><div id=\"truth\"></div></details>\n  <details><summary>Step through C and the processor</summary>\n  <div class=\"row\"><button id=\"priorOp\">Previous instruction</button><button id=\"nextOp\">Next instruction</button></div>\n  <div id=\"program\"></div><p>These are teaching instructions. Register R0 is signed during the addition. The RAM and LCD views above show the completed tick.</p></details>\n  <details><summary>Inspect the serial frame</summary><div id=\"serial\"></div></details>");
  let op=0;
  $("priorOp").onclick=()=>{op=Math.max(0,op-1);draw()};
  $("nextOp").onclick=()=>{op=Math.min(5,op+1);draw()};
  let on=true,mute=false,trial=false,confirmed=false,loop;
  const stop=()=>{clearInterval(loop);loop=null;text("play","Play")};
  clean=stop;
  function draw(){
    const [bias,limit,t,j]=["bias","threshold","tick","edge"].map(toggleVal);
    const raw=[2,4,6,4,5,7,6,3],values=raw.map(v=>Math.max(0,Math.min(7,v+bias-3)));
    const alarm=values.map((v,i)=>Number(on&&!mute&&v>=limit&&(!trial||i>0&&values[i-1]>=limit)));
    const bits=v=>v.toString(2).padStart(3,"0");
    const lcd=on?values[t]+" °C":"OFF",pin=on?alarm[t]?"ON":"OFF":"–";
    const unit=(x,y,title,status)=>'<g transform="translate('+x+' '+y+')"><rect width="170" height="78" rx="6" fill="#163f41" stroke="#82c8bf"/><text x="85" y="28">'+title+'</text><text x="85" y="56" fill="#ffda9f">'+status+'</text></g>';
    const svg='<svg viewBox="0 0 670 324" role="img" aria-label="Board signal path. Values are repeated in the register table."><g fill="none" stroke="#9eddd2" stroke-width="2"><path d="M190 160H250M420 160H480M335 91V228M565 90V232M105 90V232"/></g><g text-anchor="middle" font-family="Consolas, monospace" font-size="17" fill="#f3fff9">'+
      unit(20,14,"Power",on?"ON":"OFF")+unit(20,121,"Sensor",on?raw[t]+" °C":"–")+unit(20,228,"Mute",mute?"held":"open")+
      unit(250,14,"Flash",trial?"B":"A")+unit(250,121,"CPU register R0",on?bits(values[t]):"–")+unit(250,228,"RAM slot",on?t:"empty")+
      unit(480,14,"LCD",lcd)+unit(480,121,"LED",pin)+unit(480,228,"Serial TX",on?bits(values[t]):"–")+'</g></svg>';
    html("boardview",'<div class="instrument"><div class="overflow" tabindex="0">'+svg+'</div><p>Flash · '+(confirmed?"B":"A")+' confirmed &nbsp; / &nbsp; '+(on?"Image "+(trial?"B · two samples":"A · one sample"):"Power off")+'</p></div>');
    for(const [id,val] of [["power",on],["button",mute],["standby",trial],["confirm",confirmed]])$(id).setAttribute("aria-pressed",String(val));
    ["button","standby","restart","play","next","prev"].forEach(id=>$(id).disabled=!on);
    $("confirm").disabled=!on||!trial||confirmed;
    text("status",on?"At "+t+" ms · raw "+raw[t]+" °C · LCD "+lcd+" · LED "+pin+" · serial "+bits(values[t]):"Power is off. RAM cleared.");
    html("exposure",on?'<h2>Instruction trace</h2><code>READ sample['+t+'] → '+raw[t]+'\nADD bias '+(bias-3)+' and CLAMP → '+values[t]+'\nSTORE RAM['+t+'] ← '+values[t]+'\nCOMPARE '+values[t]+' ≥ '+limit+' → '+Number(values[t]>=limit)+'\nAPPLY policy and mute → '+pin+'</code>':"");

    const hi=values[t]>=limit, prev=t>0&&values[t-1]>=limit,permit=(!trial||prev);
    const bit=v=>Number(!!v);
    html("logicDiagram",on?'<div class="instrument"><div class="overflow" tabindex="0"><svg viewBox="0 0 630 192" role="img" aria-label="Alarm output requires a high reading, permission and an open mute switch."><g stroke="#9ff4de" fill="none" stroke-width="2"><path d="M194 39H278M194 97H278M194 155H278M447 97H522"/><path d="M278 15 H365 A82 82 0 0 1 365 179 H278 Z"/></g><g fill="#ffffff" font-family="system-ui" font-size="19"><text x="10" y="45">At or above: '+bit(hi)+'</text><text x="10" y="103">Policy allows: '+bit(permit)+'</text><text x="10" y="161">Unmuted: '+bit(!mute)+'</text><text x="333" y="103">AND</text><text x="538" y="103">LED '+alarm[t]+'</text></g></svg></div></div>':"");
    const selected=4*bit(hi)+2*bit(permit)+bit(!mute);
    html("truth",on?table("Current input row in bold. Image B also requires the previous reading to meet the limit.",["At or above","Policy allows","Unmuted","LED"],Array.from({length:8},(_,i)=>[i>>2,i>>1&1,i&1,bit(i===7)]),selected):"");
    const steps=[
      ["int v = sample[t];","LOAD R0, sample["+t+"]","R0 = "+raw[t]],
      ["v += bias;","ADD R0, "+(bias-3),"R0 = "+(raw[t]+bias-3)],
      ["v = clamp(v, 0, 7);","CLAMP R0, 0, 7","R0 = "+values[t]],
      ["ram[t] = v;","STORE R0, RAM["+t+"]","RAM["+t+"] = "+values[t]],
      ["bool high = v >= limit;","CMPGE R0, "+limit,"flag = "+bit(hi)],
      ["led = high && permit && !mute;","AND flag, permit, unmuted","LED = "+alarm[t]]];
    html("program",on?table("Teaching instruction "+(op+1)+" of 6",["C statement","Instruction","State after execution"],steps,op):"");
    const tx=[0,...bits(values[t]).split("").reverse().map(Number),1];
    html("serial",on?p("Classroom frame with a low start, three data bits sent least significant first and a high stop. This is a simplified link.")+
      '<div class="instrument"><div class="timerow">'+tx.map(x=>'<span class="'+(x?"lit":"")+'">'+x+'</span>').join("")+'</div></div>'+
      table("Serial output at tick "+t,["Start","Bit 0","Bit 1","Bit 2","Stop"],[tx]):"");

    html("scope",on?'<h2>Oscilloscope</h2>'+plot(raw,values,t,j,"Sensor and calibrated output (°C)",false)+p("Time difference "+(j-t)+" ms. Display change "+(values[j]-values[t])+" °C. Lines connect samples for reading only."):"");
    html("registers",on?table("Frame replay · RAM through the selected tick",["ms","Input °C","LCD °C","RAM","LED bit","TX"],raw.map((v,i)=>[i,v,values[i],i<=t?values[i]:"–",alarm[i],bits(values[i])]),t):"");
  }
  const reset=()=>{stop();op=0;trial=confirmed;mute=false;$("tick").value=0;draw()};
  $("power").onclick=()=>{on=!on;reset()};$("restart").onclick=reset;
  $("standby").onclick=()=>{trial=true;draw()};$("confirm").onclick=()=>{confirmed=true;draw()};
  $("button").onclick=()=>{mute=!mute;draw()};
  $("restore").onclick=()=>{confirmed=false;on=true;$("bias").value=3;$("threshold").value=5;$("edge").value=4;reset()};
  ["tick","edge","bias","threshold"].forEach(id=>$(id).oninput=()=>{stop();draw()});
  $("next").onclick=()=>{stop();$("tick").stepUp();draw()};$("prev").onclick=()=>{stop();$("tick").stepDown();draw()};
  $("play").onclick=()=>{if(loop)return stop();if(+$("tick").value===7)$("tick").value=0;draw();text("play","Pause");loop=setInterval(()=>{$("tick").stepUp();draw();if(+$("tick").value===7)stop()},800)};
  draw();
}
function practice(n=0){
  const all=[...review,...questions], info=store().tries||{};
  const queue=all.filter(q=>!n||q.lab===n);
  if(!n)queue.sort((a,b)=>{
    const priority=t=>!t?2:t.due<=Date.now()?0:t.correct?3:1;
    return priority(info[a.id])-priority(info[b.id])||((a.id*137)%1013)-((b.id*137)%1013);
  });
  if(!queue.length)return practice();
  let at=0;
  function show(){
    const q=queue[at],l=byLab(q.lab),numeric=l&&q.answer!==null;
    work(head("Question "+q.id+" · Lab "+short(q.lab)+" · "+q.skill,n?"Practice by lab":"Cumulative review")+
    '<label>Question set <select id="set"><option value="0">Mixed review</option>'+options([...Array(90)].map((_,i)=>({id:i+1,title:chOf(i+1).title})),n)+'</select></label>'+
    p((at+1)+" of "+queue.length+" · Multiple-choice and numerical attempts affect your study plan. Written answers are for self-review.")+
    (l?toggle("Read the model and stimulus",p(l.rule)+p(l.stimulus+" in record order · "+l.runs[0].map(r=>r[1]).join(", "))):"")+
    box('<h2>'+esc(l?.title||q.skill)+'</h2>'+p(q.prompt)+
    (numeric?'<label>Numeric answer<input id="response" type="number" step="any"></label>'+button("check","Check answer","primary"):
    l?'<label>My explanation<textarea id="response"></textarea></label>':'<div id="options" class="row"></div>'))+
    links(button("hint","Hint 1 of 3"),button("reveal",l&&!numeric?"Review guidance":"Show answer"),button("another","Next question"),link(labUrl(q.lab),"Run this lab"))+
    '<p id="tip" role="status"></p><p id="feedback" role="status"></p>');
    $("set").value=n;$("set").onchange=()=>location.hash="review-"+$("set").value;
    const reveal=()=>text("feedback",(q.answer===null?"Self-review. ":"Answer · "+q.answer+". ")+q.reason);
    const check=v=>{
      const ok=v===q.answer;study.attempt(q.id,q.lab,ok);
      if(ok){reveal();text("feedback","Correct. "+$("feedback").textContent)}
      else{
        const msg=numeric&&v===-q.answer?"Check the subtraction order and the sign.":numeric&&Math.abs(v-q.answer)===1?"Check whether the end point is included and where counting starts.":"Check the selected control, input and record before retrying.";
        text("feedback","Try again. "+msg);
      }
    };
    if(numeric){
      $("check").onclick=()=>{if($("response").value===""){text("feedback","Enter a value first.");return}check(+$("response").value)};
    }else if(!l)for(const choice of q.choices){
      const b=document.createElement("button");b.textContent=choice;b.onclick=()=>check(choice);$("options").append(b);
    }else{
      $("response").value=store().written?.[q.id]||"";
      $("response").oninput=()=>set("written",q.id,$("response").value);
    }
    let level=0;
    const c=chOf(q.lab);
    $("hint").onclick=()=>{
      text("tip",[(l?.rule||c.goal),l?.trap||c.help,l?.example||c.summary][level++]);
      if(level===3)$("hint").disabled=true;else text("hint","Hint "+(level+1)+" of 3");
    };
    $("reveal").onclick=reveal;
    $("another").onclick=()=>{at=(at+1)%queue.length;show();$("work").querySelector("h1").focus()};
  }
  show();
}
const glossary=[
["Alarm","إنذار","A signal that a rule has been triggered."],["Bit","بت","A value of zero or one."],["Buffer","ذاكرة مؤقتة","Storage that holds data between operations."],
["Clock","ساعة التوقيت","A periodic signal used to coordinate changes."],["Control","متغير التحكم","The setting deliberately changed in a comparison."],
["Deadline","الموعد النهائي","The latest allowable finish time."],["Edge","حافة الإشارة","A transition between levels."],["Evidence","دليل","A record supporting or challenging a claim."],
["Fault","عطل","A condition that can lead to an error."],["Firmware","البرمجيات الثابتة","Software that controls a device."],["Gate","بوابة منطقية","A circuit implementing a logic rule."],
["Hysteresis","التباطؤ","Switching behavior with different thresholds depending on the current state."],["Input","مدخل","A value supplied to a system."],
["Interrupt","مقاطعة","A request for processor attention."],["Latency","زمن الاستجابة","Elapsed time between a stimulus and a response."],
["Memory","ذاكرة","Storage for instructions or data."],["Output","مخرج","The result the system produces."],["Register","مسجل","A small named storage location."],
["Reset","إعادة الضبط","A return to a defined starting condition."],["Sample","عينة","An observation taken at a specified instant."],
["Sensor","مستشعر","A device that responds to a physical quantity."],["Signal","إشارة","A quantity carrying information."],
["State","حالة","Information retained from an earlier step."],["Threshold","عتبة","The boundary for a decision."],["Trace","سجل التتبع","Ordered observations from a run."],
["Verification","التحقق","Checking that a result meets a specified requirement."]
];
function words(){
  work(head("English and Arabic","Technical glossary")+'<label>Search either language <input type="search" id="filter" dir="auto"></label><dl id="words"></dl>');
  ($("filter").oninput=()=>html("words",glossary.filter(r=>r.join(" ").toLowerCase().includes($("filter").value.toLowerCase())).map(([a,b,c])=>'<dt><strong>'+a+'</strong> · <bdi lang="ar" dir="rtl">'+b+'</bdi></dt><dd>'+c+'</dd>').join("")||p("No matching term.")))();
}
function worksheet(n){
  const l=byLab(n);if(!l)return sheets();
  work(head("Worksheet "+(n-30)+" · Lab "+n,l.title)+p(l.context)+p(l.task)+
    links(link(labUrl(n),"Try the lab"),link("textbook/volume-two.html#lab"+n,"Read the method"))+
    '<div id="sheet"></div>'+links(button("save","Save responses"),button("print","Print this sheet"),link("#worksheets","All sheets")));
  const prompts=["What output do you expect at x = "+l.a+" and x = "+l.b+"? Explain the rule.","Cite two records and identify the first difference.","Complete the challenge. What would you test next, and why?"];
  const answers=store().sheets?.[n]||["","",""];
  prompts.forEach((s,i)=>{
    const label=document.createElement("label"),area=document.createElement("textarea");
    label.textContent=s;area.value=answers[i];area.oninput=()=>{answers[i]=area.value;set("sheets",n,answers)};
    label.append(area);$("sheet").append(label);
  });
  $("save").onclick=()=>study.save("sheet-"+(n-30)+".txt",l.title+"\n"+l.task+"\n"+prompts.map((s,i)=>s+"\n"+answers[i]).join("\n\n"));
  $("print").onclick=()=>window.print();
}
function sheets(){
  work(head("Two volumes","Student workbook")+links(link("textbook/workbook.html","Sheets 1–30"),link("textbook/design-workbook.pdf","Workbook I PDF"),link("textbook/volume-two.pdf","Volume II with lab sheets"))+p("The new sheets save in this browser when storage is available. Export your work before changing devices.")+
  list(labs.map(l=>link("#sheet-"+l.id,(l.id-30)+" · "+l.title)+"<span>"+(store().sheets?.[l.id]?.filter(r=>r.trim()).length||0)+" of 3 prompts filled</span>")));
}
function project(id){
  const r=projects.find(x=>x.id===id);
  if(!r)return work(head("Portfolio","Capstone projects")+list(window.courseStudio.firstProjects.map(c=>link(c.href,c.title)).concat(projects.map(c=>link("#project-"+c.id,c.id+" · "+c.title)))));
  work(head("Project "+id,r.title)+p(r.brief)+links(...r.labs.map(n=>link(labUrl(n),"Lab "+n)))+
  box("<h2>Milestones</h2>"+p(r.milestones)+p(r.deliver))+p("Score each of the five criteria out of four. Award one point each for an explicit statement, a supporting record, correct interpretation and a defensible limitation.")+
  list(["Scope and requirements","Controlled comparison","Boundary test","Decision and evidence","Independent reproduction"])+
  links(button("starter","Download starter CSV"),link("#notes","Review notebook"),link("#projects","All projects"))+
  toggle("Check your design after submission",p(r.example)));
  $("starter").onclick=()=>study.save("project-"+id+".csv","Lab,Requirement,Setting,Control,Prediction,Observation,Record,Criterion,Verdict,Limitation\n"+r.labs.map(n=>n+",,,,,,,,,").join("\n"),"text/csv");
}
function application(id){
  const c=cases.find(x=>x.id===id);
  if(!c)return work(head("Evidence and application","Case studies")+
    "<h2>Six published field records</h2>"+list(window.courseStudio.field.map(c=>link(c.href,c.title)))+
    "<h2>Nineteen applied cases</h2>"+p("These fictional decisions use documented engineering principles. Each source supports the stated principle only.")+
    list(cases.map(c=>link("#case-"+c.id,c.id+" · "+c.title)+"<span>Chapter "+c.chapter+"</span>")));
  const s=c.source;
  work(head("Applied case "+id,c.title)+"<h2>Source evidence</h2>"+p(s.claim)+link(s.url,s.author+" · "+s.title)+p(s.location)+
    box("<h2>Classroom scenario</h2>"+p(c.scene)+p(c.question))+
    toggle("Review the reasoning",p(c.answer))+links(link("#chapter-"+c.chapter,"Related chapter"),link("#cases","All cases")));
}
function instruments(){
  work(head("Hands-on comparisons","Instrument room")+
    p("Change one input at a time. Try to predict a boundary before moving a slider. Each demonstration includes the values behind its display.")+
    '<label>Instrument<select id="tool"><option>Three-bit adder</option><option>Parallel and serial timing</option><option>Memory segments</option><option>Sampling uncertainty</option><option>Register and clock edges</option></select></label>'+
    '<div id="controls"></div><div id="reading" aria-live="polite"></div>'+
    links(link("#board","Development board"),link("experiments.html","Nine visual experiments")));
  const controls=[["Operand A","Operand B"],["Three data bits","Delay in bit times"],["Program size plus 4 B","Stack size plus 4 B"],["Extra samples","Start offset"],["Three low input bits","Clock phase"]];
  function configure(){
    const id=$("tool").selectedIndex;
    html("controls",'<div class="scope">'+range("m",controls[id][0],id===3?1:5)+range("n",controls[id][1],id===1?1:3)+'</div>');
    const bits=x=>x.toString(2).padStart(3,"0");
    const cells=(row,sel=-1)=>'<div class="instrument"><div class="timerow">'+row.map((v,i)=>'<span class="'+(i===sel?"selected ":"")+(v===1?"lit":"")+'">'+esc(v)+'</span>').join("")+'</div></div>';
    function change(){
      const a=toggleVal("m"),b=toggleVal("n");
      if(!id){
        let carry=0,records=[];
        for(let k=0;k<3;k++){
          const u=a>>k&1,v=b>>k&1,s=u+v+carry;
          records.push([k,u,v,carry,s%2,s>>1]);carry=s>>1;
        }
        html("reading",p("The operands are unsigned. Bit 0 is the least significant. Can the full result fit in three bits?")+cells([carry,...bits((a+b)%8).split("").map(Number)],0)+
          p(a+" + "+b+" = "+(a+b)+". Stored value "+((a+b)%8)+". Carry out "+carry+".")+
          table("Add from right to left",["Bit","A","B","Carry in","Sum bit","Carry out"],records));
      }else if(id===1){
        const tx=[0,...bits(a).split("").reverse().map(Number),1,1,1,1,1,1,1,1];
        const sample=tx.slice(1+b,4+b);
        html("reading",p("Transmit the three parallel bits "+bits(a)+" least significant first, after one low start bit. The line then remains high. Move the receiver by whole bit times.")+
          cells(tx.slice(0,8),1+b)+table("Receiver sample times",["Position","Tick","Line"],sample.map((s,i)=>[i,i+1+b,s]))+
          p("The receiver reads "+sample.reduce((v,s,i)=>v+s*2**i,0)+". Which shifts leave the value unchanged? This simplified frame omits parity and clock drift."));
      }else if(id===2){
        const r=Array.from({length:16},(_,i)=>i<a+4?i>=12-b?"X":"P":i>=12-b?"S":"–");
        html("reading",p("The program grows from byte 0. The stack grows down from byte 15. Each symbol represents one byte. P is program, S is stack, X is overlap and a dash means free.")+cells(r.slice(0,8))+cells(r.slice(8))+
          p("Program ends at "+(a+3)+". The stack begins at "+(12-b)+". Signed headroom is "+(8-a-b)+" bytes. Find an exact fit, then identify the first overlapping address."));
      }else if(id===3){
        const sample=[2,3,5,7,3,4,5,1],sub=sample.concat(sample).slice(b,b+a+1),mean=sub.reduce((s,v)=>s+v,0)/sub.length;
        const reference=sample.reduce((s,v)=>s+v,0)/8;
        html("reading",p("Read a circular window of "+sub.length+" observations from this fixed frame. The outline marks the starting sample.")+cells(sample,b)+
          table("Window estimate",["Samples","Mean","Frame mean","Difference"],[[sub.join(", "),mean.toFixed(3),reference.toFixed(3),(mean-reference).toFixed(3)]])+
          p("Compare all start positions. Does a larger window always reduce the absolute difference at a given start? These overlapping windows are dependent."));
      }else{
        const records=[];let q=0,prev=0;
        for(let k=0;k<8;k++){
          const clock=Math.floor((k+b)/2)%2, data=k<3?(a>>k)&1:(k%2);
          const rise=clock&&!prev;
          if(rise)q=data;
          records.push([k,data,clock,rise?"sample":"hold",q]);prev=clock;
        }
        html("reading",p("The clock and stored bit start low. The first three data inputs come from the control, least significant first. After that the data alternates. Which transitions can change Q?")+
          plot(records.map(r=>r[1]),records.map(r=>r[4]),0,7,"Input and stored output",true)+table("D register on rising edges",["Tick","D","Clock","Operation","Q"],records));
      }
    }
    $("m").oninput=$("n").oninput=change;change();
  }
  $("tool").onchange=configure;configure();
}
function library(){
  work(head("Reading and practice","Library")+list([["textbook/book.html","Volume I · Chapters 1–25"],["textbook/volume-two.html","Volume II · Chapters 26–30"],["#board","Virtual development board"],["#instruments","Five instrument demonstrations"],["experiments.html","Visual experiments"],["#cases","All 25 cases"],["#worksheets","Student workbook"],["#projects","Ten capstone projects"],["#glossary","English–Arabic glossary"],["#settings","Preferences and backup"],["instructor/index.html","Teaching resources"]].map(([url,name])=>link(url,name))));
}
let clean=null;
function render(){
  if(clean){clean();clean=null}
  const [route,id]=location.hash.slice(1).split("-");
  const routes={instruments,home,chapters:directory,chapter,board,lab:bench,review:practice,notes:notebook,settings,glossary:words,worksheets:sheets,sheet:worksheet,projects:project,project,cases:application,case:application,more:library};
  if(route==="desk"&&$("work").children.length)return;
  (Object.hasOwn(routes,route)?routes[route]:home)(Number(id)||0);
  document.querySelectorAll("header nav a").forEach(a=>{
    if(a.hash.slice(1).split("-")[0]===(route||"home"))a.setAttribute("aria-current","page");else a.removeAttribute("aria-current");
  });
  const title=$("work").querySelector("h1");document.title=title.textContent+" · Study desk";title.focus({preventScroll:true});window.scrollTo(0,0);
}
contrast();window.addEventListener("hashchange",render);render();
})();
