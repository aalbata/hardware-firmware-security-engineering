"""Package the same browser controls with the recorded sweeps for offline replay."""
import json
from course import ROOT, LABS
from lab import api


def publish_offline():
    assets = {url:api(url,{}) for url in ("/api/course","/api/questions","/api/image")}
    for n in LABS:
        for mode in (("normal","changed","unhealthy") if n==37 else ("normal",)):
            assets[f"{n}-{mode}"]=[api("/api/run",dict(lab=[n],x=[x],mode=[mode])) for x in range(8)]
    text=json.dumps(assets,ensure_ascii=True,separators=(",",":"),allow_nan=False)
    (ROOT/"webapp/records.js").write_bytes(("window.courseRecords="+text+";\n").encode())
    page=(ROOT/"webapp/index.html").read_text(encoding="utf-8")
    page=(page.replace('href="/style.css"','href="webapp/style.css"')
              .replace('<script defer src="/app.js">','<script defer src="webapp/records.js"></script><script defer src="webapp/app.js">')
              .replace('href="/"','href="index.html"').replace('<nav>','<nav><a href="index.html#course">Course directory</a>').replace('href="/book"','href="textbook/book.html"')
              .replace('href="/book.pdf"','href="textbook/book.pdf"')
              .replace('href="/workbook.html"','href="textbook/workbook.html"')
              .replace('href="/experiments.html"','href="experiments.html"')
              .replace("Local CPU","Offline replay").replace("Opening the lab…","Opening recorded traces…")
              .replace("The command line and this viewer call the same function.","This viewer replays saved results. Use the Python workbench to execute this code.")
              .replace('<main id="main">','<main id="main"><small>Recorded results · Open Field guide for instructions. Use python start.py for live calculations.</small>'))
    (ROOT/"Start Here.html").write_bytes(page.encode())
