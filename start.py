"""Prepare a local virtual environment once and open the course."""
import argparse, os, sys, subprocess as sp
from pathlib import Path

root=Path(__file__).resolve().parent
runner=root/".venv"/("Scripts/python.exe" if os.name=="nt" else "bin/python")
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("--check",action="store_true",help="install and check the course without opening a browser")
args=p.parse_args()
if sys.version_info[:2]!=(3,12) or sys.maxsize<=2**32:
    raise SystemExit("Use Python 3.12 for the tested setup. See docs/installation.md.")
os.environ.update(PYTHONDONTWRITEBYTECODE="1",OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1")
if not runner.is_file():
    sp.run([sys.executable,"-m","venv",str(root/".venv")],check=True)
if sp.run([runner,root/"lab.py","doctor"],stdout=sp.DEVNULL).returncode:
    sp.run([runner,"-m","pip","install","--only-binary=:all:","-r",root/"requirements.txt"],check=True)
sp.run([runner,root/"lab.py","doctor"],check=True)
if not args.check:
    try:
        raise SystemExit(sp.call([runner,root/"lab.py","serve","--open"]))
    except KeyboardInterrupt:
        pass
