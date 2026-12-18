"""Replay the scalar estimates in r31_gridbody.md with rational arithmetic."""
from fractions import Fraction as Q
import argparse, json
from pathlib import Path

def certificate(red):
    side = Q(1,2)
    outside = 1 - side - Q(1,3)
    mark = 2 / outside
    cost = 1 + mark
    loggate = 4*Q(271828,10**5)*Q(693147,10**6)
    margins = dict(outside=outside, cost=cost, log_margin=loggate**10-2**29,
                   half_slack=78-26*Q(29,10),
                   high_slack=Q(1,312500)-Q(1,400000),
                   rate=Q(11,25)*Q(1,12), p9_signed=1-Q(23,25))
    if min(margins.values())<=0 or cost != 13:
        raise SystemExit("FAIL geometry")
    # At the binding capacity M=2, u=4, B=13*M*u.
    M,u = 2,4
    B=cost*M*u-(1 if red else 0)
    charge=cost*M*u/B
    if charge>M-1:
        raise SystemExit(f"FAIL height {charge} > slack {M-1}, B={B}")
    for scale, bits, rate in [(16,7,Q(9,20)),(10**7,26,Q(1,312500))]:
        if not 2*Q(11,4)*Q(7,10)*scale < 4*scale < 2**bits:
            raise SystemExit("FAIL length growth")
        margin=rate-Q(bits,scale)
        if margin <= 0:
            raise SystemExit("FAIL length comparison")
        margins[f"length_slack_{scale}"]=margin
    margins.update(budget=B, height=charge)
    return dict(tier="Elementary integration and scalar checks",
                framework="Odd sector only, reference even density, step deviations at t",
                rationals={k:dict(num=v.numerator,den=v.denominator) for k,v in margins.items()})

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--red',action='store_true')
    p.add_argument('--write',action='store_true')
    args=p.parse_args()
    path=Path(__file__).with_suffix('.json')
    data=certificate(args.red)
    if args.write:
        path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text()) != data:
        raise SystemExit('FAIL replay mismatch')
    print("PASS",len(data["rationals"]),"rational values, cost",data["rationals"]["cost"])
