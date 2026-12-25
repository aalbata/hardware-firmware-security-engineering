"""The second volume uses the same runs as the interactive bench and the practice bank."""
from html import escape as h
from textwrap import wrap
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfgen import canvas
from reportlab.lib.utils import simpleSplit
from course import ROOT, TITLE
from guided import AUTHOR
from studio import put


def pages(d):
    yield "begin","Hardware and Firmware Security Engineering","The engineering studio",[
        ("p","Volume II   /   Chapters 26–30   /   Laboratories 61–90"),
        ("p",AUTHOR),("h","How to work through this volume"),
        ("p","Use the reference trace to check your arithmetic. For an independent attempt, cover the output columns before making a prediction. Record one observation that challenges your expectation. Then change a single condition and explain which conclusion survives."),
        ("p","The input sequences, settings and times in these investigations are synthetic. Each trace starts at record zero with the initial condition given in its rule. In the browser, choose a lab on the study desk. On paper, use the reproducible comparison printed on each sheet."),
        ("h","Contents")]+[("jump",(f"ch{c['id']}",f"Chapter {c['id']}. {c['title']}")) for c in d["chapters"]]+[
        ("jump",("case7","Applied cases 7–25")),("jump",("project6","Projects 6–10")),
        ("p","Read Volume I for the 25 core chapters, the first six field cases and Projects 1–5. Each volume has its own page numbers. Sheets 1–30 are in the first workbook. Sheets 31–60 follow the new chapter lessons here.")]
    for c in d["chapters"]:
        lab=c["labs"][0]
        ch=c["id"]
        yield f"ch{ch}",f"Chapter {ch}   /   Foundation",c["title"],[
            ("p",c["opening"]),("h","What you will learn"),("p",c["goal"]),("h","Check your starting point"),
            ("p",c["review"]),("h","Reason it through"),("p",c["diagnostic"]),("h","Model and assumptions"),("p",c["theory"])]
        yield f"lesson{ch}",f"Chapter {ch}   /   Engineering and advanced practice","From a model to a decision",[
            ("h","Worked example"),("p",c["example"]),("h","Interpreting the evidence"),("p",c["discussion"]),
            ("h","Choose a laboratory")]+[("jump",(f"lab{i}",f"{i}. {d['labs'][i-61]['title']}")) for i in c["labs"]]+[
            ("h","Check your understanding"),("p",c["exit"]),("h","Advanced challenge"),("p",c["extension"])]
        for n in c["labs"]:
            l=d["labs"][n-61]
            a,b=l["a"],l["b"]
            table=[["Record",l["stimulus"],f"A    x = {a}",f"B    x = {b}"]]+[
                [str(i),str(v),str(y),str(l["runs"][b][i][2])] for i,v,y in l["runs"][a]]
            yield f"lab{n}",f"Chapter {ch}   /   Lab {n}   /   Worksheet {n-30}",l["title"],[
                ("p",l["context"]),("h","Set the rule"),("p","Control x. "+l["control"]+" from 0 through 7. "+l["rule"]),
                ("p",f"Predict the first difference at settings {a} and {b}. What is your reason?"),("line",1),
                ("p",f"Table {n}. Compare {l['metric']} in the last two columns. Identify the first difference and one observation that helps explain it."),("table",table),
                ("p","Record your evidence and explain the change."),("line",1),
                ("h","Change one condition"),("p",l["task"]),("line",2),
                ("p","Check your reasoning. "+l["trap"]+" "+l["limit"]),("lab",n)]
    for c in d["cases"]:
        s=c["source"]
        yield "case"+str(c["id"]),f"Applied case {c['id']}   /   Volume I, Chapter {c['chapter']}",c["title"],[
            ("h","What the source establishes"),("p",s["claim"]),("p",s["author"]+". "+s["title"]+". "+str(s["year"])+". "+s["location"]),
            ("link",(s["url"],"Consult the original source")),("h","Classroom scenario"),("p",c["scene"]),("p",c["question"]),
            ("p","The situation above is fictional. Mark the assumption on which your recommendation depends. State one observation that would change your mind."),("line",4),
            ("h","Compare your reasoning"),("p",c["answer"]),("p","Return to the source. Which part of your conclusion depends on the extra classroom assumptions?")]
    for r in d["projects"]:
        yield "project"+str(r["id"]),f"Project {r['id']}   /   Acceptance review",r["title"],[
            ("p",r["brief"]),("h","Milestones"),("p",r["milestones"]),
            ("p","Prepare a test matrix with a control, a boundary and one negative case. Record an expected outcome before the run. Exchange the matrix with a second team and ask them to repeat the decision.")]+[
            ("jump",(f"lab{n}",f"Lab {n}. {d['labs'][n-61]['title']}")) for n in r["labs"]]+[
            ("h","Submission"),("p",r["deliver"]),("h","Marking guide"),
            ("p","Each criterion is worth four marks. Assess scope, controlled comparison, boundary evidence, interpretation and independent reproduction. Award one mark for a precise statement, one for relevant evidence, one for correct reasoning and one for identifying a limit in each criterion."),
            ("h","Review after your defense"),("p",r["example"])]


def typeset(records):
    W,H=A4
    pdf=canvas.Canvas(str(ROOT/"textbook/volume-two.pdf"),pagesize=A4,invariant=1,pageCompression=1)
    pdf.setAuthor(AUTHOR)
    pdf.setTitle(TITLE+" · Volume II")
    page={key:i for i,(key,*_) in enumerate(records,1)}
    def ink(color):pdf.setFillColor(HexColor(color))
    green="#145950"
    black="#14282b"
    gray="#42545a"
    x=52
    width=W-2*x
    for num,(key,tag,title,blocks) in enumerate(records,1):
        pdf.bookmarkPage(key)
        pdf.addOutlineEntry(tag+"   "+title,key,0)
        def flow(size,draw=False):
            y=H-88
            def paragraph(body,font="Times-Roman",pt=None,color=black,lead=1.28,after=7):
                nonlocal y
                pt=pt or size
                for row in simpleSplit(body,font,pt,width):
                    if draw:
                        ink(color)
                        pdf.setFont(font,pt)
                        pdf.drawString(x,y,row)
                    y-=pt*lead
                y-=after
            paragraph(title,"Times-Bold",size*1.87,black,1.18,8)
            for kind,value in blocks:
                if kind=="p":paragraph(value)
                elif kind=="h":
                    y-=4
                    paragraph(value,"Helvetica-Bold",size*.99,green,1.23,4)
                elif kind in ("jump","link","lab"):
                    if kind=="lab":
                        target=f"../studio.html#lab-{value}"
                        label=f"Open Lab {value} on the study desk"
                    else:target,label=value
                    amount=size*.9
                    if draw:
                        rect=(x,y-3,x+width,y+amount)
                        if kind=="jump":
                            pdf.linkRect("",target,rect,relative=0,thickness=0)
                            ink(green)
                            pdf.setFont("Helvetica",amount)
                            pdf.drawRightString(x+width,y,str(page[target]))
                        else:
                            url=target if kind=="link" else f"https://aalbata.github.io/hardware-firmware-security-engineering/studio.html#lab-{value}"
                            pdf.linkURL(url,rect,relative=0,thickness=0)
                    paragraph(label,"Helvetica",amount,green,1.25,5)
                elif kind=="line":
                    for _ in range(value):
                        if draw:
                            pdf.setStrokeColor(HexColor("#A6BAB7"))
                            pdf.line(x,y-2,x+width,y-2)
                        y-=size*1.55
                elif kind=="table":
                    for j,row in enumerate(value):
                        if draw:
                            if j==0 or j%2==0:
                                ink("#E7F1EF" if j else green)
                                pdf.rect(x,y-size*.27,width,size*1.36,stroke=0,fill=1)
                            pdf.setFont("Helvetica-Bold" if j==0 else "Helvetica",size*.84)
                            ink(black if j else "#ffffff")
                            for k,cell in enumerate(row):
                                pdf.drawCentredString(x+width*[.08,.37,.68,.9][k],y,cell)
                        y-=size*1.36
                    y-=8
            return y
        size=13.5
        while flow(size)<45 and size>10.5:size-=.25
        assert flow(size)>=45,(key,size,flow(size))
        ink(green)
        pdf.setFont("Helvetica-Bold",10)
        pdf.drawString(x,H-44,tag.upper())
        pdf.setStrokeColor(HexColor("#AAC1BB"))
        pdf.line(x,H-56,W-x,H-56)
        pdf.line(x,44,W-x,44)
        flow(size,True)
        pdf.setFont("Helvetica",9.5)
        ink(gray)
        pdf.drawString(x,29,"HARDWARE AND FIRMWARE SECURITY ENGINEERING     /     VOLUME II")
        pdf.drawRightString(W-x,29,str(num))
        pdf.showPage()
    pdf.save()


def build(d):
    records=list(pages(d))
    typeset(records)
    parts=[]
    for idx,(key,tag,title,blocks) in enumerate(records):
        parts.append(f'<section id="{key}"><small>{h(tag)}</small><h2>{h(title)}</h2>')
        for kind,v in blocks:
            if kind=="p":parts.append("<p>"+h(v)+"</p>")
            elif kind=="h":parts.append("<h3>"+h(v)+"</h3>")
            elif kind=="lab":parts.append(f'<a href="../studio.html#lab-{v}">Open Lab {v} and capture a run</a> · <a href="../studio.html#sheet-{v}">Write on sheet {v-30}</a>')
            elif kind in ("link","jump"):parts.append('<p><a href="'+("#" if kind=="jump" else "")+h(v[0])+'">'+h(v[1])+'</a></p>')
            elif kind=="table":
                parts.append('<div class="overflow" tabindex="0"><table><caption>Setting comparison</caption>')
                for j,row in enumerate(v):
                    tagname="td" if j else "th"
                    parts.append("<tr>"+"".join(f"<{tagname}>{h(a)}</{tagname}>" for a in row)+"</tr>")
                parts.append("</table></div>")
        parts.append(f'<nav><a href="#begin">Contents</a><span>Volume II · p. {idx+1}</span>')
        if idx+1<len(records):parts.append(f'<a href="#{records[idx+1][0]}">Continue →</a>')
        parts.append("</nav></section>")
    put("textbook/volume-two.html",f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Engineering studio · Volume II</title><meta name="author" content="{AUTHOR}"><link rel="icon" href="data:,">
<link rel="stylesheet" href="../webapp/campus.css"><link rel="stylesheet" href="../webapp/studio.css">
<script defer src="../webapp/display.js"></script><script defer src="../webapp/volume.js"></script><script defer src="../webapp/passages.js"></script></head>
<body class="studio volume"><a href="#begin" class="skip">Skip to contents</a>
<header><div class="bar wrap"><a href="../index.html" class="brand">Course home</a><nav><a href="book.html">Volume I</a>
<a href="../studio.html#chapters">Study desk</a><a href="volume-two.pdf">PDF</a><button id="theme" hidden>Dark mode</button></nav></div></header>
<main class="wrap"><h1>Volume II</h1><div class="row" id="volume-controls" hidden><button id="minus" aria-label="Smaller text">A−</button><button id="plus" aria-label="Larger text">A+</button>
<button id="space">Line spacing</button><button id="voice">Read section</button><button id="passages">Passages</button><select aria-label="Jump to a page" id="jump">{''.join(f'<option value="{key}">{i} · {h(name)}</option>' for i,(key,tag,name,_) in enumerate(records,1))}</select></div>
{''.join(parts)}</main></body></html>""")
