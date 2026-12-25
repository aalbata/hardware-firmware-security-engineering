"""Generate deterministic student materials from the models and the course records."""
import argparse, json, csv, io, sys, subprocess
from pathlib import Path
from random import Random
from course import ROOT,LABS,CHAPTERS,dump,sweep,svg,lab_md,source,compare
from projects import solve
import guided


def write(name,text):
    p = ROOT/name
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_bytes(text.strip().encode()+b"\n")


def questions():
    bank = []
    rng = Random(123)
    cases=(ROOT/"assessments/diagnosis.txt").read_text(encoding="utf-8").splitlines()
    assert len(cases)==len(LABS)
    for n,l in LABS.items():
        out = sweep(n)
        a,b = l["pair"]
        u,v = out[a],out[b]
        label = f"Lab {n:02d} • {l['title']}"
        def add(kind,prompt,answer,why,choices=None,evidence=None):
            choices = [str(c) for c in (choices or [])]
            rng.shuffle(choices)
            bank.append(dict(id=len(bank)+1,ch=l["ch"],lab=n,objective=l["objective"],level=l["level"],
                             type=kind,prompt=label+"\n"+prompt,answer=str(answer),choices=choices,
                             explanation=why,evidence=evidence,rubric=("One point for the matching choice." if choices else
                             "Three points. Give the decision, cite a trace or condition, and explain a consequence or limit. One point each.")))
        def numbers(z):
            if z in (0,1):
                return [z,1-int(z),"The requested value is absent"]
            return [z,round(z+1,6),round(z+2,6),round(z+3,6)] if z<1 else [z,round(z-1,6),round(z+1,6),round(z+2,6)]
        add("Prediction",f"{l['method']}\nAt x = {a}, which value should appear beside {l['metric']}?",
            u["summary"],l["code_note"]+" "+compare(n),numbers(u["summary"]),[n,a,"summary"])
        add("Numerical",f"Use the trace at x = {b}. Which value belongs beside {l['metric']}?",
            v["summary"],compare(n)+" "+l["code_note"],numbers(v["summary"]),[n,b,"summary"])
        k = len(u["columns"])-1
        ix = len(u["rows"])//2
        partial = [str(r[-1]) if j!=ix else "?" for j,r in enumerate(u["rows"]) if abs(j-ix)<=3]
        add("Trace reading",f"At x = {a}, the {u['columns'][k]} trace has a blank at {u['columns'][0]} = {u['rows'][ix][0]}. The local sequence is {', '.join(partial)}. Find the missing value using Raw observations or the model.",
            u["rows"][ix][-1],f"The complete record is {dict(zip(u['columns'],u['rows'][ix]))}. "+l["method"],numbers(u["rows"][ix][-1]))
        col = v["columns"][1]
        add("Code interpretation",f"Set d = lab{n:02d}({b}). What does d['rows'][0][1] return? Use the function in models.py.",
            v["rows"][0][1],f"Python starts at zero. The first row is {v['rows'][0]} and its second field is {col}.",numbers(v["rows"][0][1]),[n,b,1])
        x=l["extra"]
        result=out[x]["summary"]
        add("New setting",f"Use x = {x}. {l['trial']} Select the value reported beside {l['metric']}.",
            result,guided.trial(l,out)+" "+l["code_note"],numbers(result),[n,x,"summary"])
        key,question,correct,other,third,reason=cases[n-1].split("|")
        assert int(key)==n
        add("Diagnosis",question,correct,reason,[correct,other,third])
        add("Design review",l["question"],l["answer"],l["method"]+" "+l["limit"])
        add("Assessment",l["exercise"],l["worked"],l["interpretation"]+" "+l["limit"])
    for c in CHAPTERS.values():
        n=c["labs"][0]
        bank.append(dict(id=len(bank)+1,ch=c["id"],lab=n,objective=f"M{c['id']:02}",level=LABS[n]["level"],
                         type="Concept",prompt=c["question"],answer=c["answer"],explanation=c["answer"],
                         choices=[],rubric="Two points for the explanation and one for a specific example from this chapter."))
    for c in CHAPTERS.values():
        n = c["example"]
        bank.append(dict(id=len(bank)+1,ch=c["id"],lab=n,objective=f"M{c['id']:02}",level=LABS[n]["level"],
                         type="Case analysis",prompt=f"Lab {n:02}, x = {c['setting']}. {c['reading']}\n{c['task']}",
                         answer=c["solution"],explanation=c["summary"],choices=[],
                         rubric="One point each for identifying the relevant observations, deriving the result and stating its scope."))
    return bank


def solution(n,s):
    l=LABS[n]
    a,b=l["pair"]
    lines = [f"# Instructor solution {n:02d}. {l['title']}",l["method"],compare(n)]
    lines.extend([l['predict'],*guided.observe(l,s),l["calculation"],l['help'],l['code_note'],l['trial'],guided.trial(l,s)])
    _,question,answer,_,_,why=(ROOT/"assessments/diagnosis.txt").read_text(encoding="utf-8").splitlines()[n-1].split("|")
    lines.extend(["## Diagnostic question",question,answer+". "+why])
    for r in [s[a],s[b]]:
        lines.append(f"At setting {r['x']}, the first record is "+", ".join(f"{col} = {v}" for col,v in zip(r["columns"],r["rows"][0]))+
                     ". The last record is "+", ".join(f"{col} = {v}" for col,v in zip(r["columns"],r["rows"][-1]))+".")
    lines.extend(["The complete sweep in setting order is "+", ".join(str(r["summary"]) for r in s)+".",
                  l["exercise"],l["worked"],l["question"],l["answer"],l["limit"],
                  "Award two points each for the initial prediction, trace reconstruction, changed condition, defensible decision and explicit limitation. Accept a refuted prediction when the correction is well explained."])
    return "\n\n".join(lines)


def build():
    matrix = io.StringIO()
    writer = csv.writer(matrix,lineterminator="\n")
    writer.writerow(["objective","chapter","lab","action","evidence","test","questions","chapter_concept","chapter_case"])
    summary = io.StringIO()
    summary.write("lab,setting,metric,value\n")
    for n,l in LABS.items():
        data=sweep(n)
        dump(ROOT/f"results/raw/{n:02}.json",data)
        for d in data:
            summary.write(f"{n},{d['x']},{l['metric']},{d['summary']}\n")
        write(f"figures/{n:02}.svg",svg(data[l["pair"][0]],comparison=data[l["pair"][1]]))
        write(f"labs/{n:02}.md",lab_md(n))
        write(f"instructor/{n:02}.md",solution(n,data))
        writer.writerow([l["objective"],l["ch"],n,f"Explain {l['metric'].lower()} as {l['control'].lower()} changes.",
                         f"results/raw/{n:02}.json",f"test_models.py::test_lab[{n:02}]",f"{8*n-7}..{8*n}",480+l["ch"],505+l["ch"]])
    write("results/processed/summary.csv",summary.getvalue())
    write("docs/traceability.csv",matrix.getvalue())
    dump(ROOT/"assessments/bank.json",questions())
    from offline import publish_offline
    publish_offline()
    for i in range(1,6):
        dump(ROOT/f"capstone/{i}.json",solve(i))


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true",help="recompile the local C fixtures and run the external simulators")
    parser.add_argument("--book",action="store_true")
    args=parser.parse_args()
    if args.full:
        for script in [["board.py","build","qemu","renode"],["rtl.py","iverilog","verilator","cocotb"]]:
            subprocess.run([sys.executable,str(ROOT/"scripts"/script[0]),*script[1:]],check=True)
    build()
    if args.book:
        from book import publish
        publish()
        from campus import publish_site
        publish_site()
    print("Generated course records. Run python lab.py test --all to check them.")
