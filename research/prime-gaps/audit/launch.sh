#!/usr/bin/env bash
# Run from the extracted root after generating audit/sieve9225.
set -euo pipefail
pids=()
for i in 0 1 2 3; do
    awk -v lane="$i" '$2==0 && j++%4==lane {print 10,9225,$1,3}' audit/sieve9225 >"audit/jobs$i"
    audit/sprp <"audit/jobs$i" >"audit/check$i" 2>"audit/err$i" &
    pids+=($!)
done
for pid in "${pids[@]}"; do wait "$pid"; done
python3 audit/validate.py
