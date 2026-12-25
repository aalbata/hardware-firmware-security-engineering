"""Local entry point. Browser runs are read-only and use the same models."""
import argparse, json, sys, os, time, subprocess, webbrowser
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer as HTTPServer
from course import ROOT, LABS, CHAPTERS, run, sweep, svg, dump, source, compare
from check_environment import check

OUTPUT = Path(os.getenv("VHL_OUTPUT",ROOT/"work"))


def api(path,q):
    if path=="/api/course":
        return dict(labs=LABS,chapters=CHAPTERS)
    if path=="/api/questions":
        return json.loads((ROOT/"assessments/bank.json").read_text(encoding="utf-8"))
    if path=="/api/image":
        return dict(image=list((ROOT/"firmware/logger2.bin").read_bytes()),
                    rtl=(ROOT/"hardware/simulation.csv").read_text().splitlines())
    n = int(q["lab"][0])
    if n not in LABS:
        raise ValueError("Unknown lab")
    mode = q.get("mode",["normal"])[0]
    if mode not in (("normal","changed","unhealthy") if n==37 else ("normal",)):
        raise ValueError("Unknown scenario for this lab")
    if path=="/api/run":
        result = run(n,int(q["x"][0]))
        if n==37:
            from models import update
            if mode!="normal":
                result["rows"]=[[i,*update(i,mode=="changed",mode!="unhealthy")] for i in range(8)]
                result["summary"]=result["rows"][result["x"]][-1]
                result["details"].update(active="A",scenario=mode)
        return dict(result=result,svg=svg(result),source=source(n))
    if path=="/api/sweep":
        if n==37 and mode!="normal":
            from models import update
            return [update(i,q["mode"][0]=="changed",q["mode"][0]!="unhealthy")[-1] for i in range(8)]
        return [r["summary"] for r in sweep(n)]
    raise KeyError(path)


ASSETS = {"/":"webapp/index.html","/style.css":"webapp/style.css","/app.js":"webapp/app.js",
          "/workbook.html":"textbook/workbook.html","/design-workbook.pdf":"textbook/design-workbook.pdf",
          "/webapp/workbook.css":"webapp/workbook.css","/webapp/workbook.js":"webapp/workbook.js",
          "/experiments.html":"experiments.html","/museum-worksheets.pdf":"textbook/museum-worksheets.pdf",
          "/webapp/experiments.css":"webapp/experiments.css","/webapp/experiments.js":"webapp/experiments.js",
          "/webapp/campus.css":"webapp/campus.css","/webapp/display.js":"webapp/display.js",
          "/webapp/reader.js":"webapp/reader.js",
          "/book":"textbook/book.html","/image.bin":"firmware/logger2.bin","/book.pdf":"textbook/book.pdf"}
TYPES = {".html":"text/html; charset=utf-8",".css":"text/css",".js":"text/javascript; charset=utf-8",
         ".pdf":"application/pdf",".bin":"application/octet-stream"}


for _file in ("studio.html","webapp/study.js","webapp/studio.css","webapp/studio.js",
              "webapp/studio-data.js","webapp/passages.js","webapp/volume.js","textbook/volume-two.html",
              "textbook/volume-two.pdf","textbook/book.html","textbook/workbook.html",
              "textbook/design-workbook.pdf"):
    ASSETS["/"+_file]=_file


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        host = self.headers.get("Host","")
        if host not in {f"127.0.0.1:{self.server.server_port}",f"localhost:{self.server.server_port}"}:
            return self.send_error(403)
        u = urlsplit(self.path)
        try:
            if u.path in ("/volume-two.html","/index.html","/textbook/book.html","/textbook/workbook.html","/Start%20Here.html"):
                dest={"/volume-two.html":"/textbook/volume-two.html","/textbook/book.html":"/book","/textbook/workbook.html":"/workbook.html"}.get(u.path,"/")
                self.send_response(302)
                self.send_header("Location",dest)
                self.end_headers()
                return
            if u.path in ASSETS:
                p = ROOT/ASSETS[u.path]
                payload,kind = p.read_bytes(),TYPES[p.suffix]
                if u.path=="/experiments.html":
                    payload=(payload.replace(b"Start%20Here.html#",b"/#").replace(b'Start%20Here.html"',b'/"')
                             .replace(b"textbook/book.html",b"/book").replace(b'href="index.html"',b'href="/"')
                             .replace(b"Course home",b"Live laboratory"))
                if u.path=="/book":
                    # The standalone book embeds the reader. The server permits only local script URLs.
                    start,tag,rest=payload.partition(b"</main><script>")
                    if tag:
                        payload=(start+b'</main><script src="/webapp/display.js"></script>'
                                 b'<script src="/webapp/reader.js"></script><script src="/webapp/passages.js"></script>'+rest.partition(b"</script>")[2])
                if u.path in ("/book","/workbook.html"):
                    payload=(payload.replace(b"../Start%20Here.html#",b"/#")
                             .replace(b"../index.html",b"/").replace(b'href="book.html',b'href="/book').replace(b"Course home",b"Live laboratory"))
            elif u.path.startswith("/api/"):
                payload = json.dumps(api(u.path,parse_qs(u.query,max_num_fields=5)),allow_nan=False).encode()
                kind = "application/json"
            else:
                return self.send_error(404)
        except (KeyError,IndexError,ValueError):
            return self.send_error(400,"Check the lab number and input range")
        except FileNotFoundError:
            return self.send_error(404)
        self.send_response(200)
        self.send_header("Content-Type",kind)
        self.send_header("Content-Length",str(len(payload)))
        self.send_header("Content-Security-Policy","default-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; frame-ancestors 'none'")
        self.send_header("X-Content-Type-Options","nosniff")
        self.send_header("Cache-Control","no-store")
        self.end_headers()
        self.wfile.write(payload)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action",choices="list doctor setup run test results visualize report serve capstone".split())
    p.add_argument("--lab",type=int,choices=LABS,metavar="01..60")
    p.add_argument("--all",action="store_true")
    p.add_argument("--x",type=int,choices=range(8))
    p.add_argument("--port",type=int,default=18947)
    p.add_argument("--open",action="store_true")
    p.add_argument("--project",type=int,choices=range(1,6))
    a = p.parse_args()
    cmd,n = a.action,a.lab
    if cmd=="setup":
        if sys.prefix==sys.base_prefix:
            p.error("Create a virtual environment first with python -m venv .venv and use its Python.")
        return subprocess.call([sys.executable,"-m","pip","install","-r",str(ROOT/"requirements.txt")])
    if cmd=="list":
        for i,item in LABS.items():
            print(f"{i:02}   {item['title']}  (Chapter {item['ch']})")
        return 0
    status = check()
    if cmd=="doctor":
        print(json.dumps(status,indent=2))
        return int(not status["ready"])
    if not status["ready"]:
        p.error("Run python lab.py doctor and install the pinned requirements.")
    if cmd=="serve":
        if not 0<=a.port<=65535:
            p.error("Use a port from 0 through 65535.")
        try:
            local=HTTPServer(("127.0.0.1",a.port),Handler)
        except (PermissionError,OSError) as exc:
            if a.port!=18947:
                p.error(f"Cannot bind that port ({exc}). Try --port 0.")
            print("The usual port is unavailable. Using a temporary local port.")
            local=HTTPServer(("127.0.0.1",0),Handler)
        with local as server:
            url=f"http://127.0.0.1:{server.server_port}/"
            print(f"Open {url}   Stop with Ctrl+C",flush=True)
            if a.open:
                webbrowser.open(url)
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                pass
        return 0
    if cmd=="capstone":
        from projects import solve
        for i in ([a.project] if a.project else range(1,6)):
            result = solve(i)
            dump(OUTPUT/f"project{i}.json",result)
            print(json.dumps(result,indent=2))
        return 0
    if not n and not a.all:
        p.error("Select --lab 01 or --all.")
    if cmd=="test":
        args = [sys.executable,"-m","pytest","-p","no:cacheprovider","-q",str(ROOT/"tests")]
        if n:
            args[-1]=str(ROOT/"tests/test_models.py")+f"::test_lab[{n:02}]"
        return subprocess.call(args,cwd=ROOT)
    for i in ([n] if n else LABS):
        start = time.perf_counter()
        x = a.x if a.x is not None else LABS[i]["pair"][0]
        dest = OUTPUT/f"{i:02}-{x}"
        if cmd=="results":
            local = dest.with_suffix(".json")
            cached = ROOT/f"results/raw/{i:02}.json"
            print(local.read_text(encoding="utf-8") if local.exists() else
                  json.dumps(json.loads(cached.read_text(encoding="utf-8"))[x],indent=2))
            continue
        d = run(i,x)
        dump(dest.with_suffix(".json"),d)
        if cmd=="visualize":
            dest.with_suffix(".svg").write_bytes(svg(d).encode())
            print(dest.with_suffix(".svg"))
        elif cmd=="report":
            path = OUTPUT/f"report-{i:02}.md"
            path.write_bytes((f"# {LABS[i]['title']}\n\n{compare(i)}\n\n"+
                "\n".join(f"- {v['x']} gives {v['summary']} for {v['metric']}." for v in sweep(i))+
                "\n\n"+LABS[i]["limit"]+"\n").encode())
            print(path)
        else:
            print(json.dumps(d,indent=2))
        with (OUTPUT/"events.jsonl").open("a",encoding="utf-8") as f:
            f.write(json.dumps(dict(command=cmd,lab=i,x=x,elapsed_s=time.perf_counter()-start,environment=status))+"\n")
    return 0


if __name__=="__main__":
    sys.exit(main())
