"use strict";
const $ = id => document.getElementById(id);
const num = n => String(n).padStart(2,"0");
const text = (id,value) => $(id).textContent=value;
function el(tag,content,cls) {
  const node=document.createElement(tag);
  node.textContent=content;
  if(cls) node.className=cls;
  return node;
}
function button(parent,title,fn,cls=""){
  const node=el("button",title,cls); node.onclick=fn;parent.append(node);return node;
}
function exportRecord(value){
  if(Array.isArray(value))return "["+value.map(exportRecord).join(",")+"]";
  if(value!==null&&typeof value==="object")return "{"+Object.entries(value).map(([k,v])=>JSON.stringify(k)+":"+exportRecord(v)).join(",")+"}";
  return Object.is(value,-0)?"-0.0":JSON.stringify(value);
}
function save(name,data,type="text/plain"){
  const link=el("a","");link.href=URL.createObjectURL(new Blob([data],{type}));link.download=name;link.click();
  setTimeout(()=>URL.revokeObjectURL(link.href),2000);
}
let state={done:[],quiz:{},notes:{}};
try {
  const data=JSON.parse(localStorage.getItem("logger-course"));
  if(data&&Array.isArray(data.done)&&data.quiz&&typeof data.quiz==="object"&&data.notes&&typeof data.notes==="object"){
    state=data;
    state.done=Array.from(new Set(data.done.filter(i=>Number.isInteger(i)&&i>=1&&i<=60)));
  }
} catch {text("storage","Stored progress could not be read. Export your notes before leaving.");}
if(state.questions!=="1.1"){
  for(const id of Object.keys(state.quiz))if(+id<=480&&+id%8===6)delete state.quiz[id];
  state.questions="1.1";
}
const persist=()=>{try{localStorage.setItem("logger-course",JSON.stringify(state));}
  catch {text("storage","Browser storage is unavailable. Use Save notes before closing this page.");}};
let labs,chapters,bank,img,lab,trace,plot,timer,question,deck=[],serial=0,previous,mode="normal";
const tools={1:"Permission table",3:"Logic analyzer",6:"CPU registers",7:"Stack viewer",9:"Memory inspector",11:"Controller status",13:"NOR flash",14:"NAND page & ECC",15:"EEPROM wear",16:"Firmware explorer",19:"UART terminal",21:"SPI analyzer",22:"I2C analyzer",24:"JTAG controller",35:"Boot verification",37:"Power loss & recovery",38:"Waveform generator",41:"Group statistics",45:"Virtual oscilloscope",48:"Fault simulator",50:"FPGA waveform",60:"Assessment report"};
async function get(url){
  if(window.courseRecords){
    if(window.courseRecords[url])return window.courseRecords[url];
    const q=new URLSearchParams(url.split("?")[1]);
    const list=window.courseRecords[q.get("lab")+"-"+q.get("mode")];
    return url.startsWith("/api/sweep")?list.map(v=>v.result.summary):list[+q.get("x")];
  }
  const r=await fetch(url);if(!r.ok)throw Error("Cannot load "+url+". Check that the local server is running.");return r.json();
}
function fail(e){text("error",e.message+" Try Run experiment again or reopen the course.");}
function busy(pending){
  $("bench").setAttribute("aria-busy",String(pending));
  for(const id of ["swap","play","frame","csv","json","svg","export"])$(id).disabled=pending||!trace;
  $("x").disabled=pending;
  $("run").disabled=pending;
  $("specific").querySelectorAll("button").forEach(b=>b.disabled=pending);
}
window.addEventListener("unhandledrejection",e=>fail(e.reason));
function progress(){
  text("done",state.done.includes(lab.id)?"Completed ✓":"Mark complete");
  text("readout",state.done.length+" of 60 labs complete");$("progress").value=state.done.length;
  const qs=bank.filter(q=>q.ch===lab.ch && q.choices.length);
  text("score",qs.filter(q=>state.quiz[q.id]).length+" / "+qs.length+" scored questions answered correctly");
}
function view(name){
  document.querySelectorAll("main>section").forEach(n=>n.hidden=n.id!==name);
  document.querySelectorAll("[data-view]").forEach(n=>{n.classList.toggle("selected",n.dataset.view===name);n.setAttribute("aria-pressed",n.dataset.view===name);});
  stop();
  if(name==="quiz"&&!question)quiz();
}
function stop(){clearInterval(timer);timer=null;text("play","Play trace");}
function rows(node,columns,data){
  const t=el("table","");const h=t.createTHead().insertRow();columns.forEach(c=>{const th=el("th",c);th.scope="col";h.append(th);});t.setAttribute("aria-label",node.id==="sweep"?"Result by setting":node.id==="rows"?"Raw observations":"Recorded hardware simulation");
  for(const r of data){let tr=el("tr","");r.forEach(v=>tr.append(el("td",v)));t.append(tr);}
  node.replaceChildren(t);return t;
}
function go(id){
  if(!labs[id])return;
  const tag="#lab-"+num(id);
  if(location.hash===tag)loadLab(id);else location.hash=tag;
}
function listing(host,ids){
  host.replaceChildren();
  for(const i of ids){const b=button(host,labs[i].title,()=>go(i),lab.id===i?"active":"");if(lab.id===i)b.setAttribute("aria-current","page");b.prepend(el("span",num(i)));}
}
function filename(ext){
  return "lab-"+num(trace.lab)+"-x"+trace.x+(trace.lab===37?"-"+(trace.details.scenario||"normal"):"")+"."+ext;
}
function setup(){
  for(const c of Object.values(chapters))$("module").add(new Option(num(c.id)+"   "+c.title,c.id));
  for(const [i,t] of Object.entries(tools))button($("tools"),t,()=>go(+i));
  $("module").onchange=()=>go(chapters[$("module").value].start);
  $("filter").oninput=()=>{const key=$("filter").value.toLowerCase();listing($("matches"),key?Object.values(labs).filter(l=>(num(l.id)+" "+l.title+" "+(tools[l.id]||"")).toLowerCase().includes(key)).map(l=>l.id):[]);};
  $("done").onclick=()=>{const s=new Set(state.done);if(!s.delete(lab.id))s.add(lab.id);state.done=[...s];persist();progress();};
  $("x").oninput=()=>{text("xout",$("x").value);text("run","Run experiment");text("error",trace && trace.x!==+$("x").value?"Selection changed. Results and exports still show x = "+trace.x+". Run to update.":"");};
  $("run").onclick=()=>execute(+$("x").value);
  $("swap").onclick=()=>execute(trace.x===lab.pair[0]?lab.pair[1]:lab.pair[0]);
  $("notes").oninput=()=>{state.notes[lab.id]=$("notes").value;persist();};
  $("export").onclick=()=>save(filename("txt"),lab.title+" · "+(trace.details.scenario||"normal")+"\n"+$("result").textContent+"\n"+$("notes").value);
  $("json").onclick=()=>save(filename("json"),exportRecord(trace),"application/json");
  $("csv").onclick=()=>save(filename("csv"),[trace.columns,...trace.rows].map(r=>r.join(",")).join("\n"),"text/csv");
  $("svg").onclick=()=>save(filename("svg"),plot,"image/svg+xml");
  $("prev").onclick=()=>go(lab.id-1);$("next").onclick=()=>go(lab.id+1);
  $("data").ontoggle=()=>{if($("data").open)displayFrame(+$("frame").value);};
  $("frame").oninput=()=>displayFrame(+$("frame").value);
  $("play").onclick=()=>{if(timer)return stop();displayFrame(0);text("play","Pause");timer=setInterval(()=>displayFrame((+$("frame").value+1)%trace.rows.length),500);};
  $("nextq").onclick=()=>quiz();
    $("qselect").onchange=()=>quiz(+$("qselect").value);
  document.querySelectorAll("[data-view]").forEach(b=>b.onclick=()=>view(b.dataset.view));
  window.onhashchange=()=>{if(location.hash==="#main")return;loadLab(+location.hash.slice(5)||1);};
  if(location.hash==="#main")loadLab(1);else window.onhashchange();
}
function loadLab(id){
  ++serial;
  const navigating=!!lab;
  mode="normal";
  stop();question=null;deck=[];trace=null;previous=null;lab=labs[id]||labs[1];
  for(const key of ["result","chart","values","details","rows","sweep","specific","source","step"])$(key).replaceChildren();
  const c=chapters[lab.ch];$("module").value=c.id;listing($("lablist"),c.labs);
  $("filter").value="";text("matches","");text("count",c.labs.length+" labs");
  text("eyebrow","Chapter "+num(lab.ch)+" · Lab "+num(lab.id)+"   /   "+lab.level+"   /   "+lab.minutes+" min");
  document.title="Lab "+num(lab.id)+" · "+lab.title;text("title",lab.title);$("module").title=c.title;text("problem",lab.problem);text("control",lab.control+"  ·  x");
  text("instructions",lab.method);text("kind",lab.kind);
  text("instrument",tools[lab.id]||"Trace viewer");
  text("challenge",lab.question+" "+lab.exercise+" Try x = "+lab.extra+". "+lab.trial);
  text("limit",lab.limit);text("solution",lab.calculation+" "+lab.answer+" "+lab.worked+" "+lab.reason);$("notes").value=state.notes[lab.id]||"";
  $("prev").disabled=lab.id===1;$("next").disabled=lab.id===60;
  text("explain",lab.code_note);
  text("source","Run a setting in Experiment to view the supporting code.");
  $("qselect").replaceChildren(...bank.filter(q=>q.ch===lab.ch).map(q=>new Option(q.id+" · Lab "+num(q.lab)+" · "+q.type,q.id)));
  $("guide").replaceChildren(el("h2","Before you begin"),el("p",c.prepare),el("p",c.goal),el("h2",lab.predict));
  if(navigating)$("title").focus({preventScroll:true});
  const plan=el("ol","");
  for(const [i,task] of [lab.first,lab.second].entries()){
    const row=el("li","Set x to "+lab.pair[i]+". "+task+" ");
    button(row,"Show x = "+lab.pair[i],()=>{view("bench");execute(lab.pair[i]);$("bench").scrollIntoView();});
    plan.append(row);
  }
  $("guide").append(plan,el("p","Save each CSV before changing settings. Expand Raw observations to check the named rows."),el("h2","If the result looks wrong"),el("p",lab.help),
     el("h2","Try x = "+lab.extra),el("p",lab.trial),el("h2","Follow the source"),el("p",lab.code_note),
     el("h2",c.topic));
  for(const line of c.tutorial.split("\n"))$("guide").append(el(line.startsWith("## ")?"h2":"p",line.replace(/^## /,"")));
  $("guide").append(el("h2",c.title));
  for(const line of c.lesson.split("\n"))$("guide").append(el(line.startsWith("## ")?"h2":"p",line.replace(/^## /,"")));
  $("guide").append(el("h2","Chapter summary"),el("p",c.summary));
  document.querySelectorAll(".panel details").forEach(d=>d.open=false);
  $("data").open=false;progress();view("bench");window.scrollTo(0,0);
  $("before").hidden=false;$("investigate").hidden=true;
  $("fast").checked=study.read("hfse-skip",false)===true;
  $("fast").onchange=()=>study.write("hfse-skip",$("fast").checked);
  text("proposal",lab.predict+" Start with "+lab.control+" set to "+lab.pair[0]+".");
  const entry=study.data().notes?.[lab.id];
  $("forecast").value=entry?.prediction||"";
  const note=study.notebook($("journal"),lab.id,lab.title,()=>trace&&({
    label:lab.control+" = "+trace.x+" · "+(trace.details.scenario||"normal")+" · "+trace.metric+" = "+trace.summary,
    columns:trace.columns,rows:trace.rows}));
  const decide=()=>{
    if(!$("forecast").value.trim()){text("error","Write your prediction, or choose Explore freely.");$("forecast").focus();return}
    note("prediction",$("forecast").value);execute(lab.pair[0]);
  };
  $("notes").oninput=()=>{state.notes[lab.id]=$("notes").value;persist();note("observation",$("notes").value)};
  $("commitPrediction").onclick=decide;
  $("freely").onclick=()=>execute(lab.pair[0]);
  $("restartPrediction").onclick=()=>{stop();$("before").hidden=false;$("investigate").hidden=true;$("forecast").focus()};
  $("backFrame").onclick=()=>{stop();if(trace)displayFrame(Math.max(0,+$("frame").value-1))};
  $("aheadFrame").onclick=()=>{stop();if(trace)displayFrame(Math.min(trace.rows.length-1,+$("frame").value+1))};
  text("missionText","");text("error","");
  $("mission").onclick=()=>{stop();text("missionText","Challenge · "+lab.exercise+" Try x = "+lab.extra+". "+lab.trial);
    $("before").hidden=false;$("investigate").hidden=true;text("proposal",$("missionText").textContent);
    $("forecast").value="";$("forecast").focus();
    $("commitPrediction").onclick=()=>{
      if(!$("forecast").value.trim()){text("error","Give a prediction before running the challenge.");return}
      note("prediction",$("forecast").value);$("commitPrediction").onclick=decide;execute(lab.extra);
    };
  };
  study.update("recent","lab",lab.id);
  if($("fast").checked)execute(lab.pair[0]);
}
function displayFrame(i){
  if(!trace)return;
  $("frame").value=i;text("step",(i+1)+" / "+trace.rows.length);
  const line=$("cursor");line.setAttribute("x1",195+(i+.5)*520/trace.rows.length);line.setAttribute("x2",line.getAttribute("x1"));
  const box=$("chart");
  box.scrollLeft=Number(line.getAttribute("x1"))/740*box.scrollWidth-box.clientWidth/2;
  $("values").replaceChildren(...trace.columns.map((c,k)=>{const p=el("div",c);p.append(el("strong",trace.rows[i][k]));return p;}));
  const trs=$("rows").querySelectorAll("tr");trs.forEach((t,k)=>t.classList.toggle("focus",k===i+1));
  if($("data").open && trs[i+1])$("rows").scrollTop=trs[i+1].offsetTop-$("rows").clientHeight/2;
  if(trace.lab===24)text("tap","After this clock  ·  "+trace.details.path[i]);
}
function special(){
  const node=$("specific");node.replaceChildren();
  if(lab.id===19){
    node.append(el("label","Transmit A through H  "));
    for(let k=0;k<8;k++)button(node,String.fromCharCode(65+k),()=>execute(k),trace.x===k?"selected":"");
    node.append(el("p","Received  ›  "+trace.details.character+"   ·   "+trace.summary+" decimal   ·   9600 baud","datum"));
  }
  if(lab.id===24){const label=el("strong","","word");label.id="tap";node.append(label);}
  if(lab.id===1){
    for(const [mask,key] of [[4,"Service"],[2,"Valid"],[1,"Idle"]]){
      const b=button(node,(trace.x&mask?"✓ ":"○ ")+key,()=>execute(trace.x^mask),trace.x&mask?"selected":"");
      b.setAttribute("aria-pressed",!!(trace.x&mask));
    }
  }
  if(lab.id===37){
    for(const [key,label] of [["normal","Healthy"],["changed","Damaged image"],["unhealthy","Failed trial"]]){
      button(node,label,()=>{mode=key;execute(+$("x").value);},mode===key?"selected":"");
    }
    node.append(el("p","On restart   •   slot "+trace.details.active+"   /   version "+trace.summary,"datum"));
  }
  if([9,16,17,18,26,27].includes(lab.id)){
    const d=el("details","");d.append(el("summary","Inspect the optimized binary · "+img.image.length+" bytes"));
    const pos=el("p","Select a byte to see its offset and value.");const grid=el("div","","hex");
    img.image.forEach((b,i)=>button(grid,b.toString(16).padStart(2,"0"),()=>{pos.textContent="Offset "+i+"   •   decimal "+b+"   •   binary "+b.toString(2).padStart(8,"0");}));
    const link=el("a","Save the teaching image");link.href=window.courseRecords?"firmware/logger2.bin":"/image.bin";link.download="logger2.bin";d.append(pos,grid,link);node.append(d);
  }
  if([50,51,54].includes(lab.id)){
    let d=el("details","");d.append(el("summary","Recorded Icarus Verilog run · separate test sequence"));
    const area=el("div","","scroll");rows(area,img.rtl[0].split(","),img.rtl.slice(1).map(s=>s.split(",")));d.append(area);node.append(d);
  }
}
async function execute(x){
  stop();const ticket=++serial;
  $("x").value=x;text("xout",x);text("run","Run experiment");text("error","");
  busy(true);
  let bundle,values;
  try{[bundle,values]=await Promise.all([get("/api/run?lab="+lab.id+"&x="+x+"&mode="+mode),get("/api/sweep?lab="+lab.id+"&mode="+mode)]);
  }catch(e){
    if(ticket!==serial)return;
    if(trace){mode=trace.details.scenario||"normal";$("x").value=trace.x;text("xout",trace.x);}
    busy(false);fail(e);return;
  }
  if(ticket!==serial)return;
  previous=trace;trace=bundle.result;plot=bundle.svg;busy(false);
  $("before").hidden=true;$("investigate").hidden=false;
  $("comparePanel").hidden=!previous;
  if(previous){
    const labels=[previous,trace].map(r=>"x = "+r.x+" "+(r.details.scenario||""));
    const pair=rows($("diff"),["Record","Channel",...labels],[]);
    pair.setAttribute("aria-label","Previous and current runs. Changed values are marked.");
    for(let i=0;i<Math.max(trace.rows.length,previous.rows.length);i++){
      for(const [j,col] of trace.columns.entries()){
        const a=previous.rows[i]?.[j]??"—",b=trace.rows[i]?.[j]??"—";
        const row=pair.insertRow();[i+1,col,a,a===b?b:b+" • changed"].forEach(v=>row.insertCell().textContent=v);
        if(a!==b)row.cells[3].classList.add("focus");
      }
    }
  }
  text("swap","Compare x = "+(x===lab.pair[0]?lab.pair[1]:lab.pair[0]));
  text("result","x = "+x+"   •   "+trace.metric+" = "+trace.summary+(previous?"   |   Previous ("+(lab.id===37?(previous.details.scenario||"normal")+", ":"")+previous.x+") = "+previous.summary+([9,14,37].includes(lab.id)?"":"   |   Change "+Number((trace.summary-previous.summary).toFixed(6))):""));
  text("source",bundle.source);$("chart").innerHTML=plot;
  const svg=$("chart").firstChild;const cursor=document.createElementNS(svg.namespaceURI,"line");cursor.id="cursor";
  cursor.setAttribute("y1","30");cursor.setAttribute("y2",svg.viewBox.baseVal.height-43);cursor.setAttribute("stroke","#ad2e21");cursor.setAttribute("stroke-width",2);svg.append(cursor);
  svg.onclick=e=>{const rect=svg.getBoundingClientRect();const k=Math.floor(((e.clientX-rect.left)*740/rect.width-195)/520*trace.rows.length);if(k>=0&&k<trace.rows.length)displayFrame(k);};
  special();$("specific").querySelectorAll("button").forEach(b=>{if(!b.closest(".hex"))b.setAttribute("aria-pressed",String(b.classList.contains("selected")));});$("frame").max=trace.rows.length-1;rows($("rows"),trace.columns,trace.rows);
  $("details").replaceChildren();
  for(const [name,value] of Object.entries(trace.details)){
    const p=el("div",name.replaceAll("_"," ")+"  ·  "+(Array.isArray(value)?value.join("  /  "):value));$("details").append(p);
  }
  let t=rows($("sweep"),["x",...values.map((_,i)=>i)],[[trace.metric,...values]]);t.rows[1].cells[x+1].classList.add("focus");
  const pick=lab.pair.indexOf(x);
  displayFrame(lab.id===37?x:pick<0?0:lab.focus[pick]);
}
function quiz(id){
  if(!deck.length)deck=bank.filter(q=>q.ch===lab.ch);
  if(id){question=bank.find(q=>q.id===id&&q.ch===lab.ch);deck=deck.filter(q=>q.id!==id);}else question=deck.splice(Math.floor(Math.random()*deck.length),1)[0];
  $("qselect").value=question.id;
  const q=question;text("prompt",q.prompt);text("qtype",q.type+"   ·   "+q.level+"   ·   "+q.objective);text("feedback","");text("choices","");
  const guide=labs[q.lab];
  let misses=0;
  const coach=$("coach");
  coach.replaceChildren();
  const pairs=guide.pair.join(" and ");
  const check={
    1:["Mask x chooses the rule. The case number in the first column chooses the request.","Hold x at 3. Compare cases 3 and 7 and look for the one bit that changes."],
    16:["First decide whether the requested quantity describes a file position, an address or a length.","Subtract the start from the first address outside the section. Count vectors separately from code."],
    27:["Count bytes covered by the selected function before reasoning about the complete image.","Two instructions can have different widths. Check the address difference to the next instruction."],
    37:["Ask which record survives power loss. Trial playback and confirmation are separate events.","Hold the scenario fixed and compare the confirmed column at steps 5 and 6."],
    41:["Keep the two group means separate from the uncertainty of their difference.","A constant offset changes a mean. It leaves deviations about that mean unchanged."],
    54:["Record the intended value, voted value and alarm separately.","Compare one, two and three inversions. Unanimous channels can share a mistake."],
    57:["List the cases the test visits and the decisions they cover.","Check whether any row in the selected prefix permits the requested action."]
  }[q.lab];
  const method={
    "Trace reading":"Locate the indicated row in Raw observations. Check the column name before using a neighboring value.",
    "Code interpretation":"The first subscript selects a row. The second selects a field. Count each position starting at zero.",
    "Numerical":"Copy the unit and the exact setting. Separate a single row from the summary for the whole run.",
    "Prediction":"Predict what changing the control does to the result before following individual rows.",
    "New setting":"Use the setting in this question even if a different value appears in the last experiment.",
    "Diagnosis":"Test one explanation at a time. Identify one row that would contradict each proposed diagnosis."
  }[q.type]||"Write a prediction and a reason. Identify a control case and the limit of the evidence.";
  function assist(){
    misses++;
    const help=check?check[Math.min(1,misses-1)]:(misses===1?method:guide.help);
    coach.textContent=(misses===1?"First hint. ":"Second hint. ")+help+
       (misses===1?"":" Compare "+guide.control+" at "+pairs+" in Lab "+num(q.lab)+".");
    if(misses===3)coach.textContent="Worked example. "+guide.worked;
    if(misses>=3)$("hint").disabled=true;
  }
  $("hint").disabled=false;
  $("hint").onclick=assist;
  $("reveal").hidden=!q.choices.length;
  $("reveal").disabled=false;
  $("reveal").onclick=()=>reveal(null);
  function reveal(choice){
    const correct=choice===q.answer;
    if(choice!==null&&q.choices.length)study.attempt(q.id,q.lab,correct);
    if(choice!==null&&!correct&&$("guided").checked&&misses<3) {
      assist();text("feedback","Review this step. Try another choice or use Show answer.");return;
    }
    $("hint").disabled=$("reveal").disabled=true;
    if(correct){state.quiz[q.id]=true;persist();progress();}
    text("feedback",(choice==null?"Compare your answer. ":correct?"Correct. ":"Review this step. ")+q.answer+" "+(q.explanation===q.answer?"":q.explanation)+" "+q.rubric);
    $("choices").querySelectorAll("button").forEach(b=>b.disabled=true);
  }
  if(q.choices.length)q.choices.forEach(c=>button($("choices"),c,()=>reveal(c)));
  else{const field=el("textarea","");field.setAttribute("aria-label","Your explanation");$("choices").append(field);button($("choices"),"Show model answer",()=>reveal(null));}
}
Promise.all([get("/api/course"),get("/api/questions"),get("/api/image")]).then(([c,q,i])=>{labs=c.labs;chapters=c.chapters;bank=q;img=i;setup();}).catch(fail);
