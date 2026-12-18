"""Scalar checks for the rational-mixture strip estimate. Complex analysis on paper."""
from fractions import Fraction as F
from pathlib import Path
import json
import argparse


def certify(red):
    budget=F(1,4)
    hsum=2*budget
    floor=(1-hsum)/(6*(1+hsum)**2)
    assert floor==F(1,27)
    # (1+t/100)^d <= 1+t/100 <= 2(1+t^2), by the negative discriminant.
    assert F(1,100)**2 - 8 < 0
    # Cauchy derivative upper bound is 2/x.
    keep=1-2*F(1,4)
    phase=2*(F(1,4)-F(23,96))
    coef=3*keep*phase
    assert coef==F(1,32)
    # After normalizing by hL, a class modulo 8 loses at most 1/(hL).
    minimum=16 if red else 64
    if red:
        # L=1002, hL=16: the band [1002,1006] misses the class 1 mod 8.
        assert all(f%8!=1 for f in range(1002,1007))
    count=F(1,4*8)-F(1,minimum)
    tail=count*coef/F(5,4)
    if tail<F(1,2560):
        raise SystemExit(f"sampling estimate too small at hL >= {minimum}: {tail}")
    assert tail==F(1,2560)
    return {k:dict(num=v.numerator,den=v.denominator) for k,v in
            dict(floor=floor,keep=keep,phase=phase,coef=coef,count=count,tail=tail).items()}


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--write",action="store_true")
    p.add_argument("--red",action="store_true")
    args=p.parse_args()
    data=certify(args.red)
    path=Path(__file__).with_suffix(".json")
    if args.write:
        path.write_text(json.dumps(data,indent=2)+"\n")
    if data!=json.loads(path.read_text()):
        raise SystemExit("certificate mismatch")
    print("PASS", data)
