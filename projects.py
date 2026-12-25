"""Reproducible worked capstone investigations."""
import csv
from course import run, ROOT
from models import boot,update,welch,lab54
from statistics import mean


def solve(n):
    if n==1:
        cases = [(i,x,run(i,x)["summary"]) for i,x in ((1,3),(1,7),(16,1),(20,2),(28,4),(31,1))]
        assert [r[2] for r in cases]==[1,0,108,0,1,0]
        return dict(cases=cases,decision="Require the role guard, reject excess lengths and strengthen frame integrity.")
    if n==2:
        decisions = [boot(4),boot(4,True),boot(4,False,True),boot(2)]
        restarts = [[cut,*[update(cut,corrupt,ok)[-1] for corrupt,ok in ((False,True),(True,True),(False,False))]] for cut in range(8)]
        assert decisions==[(1,1),(0,0),(0,0),(1,0)] and all(row[1:]==[3+int(row[0]>=6),3,3] for row in restarts)
        return dict(auth_and_policy=decisions,cut_good_changed_unhealthy=restarts)
    if n==3:
        data = []
        for level in (6,2,0):
            sample = run(41,level)
            groups = [[v for i,b,v in sample["rows"] if b==k] for k in (1,0)]
            assert abs(mean(groups[0])-mean(groups[1])-sample["details"]["difference"]) < 1e-5
            data.append([level,run(40,level)["summary"],sample["summary"],sample["details"]["approx_95_normal"]])
        return dict(level_correlation_statistic_interval=data,flags_in_80_null_records=run(42,5)["summary"])
    if n==4:
        with (ROOT/"hardware/simulation.csv").open() as f:
            rtl = list(csv.DictReader(f))
        assert len(rtl)==8
        for row in rtl:
            p = int(row["tick"])
            assert int(row["vote"])==int(p.bit_count()>=2)
            assert int(row["mismatch"])==int(p not in (0,7))
        faults = [[x,int(bool(x&1)),int(lab54(x)["summary"]>0),int(x not in (0,7))] for x in range(8)]
        return dict(mask_single_wrong_voted_wrong_alert=faults,rtl_rows=len(rtl),recovery=run(49,2)["rows"])
    if n==5:
        evidence = [solve(i) for i in range(1,5)]
        return dict(components=evidence,release_gate=[run(59,x)["summary"] for x in range(8)],
                    findings=[run(60,x)["summary"] for x in range(8)],scope="Classroom model only")
    raise ValueError("Project number must be 1 to 5.")
