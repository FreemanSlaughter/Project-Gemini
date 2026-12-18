"""Check the rational exponents in the fixed-sign interpolation proof.

The Fourier analysis, dimensional estimates and Type I tests are on paper.
The red control substitutes moment 88 for 96 in the endpoint estimate.
"""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path


def certificate(red):
    s, beta, d = Q(233, 20), Q(499, 500), Q(23, 48)
    p, m = Q(9, 8), 88 if red else 96
    # c = 2^u and c^p = 2/c = 2^q.
    u = 1 / (1+p)
    q = u*p
    assert q == 1-u == Q(9, 17)
    # Center cost M^a * delta^(a*(b-2^q)), delta=N^(-beta).
    a = (1 + 1/p)/2
    b = (3 - (1 - 1/p))/(2*a)
    assert a == Q(17, 18) and b == Q(26, 17)
    base = b-1/(s*beta)
    assert base > 0
    center = base**q.denominator - 2**q.numerator
    endpoint = s*d*(1-beta) - Q(1, m)
    improvement = 32 - (s-6)**2
    for name, value in [("center", center), ("endpoint", endpoint),
                        ("improvement", improvement)]:
        if value <= 0:
            raise SystemExit(f"{name} margin failed at {value}")
    return {key: dict(num=x.numerator, den=x.denominator) for key,x in {
        "power":s, "width_exponent":beta, "gamma_shape":d,
        "center_moment":p, "endpoint_moment":Q(m), "center_cap":a,
        "center_base":base, "center_power_margin":center,
        "endpoint_margin":endpoint, "squared_improvement":improvement
    }.items()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--red", action="store_true")
    args = parser.parse_args()
    data = certificate(args.red)
    path = Path(__file__).with_suffix(".json")
    if args.write:
        path.write_text(json.dumps(data, indent=2) + "\n")
    if data != json.loads(path.read_text()):
        raise SystemExit("certificate mismatch")
    print("233/20 succeeds with center exponent 9/8 and endpoint moment 96")
