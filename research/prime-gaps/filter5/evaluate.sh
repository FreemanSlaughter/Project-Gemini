#!/bin/bash
set -euo pipefail
here=$(pwd)
root=$(cd "${1:-..}" && pwd)
for p in 331 137; do
 python3 -B build.py --engine "$root/highengine" --wheel "$p" --model -o "model$p"
 if [ "$p" == 331 ]; then
  set -- 13900 1 2568339840 64 587
 else
  set -- 4450 4 419200000 96 214
 fi
 (cd "$root/pursuit"; "$here/model$p" "$@" 0) >"estimate$p.txt" 2>"model$p.log"
done
