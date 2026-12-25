"""Build matching print and browser worksheets from the chapter problems."""
from html import escape
from course import ROOT, TITLE, LABS, lines
from guided import AUTHOR, IDENTITY
from opening import FRONT
from study import problems, PROBLEM_LABS, REVIEW_LABS, is_exercise


def prompts_by_item():
    rows = [row.split("|") for row in lines("modules/workbook.txt").splitlines()]
    if any(len(row) != 4 or not all(s.strip() for s in row) for row in rows):
        raise ValueError("Each worksheet needs a key and three questions")
    if [row[0] for row in rows] != list(problems()):
        raise ValueError("The worksheet order must follow the book")
    return {key: steps for key, *steps in rows}


def publish(pages):
    cases = problems()
    prompts = prompts_by_item()
    locations = [(i, title) for i, (tag, title, _) in enumerate(pages, 1) if is_exercise(tag)]
    results = []
    for sheet, (key, (i, title)) in enumerate(zip(cases, locations, strict=True), 3):
        if cases[key][0] != title:
            raise ValueError(f"Check the location of exercise {key}")
        numbers = REVIEW_LABS[int(key[1:])-1] if key.startswith("R") else PROBLEM_LABS[int(key)-1]
        results.append((key, title, i-FRONT, i, ",".join(map(str, numbers)), sheet))
    write_pdf(cases, prompts, results)
    write_browser(cases, prompts, results)


def write_pdf(cases, prompts, results):
    from reportlab.pdfgen.canvas import Canvas
    from reportlab.lib.utils import simpleSplit
    from reportlab.lib.colors import HexColor
    output = ROOT / "textbook/design-workbook.pdf"
    c=Canvas(str(output),pagesize=(595,842),pageCompression=1,invariant=1)
    c.setTitle(TITLE+' | Design Workbook')
    c.setAuthor(AUTHOR)
    c.setSubject("Thirty engineering problems for individual or small-group work")
    c.setCreator("ReportLab")
    ink='#142120'
    teal='#144c4c'
    muted='#485958'
    def text(x,y,s,face="Times-Roman",size=12.5,col=ink,right=False):
        c.setFillColor(HexColor(col))
        c.setFont(face,size)
        length=c.stringWidth(s,face,size)
        assert y>=29 and y<810 and (x-length>=49 if right else x+length<=546),(x,y,s)
        (c.drawRightString if right else c.drawString)(x,y,s)
    def wrap(y,s,size=12.5,lead=16,face="Times-Roman",col=ink):
        for line in simpleSplit(s,face,size,486):
            text(54,y,line,face,size,col)
            y-=lead
        return y
    def rule(y,col=teal,lw=.75,x1=54,x2=541):
        c.setStrokeColor(HexColor(col))
        c.setLineWidth(lw)
        c.line(x1,y,x2,y)
    def frame(label,n):
        c.bookmarkPage('p'+str(n))
        text(54,799,label.upper(),"Helvetica-Bold",9,teal)
        text(541,799,"DESIGN WORKBOOK","Helvetica",9,muted,True)
        rule(788)
        rule(51,'#839593',.45)
        text(54,34,AUTHOR+"    /    "+TITLE,'Times-Italic',9.3,muted)
        if n>2:
            text(476,34,'Contents','Helvetica',9,teal,True)
            c.linkRect('','p2',(420,27,484,45),relative=0,thickness=0)
        text(541,34,str(n),"Helvetica-Bold",9,teal,True)
    def head(s,y):
        text(54,y,s,'Helvetica-Bold',12,teal)
    c.bookmarkPage('p1')
    c.addOutlineEntry('Design Workbook','p1')
    text(54,773,TITLE.upper(),'Helvetica-Bold',11,teal)
    rule(750,teal,1.2)
    text(54,681,'Design Workbook','Times-Roman',44)
    text(54,644,'Twenty-five chapter problems and five cumulative reviews','Times-Italic',17,teal)
    text(54,587,AUTHOR,'Times-Bold',17)
    for j,v in enumerate(IDENTITY[1:4]):text(54,562-18*j,v,'Times-Roman',12)
    head('How to use these sheets',455)
    y=wrap(429,'Each problem occupies one page. Use the printed page number in the contents to locate its full discussion in the textbook. The laboratory numbers on a sheet identify the records you need. You can use the printed records or the companion laboratory in a browser.')
    y=wrap(y-9,'Make a prediction first. Show the calculation or trace that would allow another reader to check your work. State which assumption your conclusion needs. When a problem changes the conditions of a lab, label the additional results as calculations or proposed tests.')
    head('When you compare answers',y-22)
    y=wrap(y-47,'Mark the first step where your reasoning and the worked solution differ. Decide whether the difference comes from a unit, an event order, a starting value or an assumption. If two decisions are defensible, state what evidence would distinguish them.')
    text(54,147,'Name','Helvetica',10,muted)
    rule(144,'#849290',.55,94,540)
    text(54,111,'Course or group','Helvetica',10,muted)
    rule(108,'#849290',.55,138,540)
    text(54,53,'Copyright © 2026 Ali Al Bataineh','Times-Roman',10.5,muted)
    text(541,53,'Companion to the December 2026 textbook','Times-Roman',10.5,muted,True)
    c.showPage()
    frame('Contents',2)
    c.addOutlineEntry('Contents','p2')
    text(54,745,'Problems and reviews','Times-Roman',25)
    for x,s in [(54,'Item'),(110,'Problem'),(470,'Book'),(540,'Sheet')]:
        text(x,710,s,'Helvetica-Bold',10,teal,x>200)
    rule(700)
    for j,(key,title,pg,idx,ns,wp) in enumerate(results):
        y=683-j*20.7
        face='Times-Bold' if key[0]=='R' else 'Times-Roman'
        text(54,y,key,'Helvetica-Bold',9.5,teal)
        assert c.stringWidth(title,face,11.7)<334,title
        text(110,y,title,face,11.7)
        text(470,y,str(pg),'Helvetica',10,muted,True)
        text(540,y,str(wp),'Helvetica-Bold',10,teal,True)
        c.linkRect('','p'+str(wp),(51,y-4,541,y+13),relative=0,thickness=0)
        if key[0]=='R' and key!='R5':rule(y-6,'#9dafae',.4)
    text(54,62,'R marks a cumulative review. The Book column uses the printed page numbers in the textbook.','Times-Italic',10.5)
    c.showPage()
    for key,title,pg,idx,ns,wp in results:
        kind='Part '+key[1:]+'   /   Cumulative review' if key[0]=='R' else 'Chapter '+key+'   /   Design problem'
        frame(kind,wp)
        c.addOutlineEntry(key+'   '+title,'p'+str(wp))
        y=wrap(746,title,23.5,27)
        text(54,y-9,'LAB RECORDS    '+ '   ·   '.join(f'{int(n):02}' for n in ns.split(',')),'Helvetica-Bold',9.5,teal)
        text(541,y-9,'Textbook page '+str(pg),'Helvetica',10,muted,True)
        y-=40
        parts=cases[key][1:]
        for part in parts[:parts.index('## Worked solution')]:
            y=wrap(y,part)-7
        y-=12
        for j,step in enumerate(prompts[key],1):
            step_lines=simpleSplit(step,"Helvetica-Bold",11,460)
            text(54,y,str(j)+'.','Helvetica-Bold',11,teal)
            for s in step_lines:
                text(74,y,s,'Helvetica-Bold',11,teal)
                y-=14
            y-=15
            for _ in range(4):
                rule(y,'#99aba9',.45,74,541)
                y-=24
            y-=10
        assert y>=54,(key,y)
        text(54,73,'Name','Helvetica',9,muted)
        rule(71,'#849290',.5,91,345)
        text(379,73,'Date','Helvetica',9,muted)
        rule(71,'#849290',.5,410,540)
        c.showPage()
    c.save()


def write_browser(cases, prompts, results):
    options = []
    sections = []
    for j, (key, title, pg, idx, ns, sheet) in enumerate(results):
        review = key.startswith("R")
        label = "Part " + key[1:] + " review" if review else "Chapter " + str(int(key))
        options.append(f'<option value="item-{key}">{label} · {escape(title)}</option>')
        parts = cases[key][1:]
        situation = "".join(f"<p>{escape(t)}</p>" for t in parts[:parts.index("## Worked solution")])
        records = "".join(
            f'<a href="../Start%20Here.html#lab-{n:02}" target="_blank" rel="noopener">'
            f'Lab {n:02} · {escape(LABS[n]["title"])} ↗</a>'
            for n in map(int, ns.split(","))
        )
        answers = "".join(
            f'<label for="q-{key}-{k}"><b>{k}.</b> {escape(step)}</label>'
            f'<textarea id="q-{key}-{k}" autocomplete="off" rows="3"></textarea>'
            for k, step in enumerate(prompts[key], 1)
        )
        moves = []
        for offset, name in [(-1, "← Previous sheet"), (1, "Next sheet →")]:
            if 0 <= j+offset < len(results):
                target = results[j+offset][0]
                moves.append(f'<a href="#item-{target}">{name}</a>')
        sections.append(f"""<section id="item-{key}" aria-labelledby="title-{key}">
<div class="meta">{label} &nbsp; / &nbsp; Workbook page {sheet}</div>
<h2 tabindex="-1" id="title-{key}">{escape(title)}</h2>
{situation}
<div class="records"><h3>Lab records</h3>{records}</div>
{answers}
<div class="check"><h3>Check your reasoning</h3>
<p>Find the first step where your answer differs. Did you use the same units, starting conditions and order of events?</p>
<a href="book.html#s{idx}" target="_blank" rel="noopener">Compare with the worked solution · Textbook page {pg} ↗</a></div>
<nav aria-label="Move between sheets">{''.join(moves)}</nav></section>""")
    content = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Student workbook · {TITLE}</title><meta name="author" content="{escape(AUTHOR)}">
<link rel="icon" href="data:,"><link rel="stylesheet" href="../webapp/workbook.css">
<script defer src="../webapp/display.js"></script><script defer src="../webapp/study.js"></script><script defer src="../webapp/workbook.js"></script></head>
<body><a class="skip" href="#sheets">Skip to exercises</a>
<header><div class="wrap"><a href="../index.html">← Course home</a>
<a href="book.html" target="_blank" rel="noopener">Textbook ↗</a>
<a class="pdf" download href="design-workbook.pdf">Download workbook PDF</a><button id="theme" type="button" aria-pressed="false" hidden>Dark mode</button></div></header>
<main class="wrap"><aside><p class="meta">Companion to the textbook</p><h1>Student workbook</h1>
<p class="byline">{escape(AUTHOR)}</p>
<p>Choose a problem and make a prediction. Use the lab records to test it. Open the textbook to check your reasoning.</p>
<div id="controls" hidden><label for="choose">Choose a sheet</label><select id="choose">{''.join(options)}</select>
<p id="hint"><label><input type="checkbox" id="remember"> Save drafts in this browser</label> Choose this on a personal device. Export answers before changing devices. <a href="../studio.html#worksheets">Sheets 31–60</a></p>
<button type="button" id="save" aria-describedby="hint">Save my answers (.txt)</button>
<output id="message" aria-live="polite"></output></div>
<noscript>All sheets appear below. Copy your notes before leaving or print the PDF. Saving a text file requires JavaScript.</noscript>
<p class="note">Links marked ↗ open in a new tab.</p></aside>
<div id="sheets">{''.join(sections)}</div></main></body></html>"""
    (ROOT / "textbook/workbook.html").write_bytes((content + "\n").encode())
