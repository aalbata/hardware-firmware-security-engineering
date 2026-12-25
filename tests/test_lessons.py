"""Check the learning materials against live and stored classroom observations."""
from pathlib import Path
import json
import pytest
import guided
from course import ROOT, LABS, CHAPTERS, lab_md, source
from lab import api


@pytest.fixture(scope="module")
def cache():
    s=(ROOT/"webapp/records.js").read_text(encoding="utf8")
    return json.loads(s.removeprefix("window.courseRecords=").removesuffix(";\n"))


@pytest.mark.parametrize("n",LABS,ids=[f"{n:02}" for n in LABS])
def test_walkthrough(n,cache):
    l=LABS[n]
    assert len(set(l["pair"]+[l["extra"]]))==3
    assert all(0<=x<=7 for x in l["pair"]+[l["extra"]])
    data=guided.records(n)
    guide=(ROOT/f"labs/{n:02}.md").read_text(encoding="utf8")
    answers=(ROOT/f"instructor/{n:02}.md").read_text(encoding="utf8")
    assert lab_md(n).strip()==guide.strip()
    for x,index in zip(l["pair"],l["focus"]):
        assert 0<=index<len(data[x]["rows"])
        assert guided.readout(data[x],index) in guide
    for key in ("first","second","help","code_note","predict","trial","calculation"):
        assert l[key] in guide
    assert guided.trial(l,data) in answers
    for x,d in enumerate(data):
        replay=cache[f"{n}-normal"][x]
        assert replay["result"]==d
        assert replay["source"]==source(n)
        assert replay["svg"]==api("/api/run",{"lab":[n],"x":[x]})["svg"]


def test_recovery_agrees_with_project(cache):
    report=json.loads((ROOT/"capstone/2.json").read_text(encoding="utf8"))
    for j,mode in enumerate(("normal","changed","unhealthy"),1):
        records=cache[f"37-{mode}"]
        for x,d in enumerate(records):
            assert d["result"]["summary"]==report["cut_good_changed_unhealthy"][x][j]
            assert d["result"]["rows"][x][-1]==d["result"]["summary"]
            assert d==api("/api/run",dict(lab=[37],x=[x],mode=[mode]))


def test_index_and_lessons(cache):
    assert len({c["tutorial"] for c in CHAPTERS.values()})==25
    assert [i for c in CHAPTERS.values() for i in c["labs"]]==list(range(1,61))
    for field in ("calculation","trial","first","second","reason","help","code_note"):
        assert len({v[field] for v in LABS.values()})==60
    for url in ("/api/course","/api/questions","/api/image"):
        assert cache[url]==json.loads(json.dumps(api(url,{})))
    assert sum(len(value) for key,value in cache.items() if not key.startswith("/"))==496


def test_reading_paths():
    ids={i for c in CHAPTERS.values() for i in c["refs"]}
    reading=json.loads((ROOT/"references/validation.json").read_text(encoding="utf8"))
    import re
    cases={int(i) for i in re.findall(r"\[(\d+)\]", (ROOT/"modules/field.txt").read_text(encoding="utf8"))}
    assert cases==set(range(24,30))
    assert ids | {14,16,17} | cases == {r["id"] for r in reading} == set(range(1,30))
    for ref in reading:
        chapters=[f"Chapter {k}" for k,c in CHAPTERS.items() if ref["id"] in c["refs"]]
        assert all(t in ref["scope"].split(", ") for t in chapters)
