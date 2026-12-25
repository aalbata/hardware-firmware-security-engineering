"""Guided observation, interpretation and reproducible examples for each laboratory."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
AUTHOR = "Dr. Ali Al Bataineh"
ROLE = "Associate Professor, Computer Information Science"
CHAIR = "Chair, Research Committee, Ras Al Khaimah Campuses (RAKC)"
HCT = "Higher Colleges of Technology, Ras Al Khaimah, United Arab Emirate"
ORCID = "0000-0001-9530-7950"
IDENTITY = [AUTHOR, ROLE, CHAIR, HCT, "ORCID "+ORCID, "aalbataineh@hct.ac.ae"]
LINKS = {ROLE:"https://hct.ac.ae/en/programs/computer-information-science/",
         HCT:"https://hct.ac.ae/en/",IDENTITY[4]:"https://orcid.org/"+ORCID,
         IDENTITY[5]:"mailto:"+IDENTITY[5]}


def extend(chapters, labs):
    text = (ROOT/"modules/tutorials.txt").read_text(encoding="utf-8")
    blocks = ("\n"+text).split("\n# ")[1:]
    assert len(blocks)==len(chapters)
    for number,block in enumerate(blocks,1):
        header,body=block.strip().split("\n",1)
        key,title=header.split("|")
        assert int(key)==number
        chapters[number].update(tutorial=body,topic=title)
    cases = (ROOT/"modules/cases.txt").read_text(encoding="utf-8").splitlines()
    assert len(cases)==len(chapters)
    for i,row in enumerate(cases,1):
        key,prepare,goal,selection,purpose,reading,task,solution,summary = row.split("|")
        n,x,*indices = map(int,selection.split())
        assert int(key)==i and n in chapters[i]["labs"]
        chapters[i].update(prepare=prepare,goal=goal,example=n,setting=x,indices=indices,
                           purpose=purpose,reading=reading,task=task,solution=solution,summary=summary)
        for j in chapters[i]["labs"]:
            labs[j].update(prepare=prepare,goal=goal)
    rows=(ROOT/"labs/walkthroughs.txt").read_text(encoding="utf-8").splitlines()
    assert len(rows)==len(labs)
    checks=(ROOT/"labs/calculations.txt").read_text(encoding="utf-8").splitlines()
    assert len(checks)==len(labs)
    for n,row in enumerate(rows,1):
        ix,note=checks[n-1].split("|")
        assert n==int(ix)
        labs[n]["calculation"]=note
        key,left,right,x,predict,first,second,help_text,code,trial,answer=row.split("|")
        assert int(key)==n and int(x) not in labs[n]["pair"]
        labs[n].update(focus=[int(left),int(right)],extra=int(x),predict=predict,
                       first=first,second=second,help=help_text,code_note=code,
                       trial=trial,reason=answer)


def records(n):
    return json.loads((ROOT/f"results/raw/{n:02}.json").read_text(encoding="utf-8"))


def readout(d, index):
    fields = ", ".join(f"{k} = {v}" for k,v in zip(d["columns"],d["rows"][index]))
    return f"At x = {d['x']}, record {index+1} of {len(d['rows'])} gives {fields}."


def contrast(lab,data):
    a,b=lab["pair"]
    u,v=data[a],data[b]
    left={r[0]:r for r in u["rows"]}
    right={r[0]:r for r in v["rows"]}
    axis=u["columns"][0]
    for key in sorted(set(left)|set(right)):
        if key not in left or key not in right:
            return (f"The common rows agree up to this point. The first unmatched {axis} "
                    f"is {key}, present only at x = {a if key in left else b}.")
        changes=[(h,p,q) for h,p,q in zip(u["columns"],left[key],right[key]) if p!=q]
        if changes:
            name,old,new=changes[0]
            return (f"The first differing row has {axis} = {key}. Read across from the left. "
                    f"The first field to change is {name}, from {old} to {new}.")
    return {34:"Both settings produce the same decision rows. The selected bit position changes, while only the receiver's decision is recorded.",
            35:"Both settings produce the same decision rows. Find the version in the details. Every version is eligible under the floor used here.",
            37:"All eight cut rows are present in both traces. The selected cut determines which row supplies the restart version."}[lab["id"]]


def walk(l):
    a,b=l["pair"]
    return [f"1. In Start Here.html or the live workbench, choose Chapter {l['ch']:02} and Lab {l['id']:02}. Read the control labeled {l['control']}.",
            f"2. Set x to {a} and choose Run experiment. Expand Raw observations. {l['first']}",
            f"3. Save the first CSV. Select Compare x = {b} or set x to {b} and run again. {l['second']}",
            f"4. Save the second CSV. {l['question']}"]


def observe(l,data):
    a,b=l["pair"]
    return [readout(data[a],l["focus"][0]),readout(data[b],l["focus"][1]),contrast(l,data)]


def trial(l,data):
    d=data[l["extra"]]
    return f"At x = {d['x']}, {d['metric']} = {d['summary']}. {l['reason']}"


def sheet(l,source,comparison):
    n=l["id"]
    a,b=l["pair"]
    data=records(n)
    commands=[f".\\.venv\\Scripts\\python.exe lab.py {action} --lab {n:02}"+(f" --x {x}" if x is not None else "")
              for action,x in (("run",a),("visualize",a),("run",b),("report",None),("test",None))]
    commands="\n".join(commands)
    fence=chr(96)*3
    return "\n\n".join([
        f"# Lab {n:02}. {l['title']}",
        f"Chapter {l['ch']} | {l['level']} | {l['kind']} | Suggested time {l['minutes']} minutes",
        f"[Open the textbook](../textbook/book.md#lesson-{n:02}) · [First steps](../docs/installation.md) · [Reference trace](../figures/{n:02}.svg)",
        l["problem"],"## Preparation and purpose",l["prepare"],l["goal"],
        f"Use the browser replay for this exercise. No installation is required. The control {l['control']} selects x from 0 to 7. The result to explain is {l['metric']}.",
        f"[Open Lab {n:02} in the workbench](../Start%20Here.html#lab-{n:02})",
        "## Before looking at the answer",l["predict"],l["method"],
        "## Work through the two settings",*walk(l),
        "## If your result looks wrong",l["help"],
        f"## Try x = {l['extra']}",l["trial"],"## Extend the investigation",l["exercise"],
        "## Optional Windows commands",
        "Open PowerShell in the extracted folder beside lab.py after running python start.py --check. Run one line at a time. On Unix use .venv/bin/python in place of the Windows interpreter path.",
        fence+"powershell\n"+commands+"\n"+fence,
        f"Expect {l['metric']} to read {data[a]['summary']} at x = {a} and {data[b]['summary']} at x = {b}. The test should report one pass. Open work/{n:02}-{a}.json and work/{n:02}-{b}.json to inspect the named columns, rows and summary. The SVG shows the first setting. Open work/report-{n:02}.md for all eight results. The last command checks the reference sweep.",
        "## Check your evidence",*observe(l,data),l["calculation"],comparison,l["limit"],
        "## Follow the implementation",l["code_note"],fence+"python\n"+source.rstrip()+"\n"+fence,
        f"Submit your prediction, two labeled records, the result for setting {l['extra']} and a decision with one limitation. [Compare with the worked explanation](../instructor/{n:02}.md)."])
