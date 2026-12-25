"use strict";
// Use the device setting until the reader makes a choice in this browser.
(() => {
  const root = document.documentElement;
  const system = window.matchMedia("(prefers-color-scheme: dark)");
  const control = document.getElementById("theme");
  const key = "logger-dark";
  function preference() {
    try {
      const saved = JSON.parse(localStorage.getItem(key));
      if (typeof saved === "boolean") return saved;
    } catch {}
    return system.matches;
  }
  function apply(dark) {
    root.classList.toggle("dark", dark);
    root.dataset.theme = dark ? "dark" : "light";
    control.setAttribute("aria-pressed", String(dark));
    control.hidden = false;
  }
  control.addEventListener("click", () => {
    const dark = !root.classList.contains("dark");
    apply(dark);
    try { localStorage.setItem(key, JSON.stringify(dark)); } catch {}
  });
  window.addEventListener("storage", e => {
    if (e.key === key || e.key === null) apply(preference());
  });
  system.addEventListener("change", () => apply(preference()));
  apply(preference());
})();
