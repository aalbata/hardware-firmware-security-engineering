"""Check the published lessons, links and offline teaching materials."""
from html import escape
from hashlib import sha256
from zipfile import ZipFile

import pytest

from course import ROOT
from teaching import SCENES, SHORT, weeks, lesson


@pytest.mark.parametrize("row", weeks(), ids=[f"Week {j}" for j in range(1,17)])
def test_lesson(row):
    lab, name, _, week, scene = row[:5]
    guide = (ROOT/"instructor/index.html").read_text(encoding="utf8")
    slides = (ROOT/"instructor/slides.html").read_text(encoding="utf8")
    _, plan, deck = lesson(row)
    assert len(deck)==5 and plan and scene in SCENES
    assert f'slides.html#week-{week}-1' in guide
    assert f'../experiments.html#{scene}' in guide
    assert len(lab)==2 and f'#lab-{lab}"' in guide
    assert escape(name) in guide and f'href="{lab}.md"' in guide
    for n,(heading, body, notes) in enumerate(deck,1):
        part = slides.split(f'id="week-{week}-{n}"',1)[1].split("</section>",1)[0]
        assert body and escape(heading) in part and notes and escape(notes) in part


def test_field_cases():
    assert len(set(SHORT))==6 and set(SHORT)<=set(range(1,17))
    script = (ROOT/"webapp/experiments.js").read_text(encoding="utf8")
    for scene in SCENES:
        assert script.count('id:"'+scene+'"')==1
    book = (ROOT/"textbook/book.md").read_text(encoding="utf8")
    for number in range(1,7):
        assert f"Field case {number} " in book
    assert "146.4" in book and "33.6" in book


def test_offline_kit():
    with ZipFile(ROOT/"instructor/teaching-kit.zip") as source:
        assert source.testzip() is None
        entries = source.read("teaching-kit/SHA256SUMS").decode().splitlines()
        assert len(entries)+1==len(source.namelist())
        for entry in entries:
            expected, name = entry.split("  ",1)
            assert ".." not in name and not name.startswith("/")
            content = source.read("teaching-kit/"+name)
            assert sha256(content).hexdigest()==expected
            if name.endswith("index.html"):
                assert b"teaching-kit.zip" not in content
            elif name!="Read me.txt":
                assert content==(ROOT/name).read_bytes()
        for file in ["index.html","instructor/slides.html","experiments.html","Start Here.html",
                     "textbook/design-workbook.pdf","textbook/museum-worksheets.pdf","instructor/teaching-guide.pdf"]:
            assert "teaching-kit/"+file in source.namelist()
