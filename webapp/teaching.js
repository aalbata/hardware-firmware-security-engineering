"use strict";
const picker = document.getElementById("pick-week");
const lesson = document.getElementById("lesson");
const present = document.getElementById("present");

function synchronize() {
  present.href = "slides.html#week-" + lesson.value + "-1";
  present.textContent = "Present Week " + lesson.value;
}
function openPlan() {
  const article = document.getElementById(location.hash.slice(1));
  if (!article?.matches("#schedule article")) return;
  lesson.value = article.id.split("-")[1];
  synchronize();
  article.querySelector("details").open = true;
  article.focus({preventScroll:true});
  article.scrollIntoView();
}
lesson.addEventListener("change", synchronize);
picker.addEventListener("submit", e => {
  e.preventDefault();
  const target = "#week-" + lesson.value;
  if(location.hash === target) openPlan();
  else location.hash = target;
});
picker.hidden = false;
window.addEventListener("hashchange", openPlan);
openPlan();
