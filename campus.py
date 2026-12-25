"""Build the static course directory and a vector cover from the teaching records."""
from html import escape
import json
import re
from course import ROOT, TITLE, SUBTITLE, CHAPTERS, LABS, lines
from guided import AUTHOR, IDENTITY, LINKS, records


def cover():
    samples=records(50)[5]["rows"]
    traces=[]
    for k,label in enumerate(("Ready","Pulse"),1):
        base=315+54*k
        pts=[]
        for i,row in enumerate(samples):
            y=base-28*row[k]
            pts.extend([f"{40+24*i},{y}",f"{64+24*i},{y}"])
        traces.append(f'<text x="40" y="{base-37}" font-size="12">{label}</text><polyline points="{" ".join(pts)}" stroke="#142e32" stroke-width="2" fill="none"/>')
    guides="".join(f'<path d="M{40+24*k} 337v91" stroke="#b9d6cc" stroke-width=".7"/>' for k in range(13))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="362" height="520" viewBox="0 0 362 520">
<title>{TITLE} by {AUTHOR}</title><desc>Lab 50, setting 5. Twelve ready samples produce pulses at edges 1 and 8.</desc>
<rect width="362" height="520" fill="#fbf8ed"/><rect width="13" height="520" fill="#103f41"/>
<rect x="13" width="4" height="520" fill="#d88749"/><path d="M40 54H328M40 458H328" stroke="#111"/>
<g fill="#0c1717" font-family="Arial,sans-serif"><text x="40" y="39" letter-spacing="2" font-size="11">LABORATORY TEXTBOOK</text>
<g font-family="Georgia,serif" font-size="35"><text x="39" y="106">Hardware and</text><text x="39" y="148">Firmware Security</text><text x="39" y="190">Engineering</text></g>
<g font-size="15"><text x="40" y="233">From Digital Logic to Advanced</text><text x="40" y="255">Embedded Security Through</text><text x="40" y="277">Virtual Laboratories</text></g>
{guides}{"".join(traces)}
<text x="40" y="444" font-size="10.5">Lab 50   /   x = 5   /   Clock edges 0 to 11</text>
<text x="40" y="489" font-size="17">{AUTHOR}</text></g></svg>"""


def publish_site():
    from teaching import bundle, COURSE_KIT
    from casebook import items, linked
    page_map={key:int(no) for no,key in re.findall(r'<a id="s(\d+)"></a>\s*(?:<a id="lesson-\d+"></a>\s*)?# ([^\n]+)',lines("textbook/book.md"))}
    def locate(prefix):
        return next(v for k,v in page_map.items() if k.startswith(prefix))
    book="textbook/book.html"
    desk="Start%20Here.html#lab-"
    chapters=[]
    for i,c in CHAPTERS.items():
        rows=[]
        for n in c["labs"]:
            l=LABS[n]
            lookup=escape(f"lab {n:02} {l['control']} {l['problem']} {l['method']} {l['metric']} {l['title']}",quote=True)
            rows.append(f'<li data-index="{lookup}"><a class="lab" href="{desk}{n:02}"><span>{n:02}</span>{escape(l["title"])}</a><a class="read" href="{book}#s{locate(f"Lab {n:02} ")}" aria-label="Read the procedure for Lab {n:02}">Procedure</a></li>')
        chapters.append(f"""<article id="ch{i}" data-chapter="{escape(c['title']+' '+c['goal']+' chapter '+str(i))}"><div><small>Chapter {i:02}</small>
<h3><a href="{book}#s{page_map[f'Chapter {i:02}']}">{escape(c['title'])}</a></h3><p>{escape(c['goal'])}</p><a class="sheet" href="textbook/workbook.html#item-{i:02}">Chapter {i} worksheet →</a>{f' <a class="sheet" href="textbook/workbook.html#item-R{i//5}">Part {i//5} review →</a>' if i%5==0 else ''}</div><ul>{''.join(rows)}</ul></article>""")
    from studio import material
    extended,models,_=material()
    for chapter in extended:
        i=chapter["id"]
        rows=[]
        for n in chapter["labs"]:
            lab=models[n-61]
            lookup=escape(" ".join(lab[k] for k in ("title","rule","metric","control","context")),quote=True)
            rows.append(f'<li data-index="{lookup}"><a class="lab" href="studio.html#lab-{n}"><span>{n}</span>{escape(lab["title"])}</a><a class="read" href="textbook/volume-two.html#lab{n}" aria-label="Read the procedure for Lab {n}">Procedure</a></li>')
        chapters.append(f"""<article id="ch{i}" data-chapter="{escape(chapter['title']+' '+chapter['goal']+' chapter '+str(i))}"><div><small>Chapter {i} · Volume II</small>
<h3><a href="textbook/volume-two.html#ch{i}">{escape(chapter['title'])}</a></h3><p>{escape(chapter['goal'])}</p><a class="sheet" href="studio.html#chapter-{i}">Chapter guide →</a></div><ul>{''.join(rows)}</ul></article>""")
    identity="".join(f'<p><a href="{LINKS[t]}">{escape(t)}</a></p>' if t in LINKS else f'<p>{escape(t)}</p>' for t in IDENTITY[1:])
    projects="".join(f'<li><a href="{book}#s{locate(f"Project {i} ")}">{escape(t)}</a></li>' for i,t in enumerate(re.findall(r'^## \d\. (.*)$',lines("capstone/README.md"),re.M),1))
    from studio import publish as publish_studio
    publish_studio()
    count=sum(len(json.loads(lines("assessments/"+f+".json"))) for f in ("bank","studio"))
    projects+="".join(f'<li><a href="studio.html#project-{i}">{escape(row.split("|")[0])}</a></li>' for i,row in enumerate(lines("modules/practica.txt").splitlines(),6))
    ref_page=min(map(int,re.findall(r'<a id="s(\d+)"></a>\s*# Reading guide',lines("textbook/book.md"))))
    field={t:title for t,title,_ in items() if linked(t)}
    case_links="".join(f'<li><a href="{book}#s{locate(t)}">{escape(title)}</a></li>' for t,title in field.items() if t.startswith("Field case"))
    more_links="".join(f'<li><a href="{book}#s{locate(t)}">{escape(title)}</a></li>' for t,title in field.items() if t.startswith("Design challenge"))
    site=f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="author" content="{AUTHOR}"><meta name="description" content="{SUBTITLE}. A free textbook with 90 browser laboratories.">
<title>{TITLE}</title><link rel="icon" href="data:,"><link rel="stylesheet" href="webapp/campus.css"><script defer src="webapp/display.js"></script><script defer src="webapp/campus.js"></script></head>
<body><a class="skip" href="#course">Skip to the course</a>
<header><div class="wrap bar"><a class="brand" href="#top"><svg width="38" height="38" viewBox="0 0 38 38" aria-hidden="true"><rect width="38" height="38" fill="#124e4e"/><path d="M4 24h6V13h6v11h6V13h6v11h6" fill="none" stroke="#f8f7ed" stroke-width="2"/></svg>Embedded systems</a>
<nav aria-label="Course"><a href="studio.html">My study desk</a><a href="#course">Chapters &amp; labs</a><a href="#applications">Cases</a><a href="experiments.html">Visual experiments</a><a href="instructor/index.html">Instructors</a><a href="#setup">Setup</a><a href="#author">Author</a><button id="theme" type="button" aria-pressed="false" hidden>Dark mode</button></nav></div></header>
<main id="top"><section class="wrap hero"><div><small>Open textbook and virtual laboratory</small>
<h1>Hardware and<br> Firmware Security<br> Engineering</h1><p class="subtitle">{SUBTITLE}</p><p>By <a href="#author">{AUTHOR}</a></p>
<a id="return" hidden data-pages="{max(page_map.values())}" href="{book}">Return to bookmark</a>
<div class="actions"><a class="primary" href="{book}#s1">Read online <span>→</span></a><a class="secondary" href="{desk}01">Start Lab 01 <span>→</span></a><a class="secondary" href="textbook/workbook.html">Student workbook <span>→</span></a></div>
<div class="files"><a href="studio.html">Study desk</a><a href="studio.html#board">Virtual board</a><a href="textbook/volume-two.html">Volume II</a><a href="{book}#s3">Contents</a><a href="{book}#s{locate('Subject index')}">Index</a><a download href="textbook/book.pdf">Textbook PDF</a><a download href="textbook/design-workbook.pdf" aria-label="Download student workbook PDF, 32 pages">Workbook PDF</a><a download href="textbook/book.epub">EPUB</a><a download href="textbook/book.md">Markdown</a></div>
<form id="quick" role="search" aria-label="Course" hidden>
<label for="query">Find a chapter or lab</label>
<div><input id="query" type="search" autocomplete="off" placeholder="Try Lab 7, Chapter 3 or parity"><button type="submit">Search</button></div>
</form></div>
<div class="shelf"><img src="webapp/cover.svg" alt="Textbook cover with the ready and pulse traces from Lab 50" width="362" height="520"></div></section>
<div class="counts"><div class="wrap"><span><b>30</b> chapters</span><span><b>90</b> virtual labs</span><span><b>{count}</b> questions</span><span><b>10</b> capstones</span></div></div>
<nav class="shortcuts wrap" aria-label="Study shortcuts"><a href="{book}#s{locate('Getting started')}">Your first session</a><a href="{book}#s{locate('Chapter 01')}">Start Chapter 1</a><a href="#routes">Study paths</a><a href="#course">Browse all labs</a><a href="#projects">Capstones</a><a href="https://github.com/aalbata/hardware-firmware-security-engineering/releases/latest/download/hardware-firmware-security-engineering.zip">Full course ZIP ↓</a></nav>
<section class="wrap section" id="studio"><small>Engineering studio</small><h2>Continue your course</h2>
<div class="paths"><div><h3>Plan a session</h3><p>Choose a chapter, check your starting point and revisit missed questions.</p><a href="studio.html">Open my study desk →</a></div>
<div><h3>Follow a sensor reading</h3><p>Step through the virtual board. Compare two firmware policies and interrupt the power.</p><a href="studio.html#board">Run the board →</a></div>
<div><h3>Read Volume II</h3><p>Explore Chapters 26–30, Labs 61–90 and nineteen applied cases.</p><a href="textbook/volume-two.html">Read online</a> · <a download href="textbook/volume-two.pdf">PDF</a> · <a href="studio.html#worksheets">All sheets</a></div></div></section>
<section id="applications" class="wrap section"><small>Apply the ideas</small><h2>Engineering case studies</h2>
<p>Follow a decision from a published engineering record to a classroom problem. Each case separates the original evidence from the assumptions used in the exercise.</p>
<div class="paths resources"><div><h3>Six documented cases</h3><ol>{case_links}</ol><a href="studio.html#cases">All 25 cases →</a></div>
<div><h3>Visual experiments</h3><p>Step through a processor update, move code between memory regions or compare a measured edge with a timing limit.</p>
<a href="experiments.html">Explore nine experiments →</a><h3>Museum audio guide</h3><p>Five connected exercises take a museum team from its first recording to a decision about replacing every guide.</p><a href="{book}#s{locate('Museum 1 ')}">Read the case</a> &nbsp; <a href="textbook/museum-worksheets.pdf" download>Worksheets PDF</a></div>
<div><h3>Design challenges</h3><ol>{more_links}</ol><p><a href="{book}#s{locate('Case studies')}">Case directory →</a></p></div></div></section>
<section id="teaching" class="wrap section split"><div><small>For instructors</small><h2>Plan a class</h2><p>Teach a complete semester or select six sessions. Each week includes a demonstration, a sample submission and an exit question.</p>
<a href="instructor/index.html">Open the teaching guide →</a></div>
<div><h3>Classroom materials</h3><p><a href="instructor/slides.html">Lecture slides and speaker notes</a></p><p><a href="instructor/teaching-guide.pdf" download>Teaching guide PDF</a></p><p><a href="instructor/museum-audio-guide.pdf" download>Museum exercises and solutions PDF</a></p><p>{COURSE_KIT}</p><p>The kit includes the offline reader and lab replay. For Python and simulator work, use the full course ZIP.</p></div></section>
<section id="routes" class="wrap section"><small>Learning pathways</small><h2>Where would you like to begin?</h2>
<div class="paths"><div><h3>First steps with bits</h3><p>A visitor requests a valid temperature setting. Should it change? Compare cases 3 and 7, then build the rule from logic gates.</p><a href="#ch1">Chapters 1–5 →</a></div>
<div><h3>Recover a failed update</h3><p>Follow a candidate image through two storage slots. Interrupt a trial and identify the first step that changes the restart decision.</p><a href="#ch13">Chapters 13–15 →</a></div>
<div><h3>Evaluate the evidence</h3><p>Separate samples from assumptions. Test a fault detector, compare independent decisions and write a recommendation for the class.</p><a href="#ch16">Chapters 16–25 →</a></div></div></section>
<section id="course" class="wrap section" tabindex="-1" aria-labelledby="directory-title"><small>Course directory</small><h2 id="directory-title">Chapters and laboratories</h2><p>Choose a chapter to read or a lab to explore its recorded settings. Replay works without installation. Use the Python workbench for Labs 01–60 and studio.py for Labs 61–90.</p>
<div class="finder"><label for="find">Search by topic, chapter or lab number</label><div><input id="find" type="search" autocomplete="off"><button id="reset">Clear</button></div><output id="total" for="find" aria-live="polite">30 chapters · 90 laboratories</output></div>
<div id="directory">{''.join(chapters)}</div><p id="none" hidden>No matching lab. Try a number such as 37, or a topic such as parity.</p></section>
<section class="wrap section split" id="projects"><div><small>Integration</small><h2>Capstone projects</h2><p>Use the briefs to plan your tests before consulting the worked decisions. Each project has a 20-mark rubric.</p></div><ol>{projects}</ol></section>
<section class="wrap section" id="setup"><small>Study guide</small><h2>Installation and troubleshooting</h2>
<details><summary>How do I find a page or change the text size?</summary>
<p>In the <a href="{book}#s1">online textbook</a>, use <strong>Find in book</strong> to search by topic, chapter, lab or printed page number. Choose <strong>Display</strong> to adjust the typeface, text size, line spacing or dark mode.</p>
<p>Choose <strong>Bookmark</strong> to save one page in this browser. Open <strong>Find in book</strong> to return to it. Saving a different page replaces the previous bookmark. These settings stay on this device when browser storage is available.</p></details>
<details open><summary>Study in your browser or offline</summary><p>Open <a href="{desk}01">Lab 01</a>, choose Field guide, then Experiment. Select x = 3 and Run experiment. In Raw observations, find case 3. Required is 0 and accepted is 1. Compare x = 7 to remove the extra grant.</p><p>For offline use, extract the entire course ZIP and open Start Here.html. Keep webapp, firmware and textbook beside it. Use Save notes to keep a copy of your observations. Storage is local to this browser.</p></details>
<details><summary>Use the student workbook</summary><p>Each of the 25 chapters has one design problem. After every five chapters, a review connects several labs. Follow a worksheet link in the course directory or <a href="textbook/workbook.html">open the workbook</a>. Save your answers as a text file before closing the tab. The textbook gives the worked solutions.</p><p>For paper work, <a download href="textbook/design-workbook.pdf">download the 32-page student workbook (PDF)</a>. Page 2 lists the sheets and the corresponding printed textbook pages. In the extracted ZIP the file is in the textbook folder.</p></details>
<details><summary>Run the models with Python</summary><p>Install 64-bit Python 3.12. In a terminal beside lab.py, run <code>python start.py --check</code>. The first setup needs internet access or prepared wheels. Look for ready set to true. Run <code>python start.py</code> and leave the terminal open. Stop with Ctrl+C.</p><p>On macOS or Linux use python3.12. See the <a href="{book}#s10">live setup</a> and <a href="{book}#s12">Python primer</a>.</p></details>
<details><summary>Recover a missing chart or installation</summary><p>If replay is blank, confirm that you extracted the whole folder and that webapp/records.js is present. Open the corresponding procedure in the directory for a text alternative. If Windows opens the Store, try <code>py -3.12 --version</code>. For a busy port use <code>.\\.venv\\Scripts\\python.exe lab.py serve --port 0</code> and open the printed local address.</p></details>
<details><summary>What do the experiments establish?</summary><p>The logger is fictional. Browser replay shows supplied records. The Python workbench runs teaching models, library checks and analyses of the supplied image. Board emulator and hardware description simulations are separate exercises. None of these results measure a physical device.</p></details></section>
<section class="wrap section split" id="author"><div><small>Author</small><h2>{AUTHOR}</h2>{identity}</div>
<div><small>Sources and attribution</small><h3>How to cite the course</h3><p>Al Bataineh, A. <cite>{TITLE}. {SUBTITLE}.</cite> 2026.</p>
<p><a href="{book}#s{ref_page}">Reading guide and sources</a></p><p><a download href="CITATION.cff">Download citation metadata</a> · <a href="LICENSE" download>MIT license</a></p></div></section>
</main><footer><div class="wrap bar">Hardware and Firmware Security Engineering <a href="#top">Back to top ↑</a></div></footer></body></html>"""
    (ROOT/"index.html").write_bytes((site+"\n").encode())
    (ROOT/"webapp/cover.svg").write_bytes((cover()+"\n").encode())
    (ROOT/".nojekyll").write_bytes(b"")
    bundle()


if __name__=="__main__":
    publish_site()
