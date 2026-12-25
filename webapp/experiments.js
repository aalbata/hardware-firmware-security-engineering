"use strict";
// All representations use the same values as their text records.
const $=id=>document.getElementById(id);
const bits=(x,n=3)=>x.toString(2).padStart(n,"0");
const num=x=>Number(x.toFixed(6)).toString();
const esc=s=>String(s).replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;").replaceAll('"',"&quot;");
const chips=(s,alt)=>'<div class="word" role="img" aria-label="'+esc(alt)+'">'+[...s].map(v=>'<span aria-hidden="true" class="bit b'+v+'">'+v+'</span>').join("")+'</div>';
function bars(label,values,limit,units="",ref=null){
  const px=x=>Math.max(0,Math.min(100,x*100/limit));
  return '<div class="plot" role="img" aria-label="'+esc(label+": "+values.map(([k,v])=>k+" "+num(v)+" "+units).join(", "))+'">'+
    values.map(([k,v])=>'<div class="bar"><span>'+esc(k)+'</span><span class="rail"><i style="width:'+px(v)+'%"></i>'+
      (ref===null?'':'<em style="left:'+px(ref)+'%"></em>')+'</span><b>'+num(v)+' '+units+'</b></div>').join("")+'</div>';
}
const integer=(label,low,high,value)=>({label,low,high,value});
const pick=(label,options,value=0)=>({label,options,value});
const field=(label,value)=>({label,value,decimal:true});
const notes=[
  {id:"gates",name:"A write permission",lab:1,ch:1,title:"Which condition did the gate ignore?",
   intro:"A request has three bits in order. They record staff status, validity and an idle device. Each 1 in the mask requires the matching bit. The intended rule requires all three.",
   inputs:[integer("Rule mask",0,7,3),integer("Request",0,7,3)],
   draw([m,x]){
     const actual=(m&x)===m, correct=x===7, errors=Array.from({length:8},(_,k)=>k).filter(k=>(k&m)===m&&k!==7);
     return [chips(bits(x),"Request "+bits(x))+chips(bits(m),"Mask "+bits(m)),["Condition","Request","Required by mask","Test"],["Staff","Valid","Idle"].map((v,j)=>[v,bits(x)[j],bits(m)[j],bits(m)[j]==="0"?"Ignored":bits(x)[j]==="1"?"Pass":"Fail"]),
       "Request "+bits(x)+" under mask "+bits(m)+" is "+(actual?"accepted":"refused")+". "+(actual===correct?"This row matches the intended rule.":"This is an unintended write.")+" Unintended requests over all eight rows: "+(errors.join(", ")||"none")+"."];
   },task:"At mask 3, requests 3 and 7 both pass. Which missing check separates them?",choices:["Staff status","Validity","Idle state"],why:["Only the first bit changes from 011 to 111.","Both requests have a 1 in the middle position.","Both requests end in 1."],hints:["Write both requests with three digits.","The mask 011 checks only the last two digits."]},
  {id:"cpu",name:"A processor step",lab:10,ch:4,title:"Where did the second update go?",
   intro:"Two tasks set different bits in one byte. A load copies memory to a private register. OR sets a bit in that register. A store replaces the whole byte. Compare two orders one instruction at a time.",
   inputs:[pick("Order",["Both tasks load first","Finish A before starting B"]),integer("Instructions completed",0,6,6)],
   draw([order,n]){
     const program=order?["A load","A OR 2","A store","B load","B OR 1","B store"]:["A load","B load","A OR 2","B OR 1","A store","B store"];
     let memory=0,reg={A:null,B:null},r=[[0,"Start","–","–",bits(0,8)]];
     for(let i=0;i<n;i++){
       const [who,op,mask]=program[i].split(" ");
       if(op==="load")reg[who]=memory;
       else if(op==="OR")reg[who]|=Number(mask);
       else memory=reg[who];
       r.push([i+1,program[i],...Object.values(reg).map(t=>t===null?"–":bits(t,8)),bits(memory,8)]);
     }
     return [chips(bits(memory,8),"Memory "+bits(memory,8)),["Step","Operation","A","B","Memory"],r,"Memory holds "+memory+". "+(n===6?(memory===3?"Both changes remain.":"B replaced the bit that A stored."):"Next instruction: "+program[n]+".")];
   },task:"Both tasks loaded zero. Why can B erase A’s bit?",choices:["OR always clears other bits","B stores its earlier copy","A never executed a store"],why:["OR preserves a bit that was already set in its operand.","B’s private copy lacks the change A made after both loads.","Step 5 in the interleaved order is A’s store."],hints:["Compare B’s register with memory after step 5.","Only a new load would refresh B’s copy here."]},
  {id:"memory",name:"Memory placement",lab:16,ch:7,title:"Can a spare byte make the program fit?",
   intro:"Place three indivisible routines in three small regions. Their footprints include the two transfer bytes per routine. Keep one extra byte in the system and choose which region receives it. The sizes are classroom assumptions.",
   inputs:[integer("Last routine before overhead, bytes",6,9,7),pick("Extra byte goes to",["A","B","C"])],
   draw([last,k]){
     const caps=[12,10,8].map((v,i)=>v+(i===k?1:0)),sizes=[12,10,last+2].sort((a,b)=>b-a);
     const r=caps.map((v,i)=>["ABC"[i],v,sizes[i],v-sizes[i]]);
     return [bars("Region capacity and demand",r.flatMap(t=>[[t[0]+" space",t[1]],[t[0]+" need",t[2]]]),14,"B"),["Region","Capacity, bytes","Demand, bytes","Spare, bytes"],r,
       "The three regions hold 31 bytes. The program needs "+(24+last)+" bytes. "+(r.every(t=>t[3]>=0)?"Each region can hold its assigned routine.":"At least one routine cannot be placed. The largest region cannot hold two routines.")];
   },task:"With a 7-byte last routine, where must the extra byte go?",choices:["A","B","C"],why:["A already holds the largest routine.","B already holds the 10-byte footprint.","The smallest footprint is 9 bytes. Region C must reach 9."],hints:["Include the two transfer bytes once per routine.","Test the smallest gap. Total capacity alone cannot settle placement."]},
  {id:"edge",name:"Oscilloscope limits",lab:23,ch:9,title:"What can the cursor interval establish?",
   intro:"Compare published cursor intervals from Texas Instruments, How to Debug I2C, Figures 3-5 to 3-7, with a selected rise-time limit. For your own capture use one rising edge, a common time origin and the crossing times at 30% and 70% of supply. The bars show elapsed intervals, not voltage waveforms.",
   inputs:[pick("Evidence",["TI Figure 3-6","TI Figure 3-7","My two cursor readings"],1),pick("Comparison frequency",["100 kHz","400 kHz","1,000 kHz"],1),field("30% crossing, ns",20),field("70% crossing, ns",220)],
   draw([e,k,a,b]){
     const lim=[1000,300,120][k],v=e===0?2133.6:e===1?153.6:b-a;
     if(e===2&&(!(a>=0)||!(b>a)||b>1e9||v<0.000001))throw Error("Enter times in nanoseconds from 0 to 1,000,000,000. The second must exceed the first by at least 0.000001 ns.");
     const src=e===2?"Entered cursors":e===1?"TI Figure 3-7":"TI Figure 3-6";
     const delta=Math.round((lim-v)*1e6)/1e6;
     return [bars("Time", [["Interval",v],["Limit",lim]],Math.max(lim,v)*1.08,"ns",lim),["Evidence","Interval, ns","Limit, ns","Margin, ns"],[[src,num(v),lim,num(delta)]],
       src+" "+(e===2?"uses your entered times.":"reports a cursor interval.")+" It "+(delta>=0?"meets this limit with "+num(delta)+" ns to spare.":"exceeds this limit by "+num(-delta)+" ns.")+" Verify the thresholds and bus mode before making a compliance claim."];
   },task:"Which limit does the 153.60 ns interval exceed?",choices:["1,000 ns","300 ns","120 ns"],why:["153.60 is smaller than 1,000.","153.60 is less than 300.","It exceeds 120 by 33.60 ns. The selected limit is a comparison condition."],hints:["Convert both readings to the same unit.","A limit is exceeded only when the measured interval is larger."]},
  {id:"restart",name:"Restart timeline",lab:37,ch:15,title:"When does the new version survive?",
   intro:"Read the eight restart observations supplied by Lab 37. At each position the virtual logger loses power and starts again. The candidate can be present before it becomes the confirmed version.",
   inputs:[pick("Candidate",["Healthy","Changed image","Failed trial"]),integer("Interruption step",0,7,5)],
   draw([mode,n]){
     const values=JSON.parse($("restart-values").textContent)[mode];
     const timeline=values.map((v,i)=>'<span '+(n===i?'class="now"':'')+'>Step '+i+'<b>v'+v+'</b></span>').join("");
     return ['<div class="strip">'+timeline+'</div>',["Interruption","Version on restart"],values.map((v,i)=>[i===n?"Step "+i+" (selected)":i,v]),"Step "+n+" selects version "+values[n]+". "+(mode?"No step selects the candidate in this scenario.":"Compare the last restart before confirmation with the first after it.")];
   },task:"At step 6, the healthy trial and failed trial restart differently. Which has the higher version?",choices:["Both are identical","Healthy trial","Failed trial"],why:["Switch scenarios while keeping step 6 fixed.","The healthy path reaches version 4. A failed trial retains version 3.","Failure leaves the confirmed version in place."],hints:["Move the interruption to step 6.","Keep the step fixed and change just the candidate state."]},
  {id:"clock",name:"Clock correction",lab:43,ch:18,title:"How can a duration become negative?",
   intro:"A display begins at 10,000 ms. A second timer measures the true duration. Apply a backward correction during the first observation. Each filter update keeps three quarters of the old estimate and adds one quarter of the new value. The initial estimate is 8 ms.",
   inputs:[integer("True duration, ms",1,16,4),integer("Backward correction, ms",0,1000,1000),pick("Negative interval",["Use it","Discard it","Replace it with zero"])],
   draw([dt,correction,p]){
     let avg=8;
     const r=Array.from({length:4},(_,i)=>{
       const obs=i?dt:dt-correction;
       const used=obs>=0||!p?obs:p===1?null:0;
       if(used!==null)avg=(3*avg+used)/4;
       return [i+1,obs,used===null?"Discarded":used,avg];
     });
     return ['<div class="strip">'+r.map(row=>'<span>Sample '+row[0]+'<b>'+num(row[3])+'</b></span>').join("")+'</div>',["Sample","Observed, ms","Used, ms","Estimate, ms"],r,"First end reading: "+(10000+dt-correction)+" ms. After four samples the estimate is "+num(avg)+" ms. This filter is an invented example."];
   },task:"With a 4 ms duration and a 1,000 ms correction, what is the first estimate if you discard the invalid sample?",choices:["0 ms","6 ms","8 ms"],why:["Discarding a sample leaves the earlier estimate available.","Six is the result of feeding a zero into the filter.","Without a new observation the estimate stays at its initial value."],hints:["A missing observation and a zero duration mean different things.","Which policy leaves the estimate unchanged?"]},
  {id:"clip",name:"Clipped measurements",lab:38,ch:16,title:"Which rotations have the same trace?",
   intro:"Four equal intervals last 0.1 second each. The sensor reports at most 10 degrees per second. Choose two true middle rates between 10 and 16. The first and last rates stay at 6 and 4. All four rates are constant during their respective intervals.",
   inputs:[integer("Second rate, degrees per second",10,16,15),integer("Third rate, degrees per second",10,16,15)],
   draw([a,b]){
     const r=[6,a,b,4].map((v,i)=>[i+1,v,Math.min(v,10),num(v/10)]);
     return [bars("Rates. Reference mark at sensor limit 10",r.map(([i,v])=>["Interval "+i,v]),16,"°/s",10),["Interval","True, °/s","Reported, °/s","True turn, °"],r,"The true turn is "+num((10+a+b)/10)+" degrees. The recorded rates always give 3 degrees. The vertical mark is the reporting limit."];
   },task:"Which is the largest possible turn allowed by these bounds?",choices:["3 degrees","4.2 degrees","6.4 degrees"],why:["Three is the smallest turn consistent with the readings.","The largest sum of rates is 6 plus 16 plus 16 plus 4. Each applies for 0.1 second.","Only the middle two rates can reach 16."],hints:["Keep the first and last readings unchanged.","Use the upper bound for both middle rates before multiplying by time."]},
  {id:"versions",name:"Version policy",lab:36,ch:14,title:"Is the pair eligible to start?",
   intro:"Each partition has a minimum allowed version. Every candidate here passes its content check. The tested pairs are (4, 9), (5, 9) and (5, 10). A pair must pass both minimum checks and appear in this list. This is a fictional policy.",
   inputs:[integer("Startup version",3,6,4),integer("System version",8,11,10),pick("Stored minima",["4 and 9","5 and 10"])],
   draw([a,b,p]){
     const r=[["Startup",a,4+p],["System",b,9+p]].map(([k,x,m])=>[k,x,m,x>=m?"Pass":"Refuse"]);
     const ok=r.every(v=>v[3]==="Pass"),tested=(a===4&&b===9)||(a===5&&(b===9||b===10));
     return [bars("Partition versions",r.flatMap(([k,x,m])=>[[k+" image",x],[k+" min",m]]),11),["Partition","Image","Minimum","Version test"],r,"Minimum checks "+(ok?"pass":"fail")+". Pair "+(tested?"is":"is not")+" on the tested list. Decision: "+(ok&&tested?"eligible.":"hold.")];
   },task:"Which pair clears minima 4 and 9 but lacks a compatibility result?",choices:["4 and 10","5 and 9","6 and 8"],why:["Both numbers meet their own limits, but this combination is absent from the list.","This pair is on the tested list.","System version 8 fails its minimum."],hints:["Check the second number against 9.","Look for a candidate that passes both checks before consulting the list."]},
  {id:"vote",name:"Majority voting",lab:54,ch:22,title:"Can three channels agree and be wrong?",
   intro:"All channels receive the same intended bit. Each selected fault flips one channel. The voter returns the majority bit. The disagreement alarm compares the channels with each other.",
   inputs:[pick("Intended bit",["0","1"],1),integer("Fault mask, bits C B A",0,7,7)],
   draw([x,m]){
     const values=[1,2,4].map(k=>x^Number(Boolean(m&k))),sum=values.reduce((a,b)=>a+b,0),v=Number(sum>=2);
     return [chips(values.join(""),"Channel outputs "+values.join(", ")),["Channel","Intended","Flip","Output"],values.map((b,i)=>["ABC"[i],x,bits(m)[2-i],b]),
       "Mask "+bits(m)+". Voted bit "+v+" is "+(v===x?"correct":"wrong")+". Disagreement alarm "+(sum===1||sum===2?"on.":"off.")];
   },task:"Which mask changes the vote and leaves the alarm off?",choices:["001","011","111"],why:["One changed channel loses the vote.","Two changed channels win the vote but disagree with the third.","All three agree on the opposite value."],hints:["Try two faults and watch the alarm.","A silent alarm means all channels agree. Check them against the intended bit."]}
];
const menu=$("topic");
for(const t of notes)menu.add(new Option(t.name,t.id));
let current,record,attempts,fields,level;
function update(){
  const values=fields.map(f=>f.value===""?NaN:Number(f.value));
  const user=current.id==="edge"&&values[0]===2;
  fields.forEach((f,i)=>{
    if(current.inputs[i].decimal){f.disabled=!user;f.parentElement.hidden=!user;}
    if(f.type==="range")f.previousElementSibling.textContent=current.inputs[i].label+": "+f.value;
  });
  $("export").disabled=true;
  try{
    const [drawing,head,rows,caption]=current.draw(values);
    $("plot").innerHTML=drawing;
    $("conclusion").textContent=caption;
    $("log").innerHTML="<caption>Values for this setting</caption><thead><tr>"+head.map(t=>'<th scope="col">'+esc(t)+'</th>').join("")+"</tr></thead><tbody>"+rows.map(row=>"<tr>"+row.map((t,j)=>j?'<td>'+esc(t)+'</td>':'<th scope="row">'+esc(t)+'</th>').join("")+"</tr>").join("")+"</tbody>";
    record=[current.title,...fields.filter(f=>!f.disabled).map(f=>f.labels[0].textContent+(f.type==="range"?"":": "+(f.selectedOptions?f.selectedOptions[0].textContent:f.value))),caption,head.join("\t"),...rows.map(row=>row.join("\t"))].join("\n");
    $("export").disabled=false;
  }catch(e){
    $("conclusion").textContent=e.message;
    $("plot").replaceChildren();
    $("log").replaceChildren();
  }
}
function hint(){
  $("clue").textContent=current.hints[level];
  level++;
  $("hint").disabled=level>=current.hints.length;
  $("hint").textContent=$("hint").disabled?"Both hints shown":"Another hint";
}
function start(){
  current=notes.find(t=>t.id===location.hash.slice(1))||notes[0];
  menu.value=current.id;
  const info=JSON.parse($("connections").textContent)[current.id];
  $("read").href=info.url;
  $("read").textContent=info.title+" ↗";
  $("lab").href=$("lab").dataset.base+String(current.lab).padStart(2,"0");
  $("lab").textContent="Lab "+String(current.lab).padStart(2,"0")+" ↗";
  $("heading").textContent=current.title;
  document.title=current.name+" | Visual experiments";
  $("intro").textContent=current.intro;
  $("controls").replaceChildren();
  fields=current.inputs.map((config,i)=>{
    const pair=document.createElement("div");
    const f=document.createElement(config.options?"select":"input");
    const label=document.createElement("label");
    label.textContent=config.label;
    f.id="input-"+i;label.htmlFor=f.id;
    if(config.options)config.options.forEach((opt,k)=>f.add(new Option(opt,k)));
    else if(config.decimal){f.type="number";f.min=0;f.step="any";f.max=1e9;}
    else{f.type="range";f.min=config.low;f.max=config.high;f.step=1;}
    f.value=config.value;f.addEventListener("input",update);
    pair.append(label,f);$("controls").append(pair);return f;
  });
  attempts=level=0;
  $("clue").textContent=$("reply").textContent="";
  $("hint").disabled=false;$("hint").textContent="Show a hint";
  $("task").textContent=current.task;
  $("answers").replaceChildren();
  current.choices.forEach((opt,i)=>{
    const button=document.createElement("button");
    button.textContent=opt;
    button.onclick=()=>{
      const right=[0,1,2,2,1,2,1,0,2][notes.indexOf(current)]===i;
      $("reply").textContent=(right?"Correct. ":"Try again. ")+current.why[i];
      if(!right&&++attempts>=2&&level<2)hint();
      if(right)for(const a of $("answers").children)a.disabled=true;
    };
    $("answers").append(button);
  });
  update();
}
menu.onchange=()=>{location.hash=menu.value;};
window.addEventListener("hashchange",start);
$("reset").onclick=start;
$("hint").onclick=hint;
$("export").onclick=()=>{
  const a=document.createElement("a");
  a.href=URL.createObjectURL(new Blob([record+"\n"],{type:"text/plain;charset=utf-8"}));
  a.download=current.id+"-observations.txt";
  a.click();setTimeout(()=>URL.revokeObjectURL(a.href),30000);
};
try{document.documentElement.classList.toggle("dark",JSON.parse(localStorage.getItem("logger-dark"))??matchMedia("(prefers-color-scheme:dark)").matches);}catch{}
start();
