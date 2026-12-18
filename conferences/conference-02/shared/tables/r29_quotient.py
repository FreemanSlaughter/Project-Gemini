"""Arithmetic for the endpoint quotient. The integral bounds are on paper."""
import argparse
from fractions import Fraction
import json
from math import comb
from pathlib import Path


def certificate(red=False):
    data = {}
    for m in (4, 6, 96):
        # Constant term of (2 - z - z^-1)^(m/2).
        coeff = {0: 1}
        for _ in range(m // 2):
            coeff = {j: 2*coeff.get(j, 0) - coeff.get(j-1, 0) - coeff.get(j+1, 0)
                     for j in range(min(coeff)-1, max(coeff)+2)}
        mean = coeff[0]
        assert mean == comb(m, m // 2)
        threshold = 3 + Fraction(mean-2, m)
        least = int(threshold) + 1
        assert least-1 <= threshold < least
        if m == 6:
            assert threshold == 6
        trial = 6 if red and m == 96 else least
        if trial <= threshold:
            raise SystemExit(f"decay {trial} fails strict threshold {threshold} at moment {m}")
        data[str(m)] = {
            key: {"num": value.numerator, "den": value.denominator}
            for key, value in {"mean": mean, "strict_threshold": threshold,
                               "least_integer": least}.items()}
    return data


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--red", action="store_true")
    p.add_argument("--write", action="store_true")
    args = p.parse_args()
    result = certificate(args.red)
    path = Path(__file__).with_suffix(".json")
    if args.write:
        path.write_text(json.dumps(result, indent=2) + "\n")
    if result != json.loads(path.read_text()):
        raise SystemExit("table mismatch")
    print("PASS", result["96"])
