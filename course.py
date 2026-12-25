"""Common course catalog, controlled experiments and vector trace renderer."""
import bisect
import inspect
import json
from pathlib import Path
from html import escape
import models

ROOT = Path(__file__).resolve().parent
TITLE = "Hardware and Firmware Security Engineering"
SUBTITLE = "From Digital Logic to Advanced Embedded Security Through Virtual Laboratories"
CHAPTERS, LABS = {}, {}


def lines(path):
    return (ROOT/path).read_text(encoding="utf-8").strip()


for i, block in enumerate(("\n"+lines("modules/chapters.txt")).split("\n# ")[1:],1):
    header, text = block.strip().split("\n",1)
    title, start, refs = header.split("|")
    lesson, review = text.strip().rsplit("\n?",1)
    q, answer = review.split("|")
    CHAPTERS[i] = dict(id=i,title=title,start=int(start),refs=list(map(int,refs.split(","))),
                       lesson=lesson.strip(),question=q,answer=answer,labs=[])

for i, line in enumerate(filter(str.strip,lines("labs/investigations.txt").splitlines()),1):
    title, control, metric, pair, problem, method, question, answer, limit = line.split("|")
    ch = bisect.bisect_right([c["start"] for c in CHAPTERS.values()],i)
    kind = ("Compiled teaching image" if i in (16,17,18,26,27) else
            "Library verification" if i in (33,34,35,36,37,59) else
            "Synthetic observations" if 38<=i<=46 else "Finite enumeration" if i in (1,3,53,55,56,57,58)
            else "Mixed classroom evidence" if i==60 else "Behavioral simulation")
    CHAPTERS[ch]["labs"].append(i)
    LABS[i] = dict(id=i,ch=ch,title=title,control=control,metric=metric,pair=list(map(int,pair)),
                   problem=problem,method=method,question=question,answer=answer,limit=limit,
                   kind=kind,level=("Foundation" if ch<6 else "Intermediate" if ch<16 else "Advanced"),
                   minutes=65+10*(ch//5),objective=f"M{ch:02d}.L{i:02d}")


for i,line in enumerate(lines("labs/extensions.txt").splitlines(),1):
    interpretation,exercise,worked=line.split("|")
    LABS[i].update(interpretation=interpretation,exercise=exercise,worked=worked)
assert len(LABS)==i==60 and len(CHAPTERS)==25


def source(n):
    return inspect.getsource(getattr(models,f"lab{n:02d}"))


def run(n,x=None):
    if type(n)!=int or n not in LABS:
        raise ValueError("Choose a lab number from 1 through 60.")
    if x is None:
        x = LABS[n]["pair"][0]
    if type(x)!=int or not 0<=x<=7:
        raise ValueError("Choose an integer setting from 0 through 7.")
    return dict(lab=n,x=x,kind=LABS[n]["kind"],metric=LABS[n]["metric"],
                **getattr(models,f"lab{n:02d}")(x))


def dump(path,value):
    path = Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_bytes((json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False)+"\n").encode())


def svg(d, cursor=None, comparison=None):
    cols,rows = d["columns"],d["rows"]
    w,h = 740,92+52*(len(cols)-1)
    left, span = 195,520
    count = len(rows)
    head = f"Lab {d['lab']:02}   /   x = {d['x']}     {d['metric']} = {d['summary']}"
    if comparison is not None:
        delta=round(comparison["summary"]-d["summary"],6)
        head+=f"     /     x = {comparison['x']} gives {comparison['summary']}"
        if d['lab'] not in (9,14,37):
            head+=f"     /     change {delta:+}"
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">',
         f'<title>{escape(head)}</title><rect width="100%" height="100%" fill="white"/>',
         '<g font-family="Times New Roman,serif" fill="#111" font-size="15">',
         f'<text x="12" y="22">{escape(head)}</text>']
    step = span/count
    for k,label in enumerate(cols[1:],1):
        y = 36+(k-1)*52
        data = [r[k] for r in rows]
        low,high = min(data),max(data)
        if 0<=low<=high<=1:
            high,low = 1,0
        if high==low:
            low,high = min(0,low),max(1,high)
        def pos(v):
            return round(y+34-30*(v-low)/(high-low),3)
        s.extend([f'<text x="10" y="{y+23}" font-size="13">{escape(label)}</text>',
                  f'<path d="M{left} {y+4}h{span}M{left} {y+34}h{span}" stroke="#ccd3d5" fill="none"/>'])
        for v in (low,high):
            s.append(f'<text x="189" y="{pos(v)+4}" font-size="12" text-anchor="end">{v:g}</text>')
        points = []
        for j,v in enumerate(data):
            x = left+j*step
            points.extend([f"{x:.3f},{pos(v)}",f"{x+step:.3f},{pos(v)}"])
        s.append(f'<polyline points="{" ".join(points)}" fill="none" stroke="{["#075e70","#88471b"][k%2]}" stroke-width="1.8"/>')
    for j in range(count):
        if count<=16 or j%((count+9)//10)==0:
            s.append(f'<text x="{left+(j+.5)*step:.2f}" y="{h-30}" text-anchor="middle" font-size="12">{rows[j][0]}</text>')
    if cursor is not None:
        s.append(f'<path stroke="#b02035" stroke-width="2" d="M{left+(cursor+.5)*step} 30V{h-44}"/>')
    s.append(f'<text x="{left+span/2}" y="{h-8}" text-anchor="middle">{escape(cols[0])} (ordered records)</text></g></svg>')
    return "".join(s)


def sweep(n):
    return [run(n,x) for x in range(8)]


def compare(n):
    lab = LABS[n]
    a,b = [run(n,x) for x in lab["pair"]]
    return (f"At x = {a['x']}, the result for {lab['metric'].lower()} was {a['summary']}. "
            f"At x = {b['x']}, it was {b['summary']}. {lab['interpretation']}")


import guided
guided.extend(CHAPTERS,LABS)


def lab_md(n):
    return guided.sheet(LABS[n],source(n),compare(n))
