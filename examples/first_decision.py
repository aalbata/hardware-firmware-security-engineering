"""Compare one authorized and one unauthorized request with both policies."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from course import run

for mask in (3,7):
    record = run(1,mask)
    by_case = {row[0]:dict(zip(record["columns"],row)) for row in record["rows"]}
    for case in (3,7):
        rule = int(case==7)
        result = by_case[case]["accepted"]
        print(f"Mask {mask}, case {case}, required {rule}, observed {result}")
        assert result == int(case==7 or (mask==3 and case==3))
