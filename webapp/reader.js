"use strict";
(() => {
  const at = id => document.getElementById(id);
  const bar = document.querySelector("nav.reader");
  const pages = Array.from(at("reading").children, node => ({
    node, id:node.id, folio:node.dataset.folio,
    title:node.querySelector("h1, h2").textContent.trim(),
    section:node.querySelector("small")?.textContent.trim().replace(/\s+/g, " ") || ""
  }));
  const byId = new Map(pages.map(p => [p.id,p]));
  const bookmarkKey = "hfse-page", styleKey = "hfse-type";
  const read = key => {
    try { return JSON.parse(localStorage.getItem(key)); } catch { return null; }
  };
  const write = (key, data) => {
    try {
      if (data) localStorage.setItem(key, JSON.stringify(data));
      else localStorage.removeItem(key);
      return true;
    } catch { return false; }
  };
  let saved = byId.get(read(bookmarkKey)?.id);
  let current, pending, noticeTimer, layoutWidth, fraction, lastHash;

  function announce(message) {
    clearTimeout(noticeTimer);
    at("reading-status").textContent = message;
    noticeTimer = setTimeout(() => { at("reading-status").textContent = ""; }, 4300);
  }
  function showBookmark() {
    const active = current && saved === current;
    at("bookmark").setAttribute("aria-pressed", String(!!active));
    at("bookmark").textContent = active ? "Saved ✓" : "Bookmark";
    at("bookmark").title = active ? "Remove bookmark" : "Save this page in this browser";
    at("saved-page").hidden = !saved;
    if (saved) {
      at("saved-page").href = "#" + saved.id;
      at("saved-page").textContent = "Bookmark · p. " + saved.folio + " · " + saved.title;
    }
  }
  function position() {
    pending = false;
    const top = bar.getBoundingClientRect().bottom + 8;
    const edge = top + 24;
    const width = document.documentElement.clientWidth;
    // Keep the same part of the printed page on screen after a rotation or resize.
    if (current && width !== layoutWidth && lastHash === location.hash && scrollY > 0) {
      const rect = current.node.getBoundingClientRect();
      window.scrollBy(0,rect.top + rect.height * fraction - top);
    }
    lastHash = location.hash;
    layoutWidth = width;
    let low = 0, high = pages.length;
    while (low+1 < high) {
      const mid = (low+high) >> 1;
      if (pages[mid].node.getBoundingClientRect().top <= edge) low = mid;
      else high = mid;
    }
    if (window.scrollY + innerHeight >= document.documentElement.scrollHeight - 1) low = pages.length-1;
    const rect = pages[low].node.getBoundingClientRect();
    fraction = (top - rect.top) / rect.height;
    if (current === pages[low]) return;
    current = pages[low];
    at("folio").textContent = "p. " + current.folio;
    at("folio").title = current.title;
    bar.querySelector(".meter span").style.width = (100*(low+1)/pages.length)+"%";
    showBookmark();
  }
  function queuePosition() {
    if (!pending) { pending = true; requestAnimationFrame(position); }
  }
  function measure() {
    document.documentElement.style.setProperty("--bar",bar.offsetHeight+"px");
    queuePosition();
  }
  at("bookmark").onclick = () => {
    position();
    const next = saved === current ? null : current;
    const record = next && {id:next.id, folio:next.folio, title:next.title};
    const ok = write(bookmarkKey,record);
    saved = next;
    showBookmark();
    announce((next ? "Page " + next.folio + " bookmarked." : "Bookmark removed.") +
      (ok ? "" : " Storage unavailable. This change lasts only in this tab."));
  };
  window.addEventListener("storage", e => {
    if (e.key===bookmarkKey || e.key===null) { saved=byId.get(read(bookmarkKey)?.id); showBookmark(); }
  });

  const sizes = [90,100,115,130,150,175,200];
  const prefs = read(styleKey);
  let size = sizes.includes(prefs?.size) ? prefs.size : 100;
  let plain = prefs?.plain === true, spacing = prefs?.spacing === true;
  function applyStyle(save) {
    const page = current?.node;
    const offset = page && page.getBoundingClientRect().top;
    document.body.style.setProperty("--text-scale",size/100);
    document.body.classList.toggle("plain",plain);
    document.body.classList.toggle("spaced",spacing);
    at("size").textContent = size+"%";
    at("smaller").disabled = size === sizes[0];
    at("larger").disabled = size === sizes[sizes.length-1];
    at("plain").setAttribute("aria-pressed",String(plain));
    at("spacing").setAttribute("aria-pressed",String(spacing));
    if (save) write(styleKey,{size,plain,spacing});
    if (page) window.scrollBy(0,page.getBoundingClientRect().top-offset);
    queuePosition();
  }
  at("smaller").onclick=()=>{size=sizes[sizes.indexOf(size)-1];applyStyle(true);};
  at("larger").onclick=()=>{size=sizes[sizes.indexOf(size)+1];applyStyle(true);};
  at("plain").onclick=()=>{plain=!plain;applyStyle(true);};
  at("spacing").onclick=()=>{spacing=!spacing;applyStyle(true);};
  at("defaults").onclick=()=>{size=100;plain=spacing=false;applyStyle(true);};

  const library=at("library"), phrase=at("phrase"), results=at("matches");
  const normalized=s=>s.toLowerCase().replace(/\s+/g," ").trim();
  const chapterPages=pages.filter(p=>/^Chapter \d+$/i.test(p.section));
  const matches=(page,terms)=>{
    if(!page.text) {
      const parts=Array.from(page.node.children)
        .filter(el=>!el.matches("nav, details.worked")).map(el=>el.textContent);
      page.text=normalized(parts.join(" "));
    }
    return terms.every(t=>page.text.includes(t));
  };
  function search() {
    const q=normalized(phrase.value);
    const label=q.match(/^(?:p(?:age)?\.?\s*)?(\d+|[ivx]+)$/);
    const unit=q.match(/^(ch(?:apter)?|lab(?:oratory)?)\.?\s*0*(\d+)$/);
    let list;
    if (q==='highlights')list=pages.filter(p=>p.node.classList.contains('marked'));
    else if (!q) list=chapterPages;
    else if (label) list=pages.filter(p=>p.folio===label[1]);
    else if (unit) {
      const prefix=(unit[1][0]==="c"?"Chapter ":"Lab ")+String(+unit[2]).padStart(2,"0");
      list=pages.filter(p=>p.section===prefix || p.section.startsWith(prefix+" /"));
    } else {
      const terms=q.split(" ");
      list=pages.filter(p=>matches(p,terms));
      list.sort((a,b)=>Number(normalized(b.title).includes(q))-Number(normalized(a.title).includes(q)));
    }
    at("match-count").textContent=!q ? "Chapters" : list.length ?
      list.length+(list.length===1?" result":" results")+" · Enter opens the first" :
      "No results. Try Lab 7, Chapter 3 or a shorter phrase.";
    const rows=document.createDocumentFragment();
    for (const p of list) {
      const link=document.createElement("a");
      link.href="#"+p.id;
      const label=document.createElement("span"), number=document.createElement("span");
      label.textContent=(p.section ? p.section+" · " : "")+p.title;
      number.textContent="p. "+p.folio;
      link.append(label,number);
      rows.append(link);
    }
    results.replaceChildren(rows);
    results.scrollTop=0;
  }
  at("browse").onclick=()=>{
    phrase.value="";
    search();
    library.showModal();
    phrase.focus();
  };
  phrase.addEventListener("input",search);
  at("book-search").onsubmit=e=>{
    e.preventDefault();
    results.querySelector("a")?.click();
  };
  library.addEventListener("click",e=>{
    const link=e.target.closest("a");
    if(!link || e.ctrlKey || e.metaKey || e.shiftKey) return;
    library.close();
    if(link.hash && byId.has(link.hash.slice(1))) {
      const dest=byId.get(link.hash.slice(1)).node;
      dest.tabIndex=-1;
      dest.focus({preventScroll:true});
    }
  });
  at("display").onclick=()=>at("settings").showModal();
  document.querySelectorAll("[data-close]").forEach(b=>b.onclick=()=>b.closest("dialog").close());
  document.querySelectorAll("main figure img").forEach(image=>{
    const open=document.createElement("button");
    open.className="enlarge";
    open.textContent="Enlarge figure";
    open.setAttribute("aria-haspopup","dialog");
    open.onclick=()=>{
      const copy=image.cloneNode();
      copy.removeAttribute("id");
      at("diagram").querySelector(".zoom").replaceChildren(copy);
      at("diagram").showModal();
      at("diagram").querySelector(".zoom").scrollTo(0,0);
    };
    image.after(open);
  });
  bar.querySelector(".reading-controls").hidden=false;
  bar.querySelector(".meter").hidden=false;
  function measureText() {
    const pref=read("hfse-access-reader")||{};
    at("width").value=["34","43","52"].includes(pref.width)?pref.width:"43";
    at("contrast").setAttribute("aria-pressed",String(!!pref.contrast));
    function apply(){
      const contrast=at("contrast").getAttribute("aria-pressed")==="true";
      at("reading").style.maxWidth=at("width").value+"rem";
      document.documentElement.classList.toggle("strong-ink",contrast);
      write("hfse-access-reader",{contrast,width:at("width").value});
    }
    at("width").onchange=()=>{
      const node=current?.node,y=node?.getBoundingClientRect().top;
      apply();if(node)window.scrollBy(0,node.getBoundingClientRect().top-y);
    };
    at("contrast").onclick=()=>{at("contrast").setAttribute("aria-pressed",String(at("contrast").getAttribute("aria-pressed")!=="true"));apply()};
    apply();
  }
  measureText();
  at("speak").hidden=!("speechSynthesis" in window);
  at("speak").onclick=()=>{
    if(speechSynthesis.speaking){speechSynthesis.cancel();at("speak").textContent="Read page aloud";return}
    const speech=new SpeechSynthesisUtterance(current.node.innerText);
    speech.lang="en";speech.onend=speech.onerror=()=>at("speak").textContent="Read page aloud";
    at("settings").close();at("speak").textContent="Stop reading";speechSynthesis.speak(speech);
  };
  window.addEventListener("pagehide",()=>window.speechSynthesis?.cancel());
  at("mark-page").onclick=()=>{
    const saved=read("hfse-marked")||{};
    if(saved[current.id])delete saved[current.id];else saved[current.id]=current.title;
    if(write("hfse-marked",saved)){
      current.node.classList.toggle("marked",!!saved[current.id]);announce(saved[current.id]?"Page highlighted.":"Highlight removed.");
    }else announce("Browser storage unavailable.");
  };
  const marked=read("hfse-marked")||{};
  for(const page of pages)page.node.classList.toggle("marked",!!marked[page.id]);
  at("marks").onclick=()=>{phrase.value="highlights";search()};
  applyStyle(false);
  measure();
  if (window.ResizeObserver) new ResizeObserver(measure).observe(bar);
  window.addEventListener("resize",measure);
  window.addEventListener("scroll",queuePosition,{passive:true});
  window.addEventListener("pageshow",queuePosition);
  at("reading").addEventListener("toggle",queuePosition,true);
})();
