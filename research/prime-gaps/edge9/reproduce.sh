#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 -B summary.py | cmp - summary.txt
bash compile.sh
python3 -B replay.py > build/paired.txt
python3 -B summary.py build/paired.txt paired.txt
python3 -B validate.py > build/checks.txt
# The script enforces a tolerance on floating-point errors.
cmp <(cut -d' ' -f1-9 checks.txt) <(cut -d' ' -f1-9 build/checks.txt)
python3 -B screens.py | cmp - screens.txt
