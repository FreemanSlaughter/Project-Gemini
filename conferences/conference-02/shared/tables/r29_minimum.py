"""Exact scalar inequalities for the one-sided rough-sector corollary.

The --red control uses the unrestricted subset density in both cases.
It must fail the margin. The integral arguments are in Appendix C.
"""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path


def prices(red):
    p = Q(31, 10)
    c = Q(3, 5) if red else Q(1, 3)
    out = {}
    for width, eta in [(8, Q(1, 8)), (6, Q(1, 50))]:
        n0 = 3 * width
        r = (2 + Q(3, n0)) / width
        assert r == {6: Q(13, 36), 8: Q(17, 64)}[width]
        assert 3 + Q(9, 2*n0) <= Q(13, 4)
        assert 1 + 4*r/p**2 < Q(7, 6)
        assert 26/p**2 + Q(12, 5)*Q(7, 6) < Q(28, 5)
        area = Q(28, 5)*r**2
        if width == 8:
            assert Q(3, 10)*area < eta
        row = dict(ratio=r, allowance=eta, reference=c*area,
                   unsigned_half=Q(3, 10)*area,
                   margin=Q(4, 15)-eta-c*area)
        if row["margin"] <= 0:
            raise SystemExit(f'failed at {width}t with margin {row["margin"]}')
        out[str(width)] = {key: dict(num=q.numerator, den=q.denominator)
                           for key, q in row.items()}
    assert (1-Q(4, 15)-Q(1, 40))**2 > Q(1, 2)
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--red", action="store_true")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    file = Path(__file__).with_suffix(".json")
    result = prices(args.red)
    if args.write:
        file.write_text(json.dumps(result, indent=2) + "\n")
    if result != json.loads(file.read_text()):
        raise SystemExit("data mismatch")
    print("Both weighted minima give P>1/40 at gap two, t>=6")
