#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
if [ ! -x .venv/bin/python ]; then "${PYTHON:-python3}" -m venv .venv; fi
file=requirements.txt
if [ "${1:-}" = "--full" ]; then file=requirements.lock; fi
.venv/bin/python -m pip install --only-binary=:all: -r "$file"
.venv/bin/python lab.py doctor
printf '%s\n' 'Start with .venv/bin/python lab.py serve --open'
