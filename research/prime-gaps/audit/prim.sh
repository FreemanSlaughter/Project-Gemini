#!/usr/bin/env bash
set -euo pipefail
n=34913
printf '1 %s 185069 3\n1 %s 1 3\n1 %s -1 3\n' "$n" "$n" "$n" >audit/primjobs
awk 'NR<=256 {print 1,34913,-$1,3}' "oeis/targets/$n#.eligible" >>audit/primjobs
audit/sprp <audit/primjobs >audit/prim.log
