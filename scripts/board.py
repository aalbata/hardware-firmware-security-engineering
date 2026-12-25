"""Build or inspect only the included educational firmware."""
from pathlib import Path
import os, sys, subprocess as sp, time, shutil, json, re, tempfile
from elftools.elf.elffile import ELFFile
from capstone import Cs, CS_ARCH_ARM, CS_MODE_THUMB

ROOT = Path(__file__).resolve().parents[1]
FW = ROOT / "firmware"
TOOLS = Path(os.getenv("VHL_TOOLS", ROOT / "tools"))
FLAGS = ["-target","thumb-freestanding-eabi","-mcpu=cortex_m3","-nostdlib","-fno-stack-protector",
         "-fno-unwind-tables","-fno-sanitize=all","-Wl,-T,layout.ld","-Wl,-e,reset","-g0"]


def tool(name, pattern):
    path = shutil.which(name) or next(TOOLS.glob(pattern), None)
    if not path:
        raise SystemExit(f"Install {name} or set VHL_TOOLS to the unpacked tool directory.")
    return str(path)


def compile_images():
    for opt in ("0", "2"):
        target = FW / f"logger{opt}.elf"
        sp.run([sys.executable,"-m","ziglang","cc",*FLAGS,"-O"+opt,"logger.c","-o",target.name],
               cwd=FW,check=True)
        with target.open("rb") as src:
            elf = ELFFile(src)
            data = bytearray()
            for s in sorted((s for s in elf.iter_sections() if s["sh_flags"] & 2),key=lambda s:s["sh_addr"]):
                data.extend(bytes(s["sh_addr"]-len(data)))
                data.extend(s.data())
            (FW/f"logger{opt}.bin").write_bytes(data)
            section = elf.get_section_by_name(".text")
            for ins in Cs(CS_ARCH_ARM,CS_MODE_THUMB).disasm(section.data(),section["sh_addr"]):
                print(opt,hex(ins.address),ins.mnemonic,ins.op_str)
    raw = (FW/"logger2.bin").read_bytes()
    lines = []
    for i in range(0,len(raw),16):
        block = raw[i:i+16]
        fields = bytes([len(block),i>>8,i&255,0])+block
        lines.append(":"+fields.hex().upper()+f"{(-sum(fields))&255:02X}")
    (FW/"logger.hex").write_bytes(("\n".join(lines+[':00000001FF'])+'\n').encode())


def emulate(which):
    image = (FW/"logger2.elf").as_posix()
    if which == "qemu":
        exe = tool("qemu-system-arm","xpack*/bin/qemu-system-arm.exe")
        args = [exe,"-M","mps2-an385","-display","none","-qmp","stdio","-serial","null","-nic","none","-kernel",image]
        commands = "".join(json.dumps(c,separators=(",",":"))+"\n" for c in [
            {"execute":"qmp_capabilities"},{"execute":"stop"},
            {"execute":"human-monitor-command","arguments":{"command-line":"xp /9wx 0x20000000"}},
            {"execute":"quit"}])
    else:
        exe = tool("renode","renode*/renode.exe")
        args = [exe,"--disable-xwt","--console","--plain"]
        commands = ('mach create\nmachine LoadPlatformDescription @logger.repl\nsysbus LoadELF @logger2.elf\n'
                    'emulation RunFor "0.002"\n' +
                    ''.join(f"sysbus ReadDoubleWord 0x{0x20000000+4*i:X}\n" for i in range(9)) + "quit\n")
    with sp.Popen(args,cwd=FW,stdin=sp.PIPE,stdout=sp.PIPE,stderr=sp.STDOUT) as proc:
        if which == "qemu":
            time.sleep(1.5)
            for command in commands.splitlines():
                proc.stdin.write((command+"\n").encode())
                proc.stdin.flush()
                time.sleep(0.25)
            commands = ""
        try:
            buf = proc.communicate(commands.encode(),timeout=65)[0]
        except sp.TimeoutExpired:
            proc.kill()
            print(proc.communicate()[0].decode(errors="replace")[-1500:])
            raise
    out = buf.decode(errors="replace").replace("\r","")
    print(out[-1500:])
    if which == "qemu":
        dumps = [json.loads(line)["return"] for line in out.splitlines()
                 if line.startswith('{"return": "') and "20000000:" in line]
        if len(dumps)!=1:
            raise ValueError("Expected one QEMU mailbox dump")
        lines = dumps[0].splitlines()
        if [int(s.split(":")[0],16) for s in lines] != [0x20000000,0x20000010,0x20000020]:
            raise ValueError("Unexpected mailbox addresses")
        words = [int(w,16) for line in lines for w in line.split(":")[1].split()]
    else:
        words = [int(w,16) for w in re.findall(r"(?m)^\s*(0x[0-9a-fA-F]{8})\s*$",out)]
    expected = [0]*7+[1,0x53414645]
    if words != expected:
        raise ValueError(f"Unexpected mailbox {words}")
    return words


if __name__ == "__main__":
    for action in sys.argv[1:] or ["build"]:
        if action=="build":
            compile_images()
        elif action in ("qemu","renode"):
            print(action,emulate(action))
        else:
            raise SystemExit("Choose build, qemu or renode.")
