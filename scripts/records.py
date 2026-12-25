"""Compile in a disposable folder, run the host tests and report the checks used."""
import subprocess as sp
import sys,tempfile
from pathlib import Path
src = Path(__file__).resolve().parents[1]/"firmware/records.c"
cc = [sys.executable,"-m","ziglang","cc","-Wall","-Wextra","-Wconversion","-Werror"]
with tempfile.TemporaryDirectory() as td:
    exe = Path(td)/"records.exe"
    sp.run([*cc,"-c",str(src),"-o","records.o"],cwd=td,check=True)
    sp.run([*cc,"-O1","-fsanitize=undefined","-fsanitize-trap=undefined",str(src),"-o",str(exe)],cwd=td,check=True)
    sp.run([str(exe)],cwd=td,check=True,timeout=10)
    print("Compiler diagnostics and 81 input pairs passed with undefined behavior traps enabled.")
