#!/usr/bin/env python3
"""Master runner for lanes/cusp-lantern/ (Round 12, Island 4):
runs all 4 verification suites and all 8 --red negative controls.
"""
import os
import pathlib
import subprocess
import sys
import time

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")

HERE = pathlib.Path(__file__).resolve().parent
SUITES = [
    ("r12_seam_a_symplectic_and_moat.py", ["symp", "moat"]),
    ("r12_seam_c_global_koszul.py", ["charshift", "evenM"]),
    ("r12_tier2_amgm_charp.py", ["unweighted", "smallfield"]),
    ("r12_seam_d_fast_eps_and_richardson.py", ["eps2", "rawmid"]),
]


def main():
    t0 = time.time()
    passed_green = 0
    passed_red = 0
    for script, reds in SUITES:
        path = str(HERE / script)
        r = subprocess.run([sys.executable, path], capture_output=True, text=True)
        print(f"=== {script} (rc={r.returncode}) ===")
        print(r.stdout.strip())
        if r.returncode != 0:
            print(r.stderr)
            sys.exit(1)
        passed_green += 1
        for flag in reds:
            rr = subprocess.run([sys.executable, path, "--red", flag], capture_output=True, text=True)
            print(f"  [--red {flag}] rc={rr.returncode}: {rr.stdout.strip()}")
            if rr.returncode != 0:
                print(rr.stderr)
                sys.exit(1)
            passed_red += 1
    dt = time.time() - t0
    print(f"LANE COMPLETE: {passed_green}/{len(SUITES)} suites PASS, {passed_red}/8 --red controls REJECTED AS EXPECTED in {dt:.2f}s")


if __name__ == "__main__":
    main()
