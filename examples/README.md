# Follow the visitor through two permission rules

After installation, run `python examples/first_decision.py` from the course directory using the environment's Python. The example requires no optional board tools.

```text
Mask 3, case 3, required 0, observed 1
Mask 3, case 7, required 1, observed 1
Mask 7, case 3, required 0, observed 0
Mask 7, case 7, required 1, observed 1
```

The first line exposes the excess grant. Compare it with the third line. Adding the service requirement changes the visitor's result while preserving the technician's approval on the fourth line. In [Lab 01](../labs/01.md), inspect the six other requests before concluding that the complete table agrees.
