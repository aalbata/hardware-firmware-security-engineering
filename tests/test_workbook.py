"""Keep the two student workbook formats aligned with the course and lab records."""
import re
from html import escape

import pytest

from course import ROOT, lines
from lab import ASSETS
from opening import folio
from study import problems, PROBLEM_LABS, REVIEW_LABS
from workbook import prompts_by_item


def test_workbook_access():
    home = lines("index.html")
    assert 'download href="textbook/design-workbook.pdf"' in home
    assert 'href="textbook/workbook.html"' in home
    assert 'href="textbook/workbook.html"' in lines("Start Here.html")
    assert 'href="/workbook.html"' in lines("webapp/index.html")
    for url in ("/workbook.html", "/design-workbook.pdf", "/webapp/workbook.js", "/webapp/workbook.css"):
        assert (ROOT/ASSETS[url]).is_file()
    assert (ROOT/"textbook/design-workbook.pdf").read_bytes().startswith(b"%PDF-")
    assert 'download href="design-workbook.pdf"' in lines("textbook/workbook.html")


def test_workbook_structure():
    content = lines("textbook/workbook.html")
    assert content.count("<textarea ") == 90
    assert content.count("<option ") == 30
    assert "## Worked solution" not in content
    assert len(set(re.findall(' id="([^"]+)"', content))) == content.count(' id="')
    assert len(prompts_by_item()) == 30


@pytest.mark.parametrize("key", list(problems()))
def test_workbook_sheet(key):
    title, *parts = problems()[key]
    position = list(problems()).index(key)
    home = lines("index.html")
    book = lines("textbook/book.html")
    workbook = lines("textbook/workbook.html")
    sheet = workbook.split(f'<section id="item-{key}"', 1)[1].split("</section>", 1)[0]
    assert f'href="textbook/workbook.html#item-{key}"' in home
    number = int(re.search(r'href="book.html#s(\d+)"', sheet)[1])
    page = book.split(f'<section data-folio="{folio(number)}" id="s{number}">', 1)[1].split("</section>", 1)[0]
    assert f'href="workbook.html#item-{key}"' in page
    assert f"Textbook page {folio(number)}" in sheet
    assert f"Workbook page {position+3}" in sheet
    assert escape(title) in sheet and escape(title) in page
    boundary = parts.index("## Worked solution")
    assert all(escape(t) in sheet for t in parts[:boundary])
    assert escape(parts[boundary+1]) not in sheet
    labs = REVIEW_LABS[int(key[1:])-1] if key.startswith("R") else PROBLEM_LABS[int(key)-1]
    assert [int(n) for n in re.findall(r"#lab-(\d+)", sheet)] == list(labs)
    for k, prompt in enumerate(prompts_by_item()[key], 1):
        assert f'for="q-{key}-{k}"' in sheet and f'<textarea id="q-{key}-{k}"' in sheet
        assert escape(prompt) in sheet
