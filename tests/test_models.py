import json
import csv
import math
import statistics as stats
import pytest
import models
from course import run, sweep, ROOT, LABS, CHAPTERS
from projects import solve


def oracle(n,x):
    """Independent formulas, truth tables and inspected binary fixture lengths."""
    tables = {
        4:[7,5,5,3,3,3,3,3],8:[0,0,0,1,1,1,2,2],17:[1,0,0,1,2,1,0,0],
        24:[5,5,4,5,4,3,1,5],26:[28,11,1,1,1,1,1,0],
        33:[122,154,138,131,123,132,139,111],42:[52,22,10,4,3,0,0,0],
        44:[-6,-4,-2,0,2,4,6,8],49:[3,2,2,3,2,2,3,2],52:[2,1,1,1,2,1,1,1]
    }
    if n in tables:
        return tables[n][x]
    v = {1:2**(3-x.bit_count())-1,2:9-x,3:x,5:8-x,6:x+3,7:max(x-3,0),
         9:12592+x*257 if x<7 else -1,10:176+x,11:(-x)%3,12:4//math.gcd(4,x+1),
         13:2-(x&5).bit_count(),14:x,15:2+x,16:92+(x%2)*16,18:int(x!=0),19:65+x,
         20:x%2,21:50+x,22:int(x==2),23:1+int(x==4),25:x,27:9-4*(x%2),28:max(x-3,0),
         29:(x+250)%256,30:max(2,x+1),31:4*(x^1).bit_count(),32:int(0<x<4),
         34:1,35:1,36:8-x,37:3+int(x>=6),38:4-abs(3-x),43:1+x,45:x+1,46:round(8/(x+1),5),
         47:2**x,48:8 if x<4 else 0,50:2-int(x>=6),51:int(x.bit_count()>=2),
         53:2**x-1,54:2*int(x.bit_count()>=2),55:1-x%2,56:int(x<2),57:(x+1)*12.5,
         58:2**(3-x.bit_count())-1,59:5 if x==0 else 0,60:x.bit_count()}
    return v.get(n)


@pytest.mark.parametrize("n",LABS,ids=[f"{n:02}" for n in LABS])
def test_lab(n):
    expected = json.loads((ROOT/f"results/raw/{n:02}.json").read_text(encoding="utf-8"))
    for x,d in enumerate(sweep(n)):
        assert d==expected[x]
        rows = d["rows"]
        assert len({r[0] for r in rows})==len(rows)
        if n==39:
            power = sum(r[2]**2 for r in rows)/64
            target = round(20*math.log10((1+x)/math.sqrt(power)),4)
        elif n==40:
            target = round(stats.correlation([r[1] for r in rows],[r[2] for r in rows]),6)
        elif n==41:
            a,b = [[v for _,g,v in rows if g==k] for k in (1,0)]
            diff = sum(a)/32-sum(b)/32
            ss = sum((v-sum(group)/32)**2 for group in (a,b) for v in group)
            target = round(diff/math.sqrt(ss/(31*32)),6)
        else:
            target = oracle(n,x)
        assert d["summary"]==target,(n,x,d["summary"],target)
        if n==14:
            assert all(r[1]==r[3] for r in rows)
        if n==35:
            assert [r[1:] for r in rows]==[[1,1],[0,0],[0,0],[0,0]]
        if n==38:
            assert all(abs(r[1]-r[2])<1e-6 for r in rows)
        if n==49:
            assert rows[x][1:]==[3,1,0,0]


@pytest.mark.parametrize("n",range(1,6))
def test_projects(n):
    assert json.loads(json.dumps(solve(n)))==json.loads((ROOT/f"capstone/{n}.json").read_text())


def test_inputs():
    for n,x in [(1,8),(0,0),(2,False),(5,-1),(61,2)]:
        with pytest.raises(ValueError):
            run(n,x)
    with pytest.raises(ValueError):
        models.welch([1,1],[1,1])


def test_tap():
    for s in range(16):
        for _ in range(5):
            s = models.TAP[s][1]
        assert s==0


def test_boot():
    for cut in range(8):
        assert models.update(cut,corrupt=True)[-1]==models.update(cut,healthy=False)[-1]==3
        assert models.update(cut)[-1]==3+(cut>=6)


def test_image():
    records = [bytes.fromhex(line[1:]) for line in (ROOT/"firmware/logger.hex").read_text().splitlines()]
    assert all(sum(r)%256==0 and len(r)==5+r[0] for r in records)
    binary = (ROOT/"firmware/logger2.bin").read_bytes()
    assert b"".join(r[4:-1] for r in records[:-1])==binary
    assert b"COLD/07" in binary
    assert int.from_bytes(binary[:4],"little")==0x20001000


def test_bank():
    bank = json.loads((ROOT/"assessments/bank.json").read_text(encoding="utf-8"))
    assert len(bank)==len({q["prompt"] for q in bank})>=500
    for q in bank:
        assert q["explanation"] and q["rubric"] and q["objective"] and q["level"]
        if q["choices"]:
            assert q["choices"].count(q["answer"])==1
            assert len(set(q["choices"]))==len(q["choices"])>=3
            n=q["lab"]
            l=LABS[n]
            u,v=l["pair"]
            cases=json.loads((ROOT/f"results/raw/{n:02}.json").read_text(encoding="utf-8"))
            trace=cases[u]["rows"]
            numbers=[case["summary"] for case in cases]
            correct={"Trace reading":trace[len(trace)//2][-1],
                     "Code interpretation":cases[v]["rows"][0][1],
                     "Prediction":numbers[u],"Numerical":numbers[v],
                     "New setting":numbers[l["extra"]],
                     "Diagnosis":(ROOT/"assessments/diagnosis.txt").read_text(encoding="utf-8").splitlines()[n-1].split("|")[2]}
            assert q["answer"]==str(correct[q["type"]])
        else:
            l=LABS[q["lab"]]
            assert q["answer"]=={"Design review":l["answer"],"Assessment":l["worked"],
                                 "Concept":CHAPTERS[q["ch"]]["answer"],"Case analysis":CHAPTERS[q["ch"]]["solution"]}[q["type"]]
        if q.get("evidence"):
            n,x,key = q["evidence"]
            d = run(n,x)
            assert str(d["summary"] if key=="summary" else d["rows"][0][int(key)])==q["answer"]
    assert set(q["ch"] for q in bank)==set(CHAPTERS)


def test_restart_api():
    from lab import api
    for mode in ("normal","changed","unhealthy"):
        for cut in range(8):
            args={"lab":["37"],"x":[str(cut)],"mode":[mode]}
            observed=api("/api/run",args)["result"]
            assert observed["summary"]==3+int(mode=="normal" and cut>=6)
            assert observed["summary"]==api("/api/sweep",args)[cut]


def test_figures():
    from xml.etree import ElementTree as tree
    for n,lab in LABS.items():
        encoded = tree.parse(ROOT/f"figures/{n:02}.svg")
        d=run(n,lab["pair"][0])
        tracks=encoded.findall(".//{*}polyline")
        assert len(tracks)==len(d["columns"])-1
        for j,t in enumerate(tracks,1):
            pts=[tuple(map(float,p.split(","))) for p in t.get("points").split()]
            data=[r[j] for r in d["rows"]]
            assert len(pts)==2*len(data)
            lo,hi=min(data),max(data)
            if 0<=lo<=hi<=1:
                lo,hi=0,1
            if lo==hi:
                lo,hi=min(0,lo),max(1,hi)
            for i,v in enumerate(data):
                x,y=pts[i*2]
                assert abs(x-195-520*i/len(data))<0.001
                assert abs(y-(70+52*(j-1)-30*(v-lo)/(hi-lo)))<0.001
                assert pts[i*2+1][1]==y
