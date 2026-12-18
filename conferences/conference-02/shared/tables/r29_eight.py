"""Rational margins for the rough-sector proof in Section 4 and Appendix C.

Run with --red to omit the parity pairing. This tests the estimate only.
"""
from argparse import ArgumentParser
from fractions import Fraction as Q
from pathlib import Path
import json


def check(red=False):
    # n is the largest even integer below 4t+1/2.  The ratio bound is
    # attained at t=27/8.  The monotonicity arguments are on paper.
    n_min = 12
    ratio = Q(1, 4) + Q(3, 8*n_min)
    assert 4*Q(27, 8) + Q(1, 2) == n_min+2
    assert Q(27, 8)/n_min == ratio == Q(9, 32)
    moment = 3 + Q(9, 2*n_min)
    pi_lower = Q(31, 10)
    endpoint, kernel = Q(12, 5), Q(9, 8)
    area = Q(28, 5)
    price = Q(3, 5)*area*ratio**2
    answer = {
        "ratio": ratio,
        "moment": moment,
        "endpoint_square_margin": endpoint**2 - 16*moment/pi_lower**2,
        "restricted_kernel_margin": kernel - 1 - 4*ratio/pi_lower**2,
        "area_margin": area - 8*moment/pi_lower**2 - endpoint*kernel,
        "error_bound": price,
        "unpaired_error_bound": 2*price,
        "error_margin": Q(4, 15) - (2 if red else 1)*price,
        "prime_square_margin": (1-Q(4, 15)-Q(1, 40))**2 - Q(1, 2),
    }
    assert price == Q(1701, 6400)
    for key, value in answer.items():
        if value <= 0:
            raise SystemExit(f"{key} failed with {value}")
    return {key: {"num": x.numerator, "den": x.denominator}
            for key, x in answer.items()}


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--red", action="store_true")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    data = check(args.red)
    path = Path(__file__).with_suffix(".json")
    if args.write:
        path.write_text(json.dumps(data, indent=2) + "\n")
    if data != json.loads(path.read_text()):
        raise SystemExit("certificate mismatch")
    print("Checked 8t, paired error <= 1701/6400 and prime weight > 1/40")
