"""Check every listed course file against the distribution manifest."""
import hashlib
from pathlib import Path

root = Path(__file__).resolve().parents[1]
bad=[]
entries=(root/"SHA256SUMS").read_text(encoding="utf-8").splitlines()
for entry in entries:
    expected,name = entry.split("  ",1)
    path=(root/name).resolve()
    if root not in path.parents or not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest()!=expected:
        bad.append(name)
if bad:
    raise SystemExit("Check these files\n"+"\n".join(bad))
print(f"Verified {len(entries)} files.")
