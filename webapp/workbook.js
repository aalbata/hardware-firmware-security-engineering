"use strict";
const sheets = Array.from(document.querySelectorAll("#sheets section"));
const choose = document.getElementById("choose");
const message = document.getElementById("message");
const save = document.getElementById("save");
const fields = Array.from(document.querySelectorAll("textarea"));
let saved = "";
const remember=document.getElementById("remember");
const drafts=study.read("hfse-workbook",null);
if(drafts){
  remember.checked=true;
  fields.forEach(q=>{if(typeof drafts[q.id]==="string")q.value=drafts[q.id]});
  saved=responses();
}
function keep(){
  if(remember.checked){
    if(study.write("hfse-workbook",Object.fromEntries(fields.map(q=>[q.id,q.value]))))saved=responses();
    else message.textContent="Draft storage unavailable. Save a text file before leaving.";
  }
}
remember.addEventListener("change",()=>{
  if(!remember.checked){study.write("hfse-workbook",null);saved=""}
  else keep();
});

// Keep saving within reach when the controls sit above a long sheet.
const endSave = document.createElement("button");
endSave.type = "button";
endSave.id = "save-below";
endSave.textContent = "Save my answers (.txt)";
endSave.addEventListener("click", () => save.click());
const endStatus = document.createElement("output");
endStatus.setAttribute("aria-live", "polite");
endStatus.id = "saved-below";
document.getElementById("sheets").append(endSave, endStatus);

if (location.protocol === "file:") {
  const pdf = document.querySelector(".pdf");
  pdf.removeAttribute("download");
  pdf.textContent = "Open workbook PDF";
}

function showSheet(focus) {
  const selected = sheets.find(sheet => sheet.id === location.hash.slice(1));
  if (location.hash === "#sheets" && focus) {
    sheets.find(sheet => !sheet.hidden).querySelector("h2").focus();
    return;
  }
  const current = selected || sheets[0];
  for (const sheet of sheets) sheet.hidden = sheet !== current;
  choose.value = current.id;
  if (focus) {
    current.querySelector("h2").focus({preventScroll:true});
    current.scrollIntoView({block:"start"});
  }
}
document.getElementById("controls").hidden = false;
choose.addEventListener("change", () => { location.hash = choose.value; });
window.addEventListener("hashchange", () => showSheet(true));
showSheet(location.hash.startsWith("#item-"));

function responses() {
  const blocks = [];
  for (const sheet of sheets) {
    const questions = Array.from(sheet.querySelectorAll("textarea"));
    if (!questions.some(q => q.value.trim())) continue;
    const heading = [sheet.querySelector(".meta").textContent.replace(/\s+/g," "),sheet.querySelector("h2").textContent];
    const notes = questions.map(q => q.labels[0].textContent + "\n" + q.value.trim());
    blocks.push(heading.join("\n") + "\n\n" + notes.join("\n\n"));
  }
  return blocks.join("\n\n----------------------------------------\n\n");
}
function changed() {
  const count = fields.filter(q => q.value.trim()).length;
  save.disabled = endSave.disabled = count === 0;
  endStatus.textContent = "";
  message.textContent = count ? count + " of " + fields.length + " prompts answered across all sheets." : "Write an answer to enable saving.";
}
document.addEventListener("input",()=>{changed();keep()});
window.addEventListener("pageshow", changed);
changed();
save.addEventListener("click", () => {
  const text = responses();
  if (!text) return;
  const file = new Blob([document.title + "\n\n" + text + "\n"], {type:"text/plain;charset=utf-8"});
  const link = document.createElement("a");
  link.href = URL.createObjectURL(file);
  link.download = "workbook-answers.txt";
  document.body.append(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(link.href), 30000);
  saved = text;
  endStatus.textContent = message.textContent = "Check your downloads for workbook-answers.txt. It includes every sheet you have started.";
});
window.addEventListener("beforeunload", event => {
  if (responses() !== saved) {
    event.preventDefault();
    event.returnValue = true;
  }
});
