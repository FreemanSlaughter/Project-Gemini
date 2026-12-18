"""Replay the dyadic marked-product bound. Double the coefficient with --red."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path

def certificate(red):
    price = 64 / ((1-F(1,8)) * (1-F(1,4)))
    allowance = 197
    tau = F(1,2048 if red else 4096)
    if not (price < 98 and 2*price + 1 < allowance):
        raise SystemExit("reference bound failed")
    if tau * allowance >= F(1,16):
        raise SystemExit("FAIL: modified projection exceeds 1/16")
    floor = 1 - F(3,4) - F(1,16) - tau * allowance
    if floor <= F(1,8):
        raise SystemExit("FAIL: prime bound too small")
    values = dict(reference=price, with_cutoff=2*price+1, rounded=F(allowance),
                  tau=tau, debit=tau*allowance, prime_floor=floor)
    return dict(tier="Exact rational arithmetic",
                framework="Finite marked product, conditional on the analytic error bounds",
                rationals={k:dict(num=x.numerator,den=x.denominator) for k,x in values.items()})

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--red',action='store_true')
    parser.add_argument('--write',action='store_true')
    opts = parser.parse_args()
    result = certificate(opts.red)
    path = Path(__file__).with_suffix('.json')
    if opts.write:
        path.write_text(json.dumps(result,indent=2)+'\n')
    if json.loads(path.read_text()) != result:
        raise SystemExit("certificate mismatch")
    print("PASS: marked reference price and prime floor")
