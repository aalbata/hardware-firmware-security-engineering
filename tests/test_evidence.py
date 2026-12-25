"""Cross-check records using contracts, hand calculations and separate data readers."""
import ast
import csv
import hashlib
import json
import math
import statistics as stats
import struct
import xml.etree.ElementTree as ET
from random import Random

import pytest
from course import CHAPTERS, LABS, ROOT, source
from guided import records
from lab import api
from comparisons import PAIRS, paired


def statistic(a,b):
    delta=stats.fmean(a)-stats.fmean(b)
    aa,bb=(stats.stdev(group)**2/len(group) for group in (a,b))
    se=math.hypot(math.sqrt(aa),math.sqrt(bb))
    fraction=aa/(aa+bb)
    df=1/(fraction**2/(len(a)-1)+(1-fraction)**2/(len(b)-1))
    return delta,se,df


def check_rows(n,x,d):
    r=d["rows"]
    s=d["summary"]
    z=d["details"]
    if n==1:
        assert {i for i,*_,ok,_ in r if ok}=={i for i in range(8) if i&x==x}
        assert all(t[4]==int(t[0]==7) and t[6]==t[5]-t[4] for t in r)
        assert z["threshold_after_case_3"]==(8 if x>=4 else 4)
    elif n==2:
        assert all((a,b,c,d)==(int(t==1+x),1,int(t<=x),int(t>x)) for t,a,b,c,d in r)
    elif n==3:
        for j,a,b,c,v,carry in r:
            assert a+b==x+j and c==b-a and v+8*carry==x+j
    elif n==4:
        assert [t[-1] for t in r]==[0]+[t[-2] for t in r[:-1]]
        assert all(p==[a,b][sel] for _,a,b,sel,p,_ in r)
    elif n==5:
        assert all((t+x)%8==a and b==min(7,t+x) and f==(t>=s) for t,a,b,f in r)
    elif n==6:
        assert [v[-3:] for v in r]==[[0,x,0],[0,x,x+3],[0,x,x+3]]
        assert [v[0] for v in r]==[0,4,8]
    elif n==7:
        assert all(sp+8*t==32 and free==max(sp,0) and fail==(t>4) for t,sp,free,fail in r)
    elif n==8:
        pending=0
        for t,arrival,mask,served,end,merged in r:
            assert arrival==(t in (1,3,6)) and mask==(t<x)
            assert merged==(arrival+pending==2)
            assert served+end==pending+arrival-merged and end==int(mask and (pending or arrival))
            pending=end
    elif n==9:
        assert s==(struct.unpack_from("<H",b"01234567",x)[0] if x<7 else -1)
        assert sum(t[-1] for t in r)==(x!=7)
    elif n==10:
        assert [sum(t[k]*2**t[0] for t in r) for k in range(1,5)]==[180,x,180|x,176+x]
    elif n==11:
        assert x+s==3*math.ceil(x/3)
    elif n==12:
        assert all(4*wraps+phase==t*(x+1) and aligned==(phase==0) for t,wraps,phase,aligned in r)
    elif n==13:
        assert all(program==old*target and erase==target for _,old,target,program,erase in r)
    elif n==14:
        assert [v[0] for v in r if v[1]!=v[2]]==([x] if x else [])
        assert [t[1] for t in r]==[1,0,1,0,1,0,1] and z["restored"]
    elif n==15:
        assert sum(t[1] for t in r)==sum(t[2] for t in r)==4*(2+x)
    elif n==16:
        image=(ROOT/f"firmware/logger{2*(x%2)}.elf").read_bytes()
        flat=(ROOT/f"firmware/logger{2*(x%2)}.bin").read_bytes()
        for j,offset,address,size in r:
            assert image[offset:offset+size]==flat[address:address+size] and size>0
        assert r[1][2]+s==r[2][2]
    elif n==17:
        assert bytes(t[1] for t in r)==bytes.fromhex("0010002019000000")
        assert s==sum(f"{t[1]:08b}"[7-x]=="1" for t in r)
    elif n==18:
        assert [i for i,_,_,bad in r if bad]==([0] if x else [])
        assert all(v in (0,1,255) for i,_,v,_ in r)
    elif n==19:
        assert "".join(str(t[1]) for t in r)=="0"+f"{x+65:08b}"[::-1]+"1"
    elif n==20:
        assert sum(t[-1] for t in r)==x and sum(t[1] for t in r)%2==0
    elif n==21:
        assert [int("".join(str(t[j]) for t in r if t[-1]),2) for j in (2,3)]==[144+x,50+x]
    elif n==22:
        bits=[v for _,_,v,flag in r if flag]
        assert len(bits)==9 and int("".join(map(str,bits[:8])),2)==2*(72+x)
        assert bits[-1]==int(x!=2)
    elif n==23:
        assert r[-1][-2:]==[int(x<=4),int(x>=4)]
        assert all(line==min(a,b) for _,a,b,line,_,_ in r)
    elif n==24:
        assert [v[3] for v in r[4:]]==[0,1,2,3,4,5,8,1]
        assert all(i[3]==j[2] for i,j in zip(r,r[1:]))
    elif n==25:
        assert [v[2] for v in r]==[1,1,0,1]
        assert all(2*row[3]+row[2]==prev+16*row[1] for prev,row in zip([11]+[v[3] for v in r],r))
    elif n==26:
        raw=(ROOT/"firmware/logger2.bin").read_bytes()
        lengths=[]
        run=0
        for value in raw+b"\0":
            if 32<=value<=126:
                run+=1
            else:
                if run>x:
                    lengths.append(run)
                run=0
        assert s==len(lengths) and lengths==[v[-1] for v in r if v[-1]]
    elif n==27:
        assert sum(v[1] for v in r)==(14 if x%2 else 22)
        assert all(t[0]+t[1]==q[0] for t,q in zip(r,r[1:]))
        assert r[-1][-1]==1 and z["assembly"][-1].endswith("bx lr")
    elif n==28:
        assert sum(t[-1] for t in r)==(x+1 if x<4 else 0)
        assert sum(q and not space for _,q,space,_ in r)==s
    elif n==29:
        assert all(w==b+256*over and w-i==250 for i,w,b,over in r)
    elif n==30:
        assert [v[0] for v in r if v[4]==-1 and v[3]]==[x]
        assert s==(r[x-1][4] if x else 2)
    elif n==31:
        assert r==[[i,int(f"{x:03b}"[2-i//4]),int(i<=3)] for i in range(12)]
    elif n==32:
        assert sum(t[2] for t in r)==32-4*min(4,x)
        assert {t[3] for t in r}=={8 if x<=4 else 4}
    elif n==33:
        for j,msg in enumerate([b"temperature=6",b"temperature=6"+bytes((x,))],1):
            assert bytes(t[j] for t in r)==hashlib.new("sha256",msg).digest()
        assert s==sum(a!=b for t in r for a,b in zip(f"{t[1]:08b}",f"{t[2]:08b}"))
    elif n==34:
        assert r==[[0,0,1]]+[[i,1,0] for i in range(1,9)]
    elif n==35:
        assert z["version"]==x and r==[[i,int(i==0),int(i==0)] for i in range(4)]
    elif n==36:
        assert r==[[v,1,int(v>=x)] for v in range(8)]
    elif n==37:
        for mode in ("normal","changed","unhealthy"):
            trial=api("/api/run",dict(lab=[37],x=[x],mode=[mode]))["result"]
            checked=x>=4 and mode!="changed"
            confirmed=x>=6 and mode=="normal"
            assert trial["rows"][x]==[x,x>=3,checked,checked and x>=5,confirmed,3+confirmed]
    elif n==38:
        for i,u,v in r:
            assert u==v==round(math.sin(math.pi*((x+1)*i%8)/4),6)
    elif n==39:
        assert math.isclose(s,round(10*math.log10(64*(x+1)**2/math.fsum(t[2]**2 for t in r)),4))
    elif n in (40,41):
        assert r==records(81-n)[x]["rows"]
        a,b=([v for _,k,v in r if k==h] for h in [1,0])
        diff,se,df=statistic(a,b)
        if n==41:
            assert z["df"]==round(df,5) and z["difference"]==round(diff,6)
            assert z["approx_95_normal"]==[round(diff-1.96*se,5),round(diff+1.96*se,5)]
        else:
            assert s==round(diff*0.5/stats.pstdev(a+b),6)
    elif n==42:
        for trial,value,flag in r:
            rng=Random(trial+100)
            samples=[round(rng.gauss(0,1),6) for _ in range(64)]
            diff,se,_=statistic(samples[1::2],samples[::2])
            assert value==round(diff/se,6) and flag==(2*abs(diff/se)>x+1)
    elif n==43:
        assert sum(t[1] for t in r)==x+1 and sum(t[2] for t in r)==8
    elif n==44:
        assert all(long==balanced==short+6 and 10-x<=short<=10+x for _,short,long,balanced in r)
    elif n==45:
        assert [(i,y) for i,_,y in r if y]==[(4*k,(-1)**(k+1)*(x+1)) for k in range(1,6)]
    elif n==46:
        assert [t for t,_,v in r if v]==list(range(8,9+x))
        assert all(v==round(8/(x+1),5) for _,_,v in r if v)
    elif n in (47,48):
        for t in r:
            before,after=t[-3:-1]
            change=2**x
            assert after-before==(-change if before&change else change if n==47 else 0)
    elif n==49:
        assert [v[0] for v in r if v[4]]==list(range(2,x,3))+list(range(x+3,10,3))
    elif n==50:
        assert [v[0] for v in r if v[2]]==([1,8] if x<6 else [1])
    elif n in (51,54):
        assert all(vote==stats.median([a,b,c]) and alarm==(len({a,b,c})==2)
                   for _,a,b,c,vote,alarm in r)
    elif n==52:
        assert [t for t,_,_,reset in r if reset]==[t for i,j in [(0,x+1),(x+1,10)] for t in range(i+4,j,4)]
    elif n==53:
        assert s==sum(math.comb(x+1,k) for k in range(2,x+2,2))
    elif n==55:
        assert [t[0] for t in r if t[4]]==([3] if x%2 else [3,7])
    elif n==56:
        assert r==[[t,2**t,1,int(t<=2)] for t in range(1,x+2)]
    elif n==57:
        assert sum(t[2] for t in r)==(x==7) and sum(t[3] for t in r)==(x>=3)
    elif n==58:
        assert [t for t,_,_,flag in r if flag]==[i for i in range(7) if i&x==x]
    elif n==59:
        assert r==[[v,not x&1,v>=3 and not x&1,not x&2,not x&4,v>=3 and x==0] for v in range(8)]
    elif n==60:
        assert [t[0] for t in r if t[2]]==[k for bit,k in enumerate((0,4,5)) if x&(1<<bit)]
    else:
        raise AssertionError(n)


@pytest.mark.parametrize("n",LABS)
def test_evidence(n):
    loaded=records(n)
    assert [d["x"] for d in loaded]==list(range(8))
    for x,d in enumerate(loaded):
        check_rows(n,x,d)
    assert ast.parse(source(n))


def test_course_index():
    bank=json.loads((ROOT/"assessments/bank.json").read_bytes())
    assert len(bank)==530 and sum(bool(q["choices"]) for q in bank)==360
    assert len({q["id"] for q in bank})==530
    assert len({q["prompt"].splitlines()[-1] for q in bank if q["type"]=="Diagnosis"})==60
    for i,c in CHAPTERS.items():
        assert c["example"] in c["labs"] and c["indices"]==sorted(set(c["indices"]))
        assert max(c["indices"])<len(records(c["example"])[c["setting"]]["rows"])
        assert all(c[v] for v in ("prepare","goal","purpose","reading","task","solution","summary"))
    with (ROOT/"results/processed/summary.csv").open(encoding="utf8") as f:
        table=list(csv.DictReader(f))
    assert len(table)==480 and len({(r["lab"],r["setting"]) for r in table})==480
    for row in table:
        d=records(int(row["lab"]))[int(row["setting"])]
        assert d["metric"]==row["metric"] and str(d["summary"])==row["value"]


def test_regression_controls():
    for endpoint in ("/api/run","/api/sweep"):
        for n,mode in [(37,"unknown"),(1,"unhealthy")]:
            with pytest.raises(ValueError):
                api(endpoint,dict(lab=[n],x=[0],mode=[mode]))
    for n in PAIRS:
        u,v=paired(n)
        graphic=ET.parse(ROOT/f"figures/{n}.svg")
        tracks=graphic.findall(".//{*}polyline")
        assert len(tracks)==2
        for j,track in enumerate(tracks,1):
            coords=[list(map(float,t.split(","))) for t in track.get("points").split()]
            assert len(coords)==2*len(u["rows"])
            for i,row in enumerate(u["rows"]):
                for k in (0,1):
                    a,b=coords[2*i+k]
                    assert abs(a-195-520*(i+k)/len(u["rows"]))<0.001
                    assert b==70+52*(j-1)-30*row[j]
    e=json.loads((ROOT/"results/emulators.json").read_bytes())
    assert hashlib.sha256((ROOT/"firmware/logger2.elf").read_bytes()).hexdigest()==e["image_sha256"]
    assert all(r["mailbox"]==[0]*7+[1,0x53414645] for r in e["observations"])
