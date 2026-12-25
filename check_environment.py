import sys, shutil, platform, os
from pathlib import Path
from importlib import metadata


def check():
    root = Path(__file__).resolve().parent
    versions = {}
    for line in (root/"requirements.txt").read_text().splitlines():
        name,pin = line.split("==")
        try:
            version = metadata.version(name)
        except metadata.PackageNotFoundError:
            version = "missing"
        versions[name] = dict(installed=version,expected=pin)
    return dict(python=platform.python_version(),system=platform.system(),architecture=platform.machine(),
                compute="CPU",packages=versions,ready=sys.version_info[:2]==(3,12) and sys.maxsize>2**32 and
                all(v["installed"]==v["expected"] for v in versions.values()),
                optional_tools_folder=Path(os.getenv("VHL_TOOLS",root/"tools")).is_dir())


if __name__=="__main__":
    import json
    info = check()
    print(json.dumps(info,indent=2))
    if not info["ready"]:
        raise SystemExit("Use Python 3.12 and run python lab.py setup in an isolated environment.")
