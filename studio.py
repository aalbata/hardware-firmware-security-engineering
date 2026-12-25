"""Deterministic classroom models, practice records and course data for Chapters 26–30."""
from pathlib import Path
import csv
import json
import re
import argparse
from html import escape
from xml.etree import ElementTree as ET

from course import ROOT, CHAPTERS, LABS, lines


def read_table(name,fields):
    records=[]
    for row in lines("modules/"+name+".txt").splitlines():
        records.append(dict(zip(fields.split(),row.split("|"),strict=True)))
    return records


def put(name,data):
    (ROOT/name).write_bytes(data if isinstance(data,bytes) else (data.rstrip()+"\n").encode())


def sample(n,x):
    """Record index, stimulus and response in display order. Reset state before each run."""
    if n not in range(61,91) or x not in range(8):
        raise ValueError("Choose Lab 61 through 90 and x from 0 through 7")
    state=0
    rows=[]
    for k in range(8):
        u=k
        if n==61:
            u=k+2
            y=u>=x
        elif n==62:
            y=u&x==x
        elif n==63:
            u=[3,5,6,7,5,4,5,3][k]
            if u>=x+2:state=1
            if u<=x:state=0
            y=state
        elif n==64:
            u=[1,0,1,0,1,1,1,0][k]
            state=state+1 if u else 0
            y=state>=x+1
        elif n==65:
            y=min(7,max(0,u+x-3))
        elif n==66:
            u=int(k in (2,5))
            if u:state=1
            elif k==x:state=0
            y=state
        elif n==67:y=(u+x)%8
        elif n==68:y=(u+x)//4
        elif n==69:y=16-x-2*u
        elif n==70:y=2+x-u
        elif n==71:y=(u+x)%8
        elif n==72:
            u=k+1
            y=(u+x)//(x+1)
        elif n==73:y=x<=u<=x+1
        elif n==74:y=(u//(x+1))%2
        elif n==75:y=int("10110010"[(u+x)%8])
        elif n==76:
            u=k+1
            y=9*u+x*k
        elif n==77:
            u=[2,5,4,7,3,6,3,4][k]
            y=10-x-u
        elif n==78:
            u=[1,0,0,1,0,0,0,1][k]
            state=0 if u else state+1
            y=state>x
        elif n==79:y=(min(k,x)+1)//2
        elif n==80:y=k<2 or k>=2+x
        elif n==81:
            u=k+1
            y=u>x+1
        elif n==82:y=abs(u-4)>x
        elif n==83:
            u=k%2
            y=sum(u^((x>>b)&1) for b in range(3))>=2
        elif n==84:
            u=k+1
            y=8+x-2*u
        elif n==85:y=u<=x
        elif n==86:
            u=k+1
            y=12-x-u
        elif n==87:
            u=[2,3,5,7,3,4,5,1][k]
            state+=int(u>x)
            y=state
        elif n==88:
            u=[2,3,4,7,5,6,3,4][k]
            state+=int(abs(u-4)<=x)
            y=state
        elif n==89:y=max(0,u-x)
        else:y=u&x==x and u.bit_count()>=2
        rows.append([k,u,int(y)])
    return rows


def material():
    chapters=read_table("volume","title opening goal review diagnostic theory example discussion exit extension")
    for ch,c in enumerate(chapters,26):
        c.update(id=ch,labs=list(range(61+6*(ch-26),67+6*(ch-26))))
    labs=read_table("studio","title context control stimulus metric view rule trap task limit")
    for n,l in enumerate(labs,61):
        runs=[sample(n,x) for x in range(8)]
        a,b=max(((a,b) for a in range(8) for b in range(a+1,8)),
                key=lambda pair: sum(i[2]!=j[2] for i,j in zip(runs[pair[0]],runs[pair[1]])))
        witness=next(i for i in range(8) if runs[a][i][2]!=runs[b][i][2])
        row=runs[a][witness]
        compare=(f"At record {witness}, {l['stimulus']} is {row[1]} in both runs. "
                 f"Changing x from {a} to {b} changes {l['metric']} from {row[2]} to {runs[b][witness][2]}. "
                 "This is the first differing output in record order.")
        l.update(id=n,ch=26+(n-61)//6,runs=runs,a=a,b=b,k=witness,example=compare)
    refs=json.loads(lines("references/validation.json"))
    cases=read_table("applications","ref chapter title scene question answer")
    for i,c in enumerate(cases,7):
        c.update(id=i,source=refs[int(c["ref"])-1])
    return chapters,labs,cases


def items(lab):
    """Each exercise has three numeric families, analysis prompts and four written defenses."""
    n=lab["id"]
    a,b,k=lab["a"],lab["b"],lab["k"]
    out=lab["metric"]
    bank=[]
    def item(skill,question,value,reason):
        bank.append(dict(id=530+(n-61)*16+len(bank)+1,lab=n,ch=lab["ch"],skill=skill,
                         prompt=question,answer=value,reason=reason))
    for x,idx in ((a,k),(b,k),((a+3)%8,(k+4)%8)):
        r=lab["runs"][x]
        item("Prediction",f"At x = {x}, predict {out} at record {idx}.",r[idx][2],
             f"Read inputs through record {idx}. {lab['stimulus']} there is {r[idx][1]}. "+lab["rule"])
    aa=[r[2] for r in lab["runs"][a]]
    bb=[r[2] for r in lab["runs"][b]]
    pair=f"Compare x = {a} with x = {b}. "
    item("First difference",pair+"Which record first gives different outputs?",k,lab["example"])
    dif=[v-u for u,v in zip(aa,bb)]
    item("Direction",pair+f"Give the second output minus the first at record {k}.",dif[k],lab["example"])
    item("Coverage",pair+"How many records have equal outputs?",dif.count(0),"Count zeros in the differences "+str(dif)+".")
    item("Largest separation",pair+"What is the largest absolute output difference?",max(map(abs,dif)),"Compare the magnitudes in "+str(dif)+".")
    prefix=f"For {out} at x = {a}, "
    evidence="Outputs in order are "+str(aa)+"."
    item("Trace reading",prefix+"give the earliest record at the maximum.",aa.index(max(aa)),evidence+" Count from zero.")
    item("Range",prefix+"subtract the lowest value from the highest.",max(aa)-min(aa),evidence)
    item("Transitions",prefix+"count changes between consecutive records.",sum(p!=q for p,q in zip(aa,aa[1:])),evidence+" Compare seven adjacent pairs.")
    edge=[r[k][2] for r in lab["runs"]]
    item("Inverse problem",f"At record {k}, which smallest x yields the same output as x = {b}?",edge.index(bb[k]),"In setting order the outputs are "+str(edge)+".")
    item("Ambiguity",f"At record {k}, how many settings give the output {aa[k]}?",edge.count(aa[k]),"Across all settings the outputs are "+str(edge)+".")
    for skill,q,reason in [
        ("Reasoning","Explain this result to someone who confuses the control with the stimulus. "+pair,lab["example"]),
        ("Review","Name a mistaken conclusion and design a counterexample for it.",lab["trap"]+" Cite a record and the rule it tests."),
        ("Investigation",lab["task"],lab["rule"]+" Submit two labeled settings and a boundary record. Check your conclusion against the complete sweep."),
        ("Oral defense","What extra evidence would you request before using this result outside the classroom?",lab["limit"]+" Propose a measurement and a condition that would change your decision.")]:
        item(skill,q,None,reason)
    assert len(bank)==16 and len({q["prompt"] for q in bank})==16
    return bank


def guide():
    positions=re.findall(r'<a id="s(\d+)"></a>\s*(?:<a id="lesson-\d+"></a>\s*)?# Chapter (\d+)\n',lines("textbook/book.md"))
    pages={int(ch):int(p) for p,ch in positions}
    return [dict(id=n,title=c["title"],goal=c["goal"],summary=c["summary"],prepare=c["prepare"],
                 labs=c["labs"],page=pages[n],predict=LABS[c["labs"][0]]["predict"],
                 help=LABS[c["labs"][0]]["help"],limit=LABS[c["labs"][-1]]["limit"])
            for n,c in CHAPTERS.items()]


def data():
    chapters,labs,cases=material()
    projects=read_table("practica","title labs brief milestones example deliver")
    for i,p in enumerate(projects,6):
        p.update(id=i,labs=list(map(int,p["labs"].split(","))))
    core=json.loads(lines("assessments/bank.json"))
    questions=[q for l in labs for q in items(l)]
    return dict(chapters=chapters,labs=labs,cases=cases,projects=projects,core=guide(),
                questions=questions,review=[dict(id=q["id"],lab=q["lab"],ch=q["ch"],skill=q["type"],
                prompt=q["prompt"],answer=q["answer"],choices=q["choices"],reason=q["explanation"])
                for q in core if q["choices"]])


def publish():
    import studio_book
    d=data()
    titles=re.findall(r'^## \d\. (.*)$',lines("capstone/README.md"),re.M)
    page_list=re.findall(r'<a id="s(\d+)"></a>\s*# ([^\n]+)',lines("textbook/book.md"))
    def ref(prefix,title):
        page=next(i for i,t in page_list if t.startswith(prefix))
        return dict(title=title,href=f"textbook/book.html#s{page}")
    from casebook import items
    d["firstProjects"]=[ref(f"Project {i} ",f"{i}. {t}") for i,t in enumerate(titles,1)]
    d["field"]=[ref(t,head) for t,head,_ in items() if t.startswith("Field case") and t.endswith("Record")]
    assert len(d["firstProjects"])==5 and len(d["field"])==6
    put("webapp/studio-data.js","window.courseStudio="+json.dumps(d,ensure_ascii=False,separators=(",",":"))+";")
    put("assessments/studio.json",json.dumps(d["questions"],indent=2,ensure_ascii=False))
    studio_book.build(d)
    import classroom
    classroom.publish(d)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lab",type=int,choices=range(61,91),metavar="61-90")
    parser.add_argument("--x",type=int,choices=range(8),default=0)
    args=parser.parse_args()
    if args.lab:
        row=material()[1][args.lab-61]
        print(json.dumps(dict(lab=args.lab,x=args.x,columns=["record",row["stimulus"],row["metric"]],
                              rows=sample(args.lab,args.x)),indent=2))
    else:
        publish()
