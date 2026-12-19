#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
base=$PWD
root=${1:-"$base/.."}
root=$(realpath "$root")
mkdir -p generated/replay/{generated,cover}
cd generated/replay
compile() {
  g++ -std=c++17 -O3 -march=native "$1" -o "$2" -lgmpxx -lgmp
}
python3 "$base/prepare.py" "$root/covers331"
(
  cd generated
  for name in optimize align evaluate; do
    compile "$name.cpp" "$name"
  done
  ./optimize
  ./align
)
python3 "$base/select359.py" "$root/records/allgaps.sql" --choose > rows.txt
python3 "$base/select359.py" "$root/records/allgaps.sql" > audit.txt
generated/evaluate 42.541 > merit42.txt
generated/evaluate 30.18803 > merit30.txt
python3 generated/cutoffs.py > cutoffs.txt
compile "$base/explore.cpp" explore
./explore > explore.txt
for file in cover/custom.15200.359 rows.txt audit.txt merit42.txt merit30.txt cutoffs.txt explore.txt; do
    cmp "$file" "$base/$file"
done
echo 'Cover and model comparison passed'
if [[ "${2:-}" == pilot ]]; then
    compile "$base/pilot.cpp" pilot
    ./pilot 63119791 128 1 > pilot.txt 2> pilot.log
    cmp pilot.txt "$base/pilot.txt"
    python3 "$base/checkpilot.py"
fi
