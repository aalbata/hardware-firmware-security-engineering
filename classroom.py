"""Build chapter practice banks, outcome map and printable teaching plans."""
import csv
import io
import json
import zipfile
from html import escape as h
from xml.etree import ElementTree as ET
from course import lines,LABS,ROOT


def put(filename,data):
    (ROOT/"instructor"/filename).write_bytes(data if isinstance(data,bytes) else data.encode())


def elements(node,name,text=None,**attrs):
    child=ET.SubElement(node,name,attrs)
    if text is not None:child.text=str(text)
    return child


def xml(node):
    return ET.tostring(node,encoding="utf-8",xml_declaration=True)


def records(d):
    for q in json.loads(lines("assessments/bank.json")):
        yield dict(id=q["id"],ch=q["ch"],lab=q["lab"],prompt=q["prompt"],choices=q["choices"],
                   answer=q["answer"] if q["choices"] else None,
                   guide=q["explanation"]+" "+q["rubric"]+(" "+q["answer"] if not q["choices"] else ""))
    for q in d["questions"]:
        l=d["labs"][q["lab"]-61]
        seq=", ".join(str(row[1]) for row in l["runs"][0])
        context=f'{l["title"]}. {l["context"]} Control x is {l["control"]}. {l["rule"]} {l["stimulus"]} in record order, starting at zero, is {seq}. '
        yield {**q,"prompt":context+q["prompt"],"choices":[],"guide":q["reason"]}


def moodle(root,q):
    kind="multichoice" if q["choices"] else "numerical" if q["answer"] is not None else "essay"
    item=elements(root,"question",type=kind)
    elements(elements(item,"name"),"text",f'Lab {q["lab"]:02} practice {q["id"]}')
    elements(elements(item,"questiontext",format="plain_text"),"text",q["prompt"])
    elements(elements(item,"generalfeedback",format="plain_text"),"text",q["guide"])
    elements(item,"defaultgrade","1")
    if kind=="multichoice":
        elements(item,"single","true")
        elements(item,"shuffleanswers","true")
        for c in q["choices"]:
            a=elements(item,"answer",fraction="100" if c==q["answer"] else "0",format="plain_text")
            elements(a,"text",c)
    elif kind=="numerical":
        a=elements(item,"answer",fraction="100")
        elements(a,"text",q["answer"])
        elements(a,"tolerance","0")
    else:
        elements(item,"responseformat","plain")
        elements(item,"responsefieldlines","8")


def question(section,q):
    kind="multiple_choice_question" if q["choices"] else "short_answer_question" if q["answer"] is not None else "essay_question"
    item=elements(section,"item",ident=f"item_{q['id']}",title=f"Lab {q['lab']:02} practice {q['id']}")
    meta=elements(elements(item,"itemmetadata"),"qtimetadata")
    for field,val in (("question_type",kind),("points_possible","1")):
        pair=elements(meta,"qtimetadatafield")
        elements(pair,"fieldlabel",field)
        elements(pair,"fieldentry",val)
    def material(node,content):
        elements(elements(node,"material"),"mattext",content,texttype="text/plain")
    view=elements(item,"presentation")
    material(view,q["prompt"])
    if q["choices"]:
        res=elements(view,"response_lid",ident="response1",rcardinality="Single")
        render=elements(res,"render_choice",shuffle="No")
        for i,c in enumerate(q["choices"]):
            material(elements(render,"response_label",ident=f"option_{i}"),c)
        key=f'option_{q["choices"].index(q["answer"])}'
    else:
        res=elements(view,"response_str",ident="response1",rcardinality="Single")
        render=elements(res,"render_fib",fibtype="String",rows="8" if q["answer"] is None else "1")
        elements(render,"response_label",ident="response_text")
        key=q["answer"]
    proc=elements(item,"resprocessing")
    elements(elements(proc,"outcomes"),"decvar",maxvalue="100",minvalue="0",varname="SCORE",vartype="Decimal")
    feedback=elements(proc,"respcondition",**{"continue":"Yes"})
    elements(elements(feedback,"conditionvar"),"other")
    elements(feedback,"displayfeedback",feedbacktype="Response",linkrefid="general_fb")
    if key is not None:
        correct=elements(proc,"respcondition",**{"continue":"No"})
        elements(elements(correct,"conditionvar"),"varequal",key,respident="response1")
        elements(correct,"setvar","100",varname="SCORE",action="Set")
    material(elements(elements(item,"itemfeedback",ident="general_fb"),"flow_mat"),q["guide"])


def packages(d):
    qs=list(records(d))
    assert len({q["id"] for q in qs})==len(qs)==1010
    quiz=ET.Element("quiz")
    manifest=ET.Element("manifest",identifier="engineering_course",xmlns="http://www.imsglobal.org/xsd/imscp_v1p1")
    elements(manifest,"organizations")
    resources=elements(manifest,"resources")
    def asset(name,data):
        z.writestr(zipfile.ZipInfo(name),xml(data),compress_type=zipfile.ZIP_DEFLATED)
    buffer=io.BytesIO()
    report=io.StringIO(newline="")
    writer=csv.writer(report,lineterminator="\n")
    writer.writerow(["chapter","learning outcome","labs","practice identifiers","evidence","decision criterion","student count","meeting criterion","review note"])
    with zipfile.ZipFile(buffer,"w") as z:
        for chapter in d["core"]+d["chapters"]:
            n=chapter["id"]
            name=f"Chapter {n:02} - "+chapter["title"]
            group=[q for q in qs if q["ch"]==n]
            w=" ".join(str(k) for k in chapter["labs"])
            writer.writerow([n,chapter["goal"],w," ".join(str(q["id"]) for q in group),"Lab report and oral defense","Record the local threshold before marking","","",""])
            elements(elements(elements(quiz,"question",type="category"),"category"),"text","$course$/top/Engineering/"+name.replace("/","-"))
            key=f"chapter_{n:02}"
            root=ET.Element("questestinterop",xmlns="http://www.imsglobal.org/xsd/ims_qtiasiv1p2")
            section=elements(elements(root,"assessment",ident=key,title=name),"section",ident="root_section")
            for q in group:
                moodle(quiz,q)
                question(section,q)
            path=key+"/"+key+".xml"
            asset(path,root)
            resource=elements(resources,"resource",identifier=key,type="imsqti_xmlv1p2",href=path)
            elements(resource,"file",href=path)
        asset("imsmanifest.xml",manifest)
    put("canvas-qti.zip",buffer.getvalue())
    put("moodle.xml",xml(quiz))
    put("outcomes.csv",report.getvalue())


def classroom(d):
    sessions=[]
    for i,c in enumerate(d["chapters"]):
        start=83+i*24
        tasks=[]
        for n in c["labs"]:
            l=d["labs"][n-61]
            tasks.append(f'<li><a href="../studio.html#lab-{n}">Lab {n}. {h(l["title"])}</a><p>{h(l["task"])}</p><p><b>Likely error.</b> {h(l["trap"])}</p></li>')
        sessions.append(f"""<details><summary>Chapter {c["id"]}. {h(c["title"])}</summary>
        <p>Slides {start}–{start+23}. {h(c["goal"])}</p>
        <p><b>Prepare.</b> Print the two chosen lab sheets. Ask students to answer this before class. {h(c["review"])}</p>
        <p><b>Check.</b> {h(c["diagnostic"])}</p><ol>{''.join(tasks)}</ol>
        <p><b>Exit assessment.</b> {h(c["exit"])}</p><p><b>Extension.</b> {h(c["extension"])}</p></details>""")
    put("classroom.html",lines("modules/classroom.html").replace("<!--sessions-->","\n".join(sessions))+"\n")


def publish(d):
    packages(d)
    classroom(d)
