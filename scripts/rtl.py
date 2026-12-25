"""Run selected hardware checks using a temporary build directory."""
import os, sys, tempfile, subprocess as sp, shutil, csv
from pathlib import Path
from contextlib import chdir
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
HDL = ROOT/"hardware"
suite = Path(os.getenv("VHL_TOOLS",ROOT/"tools"))/"oss-cad-suite"
if suite.is_dir():
    os.environ["PATH"] = os.pathsep.join([str(suite/"bin"),str(suite/"lib"),os.environ["PATH"]])
    os.environ["VERILATOR_ROOT"] = str(suite/"share/verilator")
    os.environ["YOSYSHQ_ROOT"] = str(suite)
with tempfile.TemporaryDirectory() as tmp, chdir(tmp):
    for action in sys.argv[1:] or ["iverilog","verilator","cocotb"]:
        if action=="iverilog":
            sp.run(["iverilog","-g2012","-s","bench","-o","bench.vvp",HDL/"monitor.sv",HDL/"bench.sv"],check=True)
            out = sp.check_output(["vvp","bench.vvp"],text=True)
            rows = [s[6:] for s in out.splitlines() if s.startswith("TRACE,")]
            assert len(rows)==8
            for tick,line in enumerate(rows):
                ready=int(tick in (2,3,6,7))
                expected=[tick,ready,int(tick in (2,6)),int(tick.bit_count()>=2),int(0<tick<7)]
                if list(map(int,line.split(","))) != expected:
                    raise ValueError(f"Unexpected monitor response at tick {tick}")
            print(out)
            (HDL/"simulation.csv").write_bytes(("tick,ready,pulse,vote,mismatch\n"+"\n".join(rows)+"\n").encode())
        elif action=="verilator":
            cmd = "verilator_bin.exe" if os.name=="nt" else "verilator"
            sp.run([cmd,"--version"],check=True)
            sp.run([cmd,"--lint-only","-Wall",HDL/"monitor.sv"],check=True)
        elif action in ("cocotb","combined"):
            if action=="combined" and os.name=="nt" and not shutil.which("verilator"):
                raise SystemExit("The combined backend needs the Verilator driver, make, C++ and a compatible cocotb interface. Use iverilog verilator cocotb for separate simulation and lint on Windows.")
            from cocotb_tools.runner import get_runner
            sys.path.insert(0,str(HDL))
            runner = get_runner("verilator" if action=="combined" else "icarus")
            runner.build(sources=[HDL/"monitor.sv"],hdl_toplevel="monitor",timescale=("1ns","1ps"),build_dir=tmp)
            result = runner.test(hdl_toplevel="monitor",test_module="check_monitor",build_dir=tmp,seed=721)
            report = ElementTree.parse(result)
            assert report.findall(".//testcase") and not any(report.findall(".//"+tag) for tag in ("failure","error","skipped"))
        else:
            raise SystemExit("Choose iverilog, verilator, cocotb or combined.")
