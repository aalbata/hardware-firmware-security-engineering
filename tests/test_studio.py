"""Acceptance tests for Volume II, the course desk and instructor imports."""
import csv
import json
import zipfile
from collections import Counter
from xml.etree import ElementTree as ET
import pytest
from course import ROOT,lines
import studio
import classroom


def outputs(n,x):
    return [y for _,_,y in studio.sample(n,x)]


@pytest.mark.parametrize("n,x,expected",[
    (61,6,[0,0,0,0,1,1,1,1]), (62,5,[0,0,0,0,0,1,0,1]),
    (63,4,[0,0,1,1,1,0,0,0]), (64,2,[0,0,0,0,0,0,1,0]),
    (65,6,[3,4,5,6,7,7,7,7]), (66,3,[0,0,1,0,0,1,1,1]),
    (67,6,[6,7,0,1,2,3,4,5]), (68,2,[0,0,1,1,1,1,2,2]),
    (69,5,[11,9,7,5,3,1,-1,-3]), (70,2,[4,3,2,1,0,-1,-2,-3]),
    (71,7,[7,0,1,2,3,4,5,6]), (72,3,[1,1,1,1,2,2,2,2]),
    (73,7,[0,0,0,0,0,0,0,1]), (74,1,[0,0,1,1,0,0,1,1]),
    (75,1,[0,1,1,0,0,1,0,1]), (76,4,[9,22,35,48,61,74,87,100]),
    (77,3,[5,2,3,0,4,1,4,3]), (78,2,[0,0,0,0,0,0,1,0]),
    (79,4,[0,1,1,2,2,2,2,2]), (80,2,[1,1,0,0,1,1,1,1]),
    (81,4,[0,0,0,0,0,1,1,1]), (82,1,[1,1,1,0,0,0,1,1]),
    (83,3,[1,0,1,0,1,0,1,0]), (84,3,[9,7,5,3,1,-1,-3,-5]),
    (85,6,[1,1,1,1,1,1,1,0]), (86,2,[9,8,7,6,5,4,3,2]),
    (87,5,[0,0,0,1,1,1,1,1]), (88,1,[0,1,2,2,3,3,4,5]),
    (89,5,[0,0,0,0,0,0,1,2]), (90,1,[0,0,0,1,0,1,0,1])])
def test_boundary(n,x,expected):
    assert outputs(n,x)==expected


def test_studio_records():
    d=studio.data()
    assert len(d["labs"])==30 and len(d["chapters"])==5
    assert len(d["core"])==25 and len(d["projects"])==5
    assert len(d["cases"])==len({r["ref"] for r in d["cases"]})==19
    assert [n for c in d["chapters"] for n in c["labs"]]==list(range(61,91))
    for l in d["labs"]:
        assert len(l["runs"])==8
        for x,rows in enumerate(l["runs"]):
            assert [r[0] for r in rows]==list(range(8))
            assert rows==studio.sample(l["id"],x)
        a,b=[outputs(l["id"],l[k]) for k in ("a","b")]
        k=l["k"]
        assert a[:k]==b[:k] and a[k]!=b[k]
        ans=[q["answer"] for q in studio.items(l)]
        assert ans[3:7]==[k,b[k]-a[k],sum(x==y for x,y in zip(a,b)),max(abs(x-y) for x,y in zip(a,b))]
    assert json.loads(lines("assessments/studio.json"))==d["questions"]
    for n,x in [(60,0),(91,0),(66,-1),(70,8)]:
        with pytest.raises(ValueError):studio.sample(n,x)


def test_practice_packages():
    bank=list(classroom.records(studio.data()))
    assert len(bank)==len({q["id"] for q in bank})==1010
    assert sum(q['answer'] is None for q in bank)==290
    root=ET.parse(ROOT/"instructor/moodle.xml")
    assert Counter(q.get("type") for q in root.findall("question"))==dict(essay=290,multichoice=360,numerical=360,category=30)
    for q in root.findall("question"):
        if q.get("type") in ("multichoice","numerical"):
            assert len(q.findall('answer[@fraction="100"]'))==1
    with zipfile.ZipFile(ROOT/"instructor/canvas-qti.zip") as z:
        manifest=ET.fromstring(z.read("imsmanifest.xml"))
        paths=[e.get("href") for e in manifest.findall(".//{*}resource")]
        assert len(set(paths))==30
        items=[q for path in paths for q in ET.fromstring(z.read(path)).findall(".//{*}item")]
        assert len(items)==1010
        assert {i.get("ident") for i in items}=={f"item_{q['id']}" for q in bank}
        for item in items:
            choices=item.findall(".//{*}render_choice/{*}response_label")
            if choices:
                assert item.find(".//{*}varequal").text in {v.get("ident") for v in choices}
    assert len(list(csv.reader(lines("instructor/outcomes.csv").splitlines())))==31


def test_teaching_files():
    with zipfile.ZipFile(ROOT/"instructor/course-slides.pptx") as z:
        assert z.testzip() is None
        total=0
        for i in range(1,203):
            notes=ET.fromstring(z.read(f"ppt/notesSlides/notesSlide{i}.xml"))
            assert "Sources" in "".join(notes.itertext())
            page=ET.fromstring(z.read(f"ppt/slides/slide{i}.xml"))
            total+=len(page.findall(".//{*}tbl"))
        assert total==46
    with zipfile.ZipFile(ROOT/"instructor/teaching-kit.zip") as z:
        for f in ["studio.html","webapp/studio-data.js","textbook/volume-two.pdf","instructor/classroom.html",
                  "instructor/moodle.xml","instructor/canvas-qti.zip","instructor/course-slides.pptx"]:
            assert z.read("teaching-kit/"+f)==(ROOT/f).read_bytes()
    assert lines("textbook/volume-two.html").count('<section id="')==65
