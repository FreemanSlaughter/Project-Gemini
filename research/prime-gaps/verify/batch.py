"""Build or independently replay prime certificates for mvojvoda's eight D gaps."""

import argparse
import math
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Source: primegap-list-project/prime-gap-list, allgaps.sql, December 19, 2026.
# Gap, multiplier, and left distance. All use the same 1439# / 2310.
GAPS = {
    59302: (1223553299725363, 37096),
    59088: (201504264571199, 21332),
    57396: (1028561919506207, 26880),
    57006: (25769303913071, 30908),
    56982: (25394073504871, 26730),
    56952: (441041839285477, 14956),
    56784: (201151426732139, 32138),
    56406: (201261502249139, 37194),
}
PRIMORIAL = math.prod(
    k for k in range(2, 1440) if all(k % d for d in range(2, math.isqrt(k) + 1))
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true", help="build missing certificates")
    parser.add_argument("--output-dir", type=Path, default=HERE / "proofs")
    parser.add_argument("gaps", nargs="*", type=int, help="default: all eight")
    args = parser.parse_args()
    if args.generate:
        args.output_dir.mkdir(exist_ok=True, parents=True)
    for g in args.gaps or GAPS:
        k, left = GAPS[g]
        p = k * (PRIMORIAL // 2310) - left
        cert = args.output_dir / f"{g}.tsv"
        proof = args.output_dir / f"{g}.json"
        print(f"Checking G={g}, P={k} * 1439# / 2310 - {left}", flush=True)
        if args.generate:
            if not proof.exists():
                subprocess.run([sys.executable, HERE / "certify.py", str(p), str(g), proof],
                               check=True)
            if not cert.exists():
                subprocess.run([HERE / "gapcheck", str(p), str(g), cert], check=True)
        with cert.open(encoding="ascii") as f:
            if f.readline().split() != ["gap-v1", str(p), str(g)]:
                raise SystemExit(f"Wrong endpoints for gap {g}")
        subprocess.run([sys.executable, HERE / "replay.py", cert, proof], check=True)
    print("Verified all selected gaps")


if __name__ == "__main__":
    main()
