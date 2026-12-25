"""Check the published book without a browser, network or typesetting software."""
import json
import zipfile
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

from course import ROOT
from guided import records


def test_source_links():
    class Anchors(HTMLParser):
        def __init__(self,body):
            super().__init__()
            self.links=[]
            self.feed(body)
            self.close()

        def handle_starttag(self,tag,attrs):
            if tag=="a" and "href" in dict(attrs):
                self.links.append(dict(attrs)["href"])

    book=ROOT/"textbook"
    refs=json.loads((ROOT/"references/validation.json").read_bytes())
    html=Anchors((book/"book.html").read_text(encoding="utf-8"))
    with zipfile.ZipFile(book/"book.epub") as z:
        content=z.read("book.xhtml")
        ET.fromstring(content)
        epub=Anchors(content.decode("utf-8"))
    for ref in refs:
        for edition in (html,epub):
            assert edition.links.count(ref["url"])==1


def test_book_navigation():
    import re
    from opening import FRONT,folio
    raw=(ROOT/"textbook/book.md").read_text(encoding="utf-8")
    pages=re.split(r'<a id="s\d+"></a>',raw)[1:]
    assert len(pages)==390 and "Chapter 01" in pages[FRONT]
    assert folio(FRONT+1)=="1" and folio(9)=="ix"
    assert all(term in pages[i-1] for i,term in [(5,"Preface"),(6,"Who This Book Is For"),
        (7,"How to Use This Book"),(8,"Roadmap Through the Book"),(390,"About the Author")])
    contents="\n".join(pages[2:4])
    entries=re.findall(r"\]\(#s(\d+)\)    (\w+)",contents)
    assert len(entries)==50
    assert all(folio(int(n))==label for n,label in entries)
    assert len({int(n) for n,label in entries})==50


def test_reader_pages():
    import re
    from lab import ASSETS
    from opening import folio

    html=(ROOT/"textbook/book.html").read_text(encoding="utf-8")
    pages=re.findall(r'<section data-folio="([^"]+)" id="s(\d+)">',html)
    assert pages==[(folio(n),str(n)) for n in range(1,391)]
    for name in ("display","reader"):
        script=ROOT/ASSETS[f"/webapp/{name}.js"]
        assert script.read_text(encoding="utf-8").strip() in html
    assert (ROOT/"webapp/reader.css").read_text(encoding="utf-8").strip() in html
    assert html.count('<figure>')==69
    assert html.count('id="reading"')==1


def test_diagram_examples():
    from decisions import PATHS,render
    for i,ch in enumerate(PATHS,1):
        diagram=(ROOT/f"figures/decision-{i}.svg").read_text(encoding="utf-8")
        assert diagram==render(ch)
        assert len(ET.fromstring(diagram).findall(".//{*}line"))==5
    required=records(1)[7]["rows"]
    assert [row[4] for row in required]==[0]*7+[1]
    assert [records(9)[x]["summary"] for x in (6,7)]==[14134,-1]
    assert (ROOT/"firmware/logger2.elf").stat().st_size==66268
    raw=(ROOT/"firmware/logger2.bin").read_bytes()
    assert len(raw)==124 and [row[-1] for row in records(16)[1]["rows"]]==[8,108,8]
    for x,d in enumerate(records(28)):
        assert sum(row[-1] for row in d["rows"])==(x+1 if x<4 else 0)
    for cut,d in enumerate(records(37)):
        assert d["summary"]==3+(cut>=6)
    for x,d in enumerate(records(54)):
        for intended,a,b,c,actual,alarm in d["rows"]:
            assert alarm==(0<x<7)
            assert (actual!=intended)==(x.bit_count()>=2)
