"""Publish classroom resources from the book, dated evidence and verified lab records."""
from html import escape as h
import json
from course import ROOT, LABS, TITLE, lines
from guided import AUTHOR, records
from models import update
from casebook import TOPICS, linked

BASE=ROOT/"instructor"
SHORT=(1,3,5,9,13,16)
SCENES=("gates","cpu","memory","edge","restart","clock","clip","versions","vote")
def weeks():
    rows=[row.split("|") for row in lines("modules/teaching.txt").splitlines()]
    assert [int(row[3]) for row in rows]==list(range(1,17))
    for row in rows:
        assert len(row)==14 and row[4] in SCENES
    return rows


def write(file,s):
    (ROOT/file).write_bytes((s.strip()+"\n").encode())


def experiment_page(P):
    connections={}
    for i,(chapter,scene) in enumerate(TOPICS,1):
        n=next(j for j,(t,*_) in enumerate(P,1) if t.startswith(f"Field case {i} ") and t.endswith("Record"))
        connections[scene]=dict(url=f"textbook/book.html#s{n}",title=f"Field case {i}")
    for scene,ch in (("gates",1),("cpu",4),("vote",22)):
        n=next(j for j,(t,*_) in enumerate(P,1) if t==f"Chapter {ch:02}")
        connections[scene]=dict(url=f"textbook/book.html#s{n}",title=f"Chapter {ch}")
    cuts=[[update(i,m==1,m!=2)[-1] for i in range(8)] for m in range(3)]
    write("experiments.html",f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Visual experiments</title>
<meta name="author" content="{AUTHOR}"><link rel="icon" href="data:,"><link rel="stylesheet" href="webapp/campus.css"><link rel="stylesheet" href="webapp/experiments.css">
<script defer src="webapp/display.js"></script><script defer src="webapp/experiments.js"></script></head>
<body><a class="skip" href="#experiment">Skip to experiment</a>
<header><div class="bar wrap"><a href="index.html" class="brand">Course home</a>
<nav aria-label="Study"><a id="read" href="textbook/book.html" target="_blank" rel="noopener">Textbook</a><a id="lab" data-base="Start%20Here.html#lab-" href="Start%20Here.html" target="_blank" rel="noopener">Laboratory</a><button id="theme" type="button" aria-pressed="false" hidden>Dark mode</button></nav></div></header>
<main class="wrap" id="experiment"><div class="topic"><label for="topic">Visual experiments</label><select id="topic"></select></div>
<noscript>To vary the controls, enable JavaScript. The textbook includes printable versions of the field cases.</noscript>
<h1 id="heading"></h1><p id="intro"></p>
<div class="demo"><div><h2>Conditions</h2><div id="controls"></div><div class="controls"><button id="reset">Reset</button><button id="export" class="primary">Save observations</button></div>
<p>Use the arrow keys to change a slider. Each display has a text record. Save your observations before changing experiments.</p></div>
<div><div id="plot"></div><p role="status" id="conclusion"></p><div class="scroll" tabindex="0" role="region" aria-label="Recorded values"><table id="log"></table></div></div></div>
<div id="exercise"><h2>Check your reasoning</h2><p id="task"></p><div id="answers"></div>
<p role="status" id="reply"></p><button id="hint">Show a hint</button><p role="status" id="clue"></p></div>
<p>These are teaching models. The restart display uses Lab 37 results. The edge comparison uses published or manually entered readings. No instrument connects to this page. Links marked ↗ open in a new tab.</p></main>
<script type="application/json" id="restart-values">{json.dumps(cuts)}</script><script type="application/json" id="connections">{json.dumps(connections)}</script></body></html>""")


ROUTE=[
("A six-week course",[
("Week 1. Define a correct write","Read Chapters 1 and 2. Use Lab 01 and the permission experiment. Require one permitted request and one rejected request. Students should be able to identify an incorrect decision in an eight-row trace."),
("Week 2. Follow the stored byte","Introduce binary fields and the difference between memory and a private register from Chapters 3 and 4. Use Lab 10. Students trace both task orders and justify a way to preserve both changes."),
("Week 3. Separate bytes from edges","Use Chapters 8 and 9, Lab 19 and Field case 2. Introduce the two-wire convention before comparing the published cursor readings. Ask which conclusion requires a voltage trace."),
("Week 4. Recover a confirmed image","Introduce the storage model in Chapter 6 and authenticity in Chapter 14. Use Chapter 15, Lab 37 and Field case 6. Submit one successful and two unsuccessful restart histories."),
("Week 5. Challenge a vote","Use Chapters 20 and 22 with Lab 54. Define the fault mask and the intended bit first. Require a case in which a changed bit is masked and one in which agreement is wrong."),
("Week 6. Defend a decision","Use Chapter 25 and Lab 60. Give each group a known limitation, then ask what observation could remove it. Adapt the Project 5 rubric to the evidence collected in these six sessions.")]),
("Marking an engineering notebook",[
("A ten-point scale","Use the same five dimensions across all 16 weekly submissions. For each, award two points for a complete, checkable response, one for a partly correct response with a stated gap and zero for an absent or contradicted claim. Record each dimension separately."),
("1. Prediction","The student states an expected observation before examining the answer. A prediction later shown to be false still earns credit when the reasoning is explicit."),
("2. Evidence","A classmate can identify the exact input, row, unit and condition. A screenshot without a setting or a numerical answer without a unit may deserve partial credit."),
("3. Reasoning","Intermediate steps explain how the evidence supports the claim. For an observational comparison the answer identifies what was held constant."),
("4. Independent check","The student proposes a control, boundary or competing explanation and predicts the observation that distinguishes it."),
("5. Scope","The conclusion names the device or model and one limitation that matters to the decision. Use the separate 20-point rubrics supplied for capstone submissions.")]),
("Two marking examples",[
("A correct choice with a weak reason","A constructed response for Week 4 reads, 'Choose the first build. I knew the second one would be too large because its name says optimized.' The decision happens to match the 112-byte example, but the explanation supplies no observation or valid rule."),
("How to record the score","Give one point for a stated but unsupported expectation and zero on the remaining dimensions. Ask for both complete image sizes and the maximum allowed size. Do not infer that this answer establishes a misconception in a real student population."),
("An answer under a changed assumption","A second example begins, 'I expected both to fit if the limit applied only to code. The sections use 92 and 108 bytes. Adding the 16 other bytes yields 108 and 124. Under the actual whole-image rule only the first fits. At 124 both would fit. This says nothing about run-time stack use.'"),
("Why it earns full credit","It gives an explicit initial assumption, both measurements, the calculation, an independent boundary test and a meaningful limit. Award two on each dimension. Invite another marker to explain any different score before revising the rubric.")]),
("A classroom pilot",[
("Independent first session","Give a new reader only the extracted folder. Ask them to find Lab 01, explain case 3, compare masks 3 and 7, return to the matching worksheet and save an answer. Record the first obstacle and the exact wording used for any hint."),
("Transfer to another device","After the sampling material, offer museum sheet 4 without a worked example. Ask for the observed rates, the missing-data bounds and one history that would reverse the apparent decision. Repeat later with an unfamiliar example."),
("What to record","Use a session code. Record independent completion, completion with help or inability to finish. Keep elapsed time separate from correctness. Record how many people attempted each task and how many fell in each category. A browser replay is a software check."),
("Accessibility review","Repeat the session using the keyboard only. Test a screen reader and a small physical display with willing readers. Check reading order, announced feedback and return focus after opening a lab. Let a reader work from text rows alone and compare the decision."),
("Scope and participation","Follow local approval and consent procedures for formal studies. Keep individual results private. Use a small trial to identify obstacles. It cannot by itself establish comparative effectiveness.")]),
("An independent review protocol",[
("Technical review","A reviewer selects one claim, writes an independent expected result from the stated rule, then opens the implementation. Preserve disagreements. Check the units, operating conditions and boundary cases against the source."),
("Assessment review","Two instructors mark the same anonymized samples independently before discussing their judgments. Compare points by dimension, retain the original scores and explain disagreements. Change a rubric when two defensible readings give different awards."),
("Repeat a physical comparison","For an existing oscilloscope capture, preserve the device identifier, instrument, settings, supply reference, probe loading, channel, time base and trigger. Locate the two crossings on the same edge. Enter their times in the edge experiment and compare the interval to the selected limit."),
("Separate kinds of evidence","Keep published cursors, synthetic examples, emulator records and local measurements in separate columns. Obtain a second reading from the original capture. If plausible crossing times straddle the limit, report the result as unresolved."),
("Decide what to revise","Give priority to conditions that reverse a decision or stop a reader. Record the location, observed difficulty, proposed change and validation task. Repeat the affected test with a new reader. A prepared protocol is distinct from a completed review.")])]


def lesson(row):
    key,name,assign,w,scene,title,question,action,trap,task,sample,exitq,answer,extra=row
    lab=LABS[int(key)]
    pair=lab["pair"]
    evidence=[records(int(key))[i] for i in pair]
    titleline=f"Lab {key}     /     {lab['title']}"
    plan=[
        ("Before class",f"Read {assign if assign.startswith('Project') else 'Labs '+assign}. Prepare Lab {key}. "+lab["help"]),
        ("Opening question     5 minutes",question),
        ("Demonstration     15 minutes",action),
        ("Paired investigation     20 minutes",f"Compare settings {pair[0]} and {pair[1]} in Lab {key}. "+trap),
        ("Submission and discussion     15 minutes",task),
        ("Sample response",sample),
        ("Exit question     5 minutes",exitq+" "+answer),
        ("Independent extension",extra)]
    slides=[
        (name, [AUTHOR], "Open with a prediction before displaying the experiment. "+action),
        (title,[question],trap),
        ("Evidence from Lab "+key,[lab["title"],(lab["control"],lab["metric"],[(v["x"],v["summary"]) for v in evidence])],lab["calculation"]),
        ("What would convince another team?",[task],sample),
        ("Before you leave",[exitq],answer+" "+extra)]
    return titleline,plan,slides


def manual():
    from reportlab.pdfgen.canvas import Canvas
    from reportlab.lib.utils import simpleSplit
    from reportlab.lib.colors import HexColor
    c=Canvas(str(BASE/"teaching-guide.pdf"),pagesize=(595,842),invariant=1,pageCompression=1)
    c.setTitle(TITLE+" | Teaching guide")
    c.setAuthor(AUTHOR)
    c.setCreator("ReportLab")
    def put(y,s,face="Times-Roman",pt=12.4,color="#122725",right=False):
        c.setFillColor(HexColor(color))
        c.setFont(face,pt)
        assert c.stringWidth(s,face,pt)<489 and y>=27,(s,y,pt)
        (c.drawRightString if right else c.drawString)(541 if right else 54,y,s)
    def frame(no,group,title):
        c.bookmarkPage(str(no))
        c.addOutlineEntry(title,str(no))
        put(797,group.upper(),"Helvetica-Bold",9,"#14574e")
        put(797,"TEACHING GUIDE","Helvetica",9,right=True)
        c.setStrokeColor(HexColor("#14574e"))
        c.setLineWidth(.65)
        c.line(54,784,541,784)
        c.line(54,51,541,51)
        put(34,AUTHOR+"    /    "+TITLE,"Times-Italic",9.5)
        put(34,str(no),"Helvetica-Bold",9.5,right=True)
        if no>1:
            c.setFont("Helvetica",9)
            c.drawRightString(490,34,"Contents")
            c.linkRect("", "1", (439,25,495,47),thickness=0)
        put(743,title,"Times-Roman",24)
    frame(1,"Instructor resources","Teaching hardware and firmware security")
    put(705,"Sixteen one-hour classes and a shorter course","Times-Italic",16,"#14574e")
    put(674,AUTHOR,"Times-Bold",14)
    y=644
    for s in simpleSplit("Each class begins with an engineering decision. Use the slides to invite predictions, then open the lab. The timing is a plan for guided discussion. Assign the remaining investigations separately. The sample responses are constructed examples.","Times-Roman",12.4,486):
        put(y,s)
        y-=16
    y-=11
    titles=[f"Week {r[3]}. {r[1]}" for r in weeks()]+[s for s,_ in ROUTE]
    for n,s in enumerate(titles,2):
        put(y,s,"Times-Roman",12.5)
        put(y,str(n),"Helvetica",10,right=True)
        c.linkRect("",str(n),(52,y-4,542,y+13),thickness=0)
        y-=22
    c.showPage()
    content=[]
    for r in weeks():
        title,sections,_=lesson(r)
        content.append(("Week "+r[3],r[1],title,sections))
    content.extend(("Course planning",name,"",sections) for name,sections in ROUTE)
    for page,(group,title,lab,sections) in enumerate(content,2):
        frame(page,group,title)
        if lab:
            put(710,lab,"Times-Italic",13.5,"#14574e")
        def flow(size,draw=False):
            y=676 if lab else 704
            for label,body in sections:
                if draw:put(y,label,"Helvetica-Bold",11.3,"#14574e")
                y-=19
                for line in simpleSplit(body,"Times-Roman",size,484):
                    if draw:put(y,line,"Times-Roman",size)
                    y-=size*1.28
                y-=10
            return y
        size=12.5
        while size>11 and flow(size)<47:size-=.25
        assert flow(size)>=47,(page,title,flow(size))
        flow(size,True)
        c.showPage()
    c.save()


def slide_html(w,k,content,lab):
    heading,things,note=content
    slide=""
    for thing in things:
        if isinstance(thing,str):
            slide+="<p>"+h(thing)+"</p>"
        else:
            ctrl,metric,data=thing
            slide+='<table><thead><tr><th scope="col">'+h(ctrl)+'</th><th scope="col">'+h(metric)+'</th></tr></thead><tbody>'
            for val,obs in data:
                slide+=f'<tr><th scope="row">{val}</th><td>{obs}</td></tr>'
            slide+="</tbody></table>"
    return f"""<section id="week-{w}-{k}" class="slide{' cover' if k==1 else ''}" data-week="{w}" aria-label="Week {w}, slide {k} of 5">
<div class="page"><div class="tag">Week {w} &nbsp; / &nbsp; Lab {lab}</div><h2 tabindex="-1">{h(heading)}</h2>{slide}
<footer>{TITLE}</footer></div>
<details><summary>Speaker notes</summary><p>{h(note)}</p><a href="../Start%20Here.html#lab-{lab}" target="_blank" rel="noopener">Open Lab {lab} in another tab</a></details></section>"""


def publish(P):
    BASE.mkdir(exist_ok=True)
    experiment_page(P)
    manual()
    menu=cards=slides=""
    for row in weeks():
        lab,name,assign,w,scene=row[:5]
        line,plan,deck=lesson(row)
        menu+=f'<option value="{w}">Week {w}. {h(name)}</option>'
        cards+=f"""<article id="week-{w}" tabindex="-1"><div><small>Week {w}</small><h3>{h(name)}</h3>
<p>{h(row[6])}</p><a href="slides.html#week-{w}-1">Present five slides</a> &nbsp; <a href="../experiments.html#{scene}">Visual experiment</a></div>
<div><a href="../Start%20Here.html#lab-{lab}">{h(line)}</a><details><summary>Lesson plan and marking notes</summary>{"".join("<p><strong>"+h(a)+"</strong><br>"+h(b)+"</p>" for a,b in plan)}</details></div></article>"""
        for k,slide in enumerate(deck,1):
            slides+=slide_html(w,k,slide,lab)
    write("instructor/slides.html",f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Classroom slides</title><meta name="author" content="{AUTHOR}">
<link rel="icon" href="data:,"><link rel="stylesheet" href="slides.css"><script defer src="slides.js"></script></head>
<body><header><nav aria-label="Present"><a href="index.html">Teaching guide</a><label for="week">Week</label><select id="week">{menu}</select>
<button id="prev">Previous</button><output id="position" aria-live="polite"></output><button id="next">Next</button>
<button id="print">Print week</button></nav></header>
<main><h1 class="hidden">Lecture slides</h1>{slides}</main>
<aside>Use the left and right arrows to move between slides. Print the week to save a PDF without notes.</aside></body></html>""")
    compact="".join(f'<li><a href="#week-{w}">{h(weeks()[w-1][1])}</a></li>' for w in SHORT)
    tools=[("marks","session,submission,prediction_0_2,evidence_0_2,reasoning_0_2,independent_check_0_2,scope_0_2,total_0_10,feedback"),
           ("pilot","session_code,task,device,access_method,completion,help_given,seconds,correctness,first_obstacle,retest"),
           ("review","case,claim,source_location,independent_prediction,observed_result,reviewer_code,agreement,remaining_gap,follow_up"),
           ("capture","capture_id,channel,reference_V,probe,load,timebase,trigger,crossing30_ns,crossing70_ns,uncertainty_ns,limit_ns,decision,scope")]
    for key,fields in tools:write("instructor/"+key+".csv",fields)
    write("instructor/index.html",f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Teaching guide</title><meta name="author" content="{AUTHOR}">
<link rel="icon" href="data:,"><link rel="stylesheet" href="../webapp/campus.css"><script defer src="../webapp/display.js"></script><script defer src="../webapp/teaching.js"></script></head>
<body><a class="skip" href="#schedule">Skip to lesson plans</a><header><div class="bar wrap"><a href="../index.html" class="brand">Course home</a>
<nav aria-label="Teaching resources"><a href="#schedule">16 weeks</a><a href="#short">6 weeks</a><a href="#review">Evaluation</a><a href="../textbook/book.html">Textbook</a><button id="theme" type="button" aria-pressed="false" hidden>Dark mode</button></nav></div></header>
<main class="wrap"><section class="section"><small>Instructor resources</small><h1>Teaching guide</h1><p>{AUTHOR}</p>
<p>Begin each class with a decision. Ask students to predict a result before opening the lab. Each week includes five classroom slides with speaker notes, a one-hour lesson plan, a sample response and an exit question. The times are planning estimates.</p>
<form class="week-picker" id="pick-week" hidden><label for="lesson">Jump to a week</label>
<select id="lesson">{menu}</select><button class="primary">Open plan</button></form>
<div class="actions"><a id="present" class="primary" href="slides.html">Present slides</a><a download href="teaching-guide.pdf">Teaching guide PDF</a><a download href="course-slides.pptx">Editable PowerPoint · 202 slides</a><a href="classroom.html">Course planning and assessment</a>{TEACHING_KIT}
<a href="../textbook/museum-worksheets.pdf" download>Student sheets</a><a href="museum-audio-guide.pdf" download>Museum teaching copy</a></div>
<p>All answers and rubrics are public. Use a fresh case for any confidential assessment. The course ZIP also contains the numbered worked solutions in the instructor folder.</p></section>
<section class="section split" id="short"><div><small>Short course</small><h2>Six selected weeks</h2><p>Teach these sessions in order. The guide explains which background to introduce between sessions. Select a title to open its lesson plan.</p></div><ol>{compact}</ol></section>
<section class="section" id="schedule"><small>Full course</small><h2>Weekly lesson plans</h2>{cards}</section>
<section class="section" id="review"><small>Marking and evaluation</small><h2>Evidence for each decision</h2>
<p>Download blank CSV forms for <a href="marks.csv" download>marking</a>, a <a href="pilot.csv" download>learner pilot</a>, <a href="review.csv" download>independent review</a> or <a href="capture.csv" download>oscilloscope observations</a>. Store completed forms privately. Use anonymous codes and follow local approval procedures.</p>
{''.join('<details><summary>'+h(t)+'</summary>'+''.join('<p><strong>'+h(l)+'</strong><br>'+h(s)+'</p>' for l,s in sections)+'</details>' for t,sections in ROUTE[1:])}
<h3>Worked laboratory guides</h3><p>Choose a numbered guide for its observations and marking notes. These Markdown files can be opened with a text editor.</p>
<p>{' &nbsp; '.join(f'<a href="{n:02}.md" download>Lab {n:02}</a>' for n in LABS)}</p>
<p><a href="../assessments/bank.json" download>Practice bank with keys</a> &nbsp; <a href="../capstone/README.md" download>Five project briefs and rubrics</a></p>
</section></main></body></html>""")


TEACHING_KIT='<a download href="teaching-kit.zip">Download teaching kit (ZIP)</a>'
COURSE_KIT='<a download href="instructor/teaching-kit.zip">Download the teaching kit (ZIP)</a>'


def bundle():
    """Include the classroom reader and offline experiments without nesting the kit."""
    import zipfile, hashlib
    selected={}
    for folder,filters in [("textbook",["*"]),("figures",["*.svg"]),("instructor",["*.pptx","*.xml","*.txt","*.pdf","*.csv","*.js","*.css","*.html","[0-9][0-9].md"]),("webapp",["*.js","*.css","cover.svg"]),("assessments",["bank.json","studio.json"]),("capstone",["*.json","README.md"])]:
        for pattern in filters:
            for file in (ROOT/folder).glob(pattern):
                if file.is_file():
                    selected[file.relative_to(ROOT).as_posix()]=file.read_bytes()
    for name in ("index.html","studio.html","Start Here.html","experiments.html","CITATION.cff","LICENSE","firmware/logger2.bin"):
        selected[name]=(ROOT/name).read_bytes()
    selected["instructor/canvas-qti.zip"]=(ROOT/"instructor/canvas-qti.zip").read_bytes()
    selected["index.html"]=selected["index.html"].replace(COURSE_KIT.encode(),b"")
    selected["index.html"]=selected["index.html"].replace(b"Run the models with Python",b"Run the models with Python in the full course")
    selected["instructor/index.html"]=selected["instructor/index.html"].replace(TEACHING_KIT.encode(),b"")
    selected["Read me.txt"]=("Open index.html for the course or instructor/index.html for the teaching materials. Extract all files first. The teaching kit includes browser replay, slides, handouts, lab solutions and the practice bank. Use the full repository ZIP for Python, simulators and source files. All answers are public.\n").encode()
    selected["SHA256SUMS"]="".join(hashlib.sha256(selected[name]).hexdigest()+"  "+name+"\n" for name in sorted(selected)).encode()
    with zipfile.ZipFile(BASE/"teaching-kit.zip","w") as out:
        for name,payload in sorted(selected.items()):
            out.writestr(zipfile.ZipInfo("teaching-kit/"+name),payload,compress_type=zipfile.ZIP_DEFLATED)
