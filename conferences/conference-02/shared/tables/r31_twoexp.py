"""Exact rational scalar replay for the two-rate Widder filter."""
from fractions import Fraction as Q
import argparse, json
from pathlib import Path

def pair(x):
    return dict(num=x.numerator,den=x.denominator)

def certificate(red):
    n=16
    base=1+Q(1,2**n)
    N=(3 if red else 8)*n
    P=Q(1,2**N)
    def sh(q): return (q-1/q)/2
    def ch(q): return (q+1/q)/2
    C=1/(ch(P)-1)
    Da=1/sh(base)
    Db=1/sh(P)
    if C*(ch(P)-1)!=1 or Da*sh(base)+Db*sh(1/P)!=0:
        raise SystemExit("FAIL normalization")
    A=2*P/((1-P)**2*(1+P))
    if A>8*P or 8*(2**13*200+8)>=2**24:
        raise SystemExit('FAIL variation budget')
    small=Q(1,3*2**(2*n))
    tail=2**24*N**3*P
    total=small+tail
    target=Q(1,2**(2*n+1))
    if not total<target:
        raise SystemExit(f"FAIL debit {total} >= target {target}, B={N} log 2")
    data=dict(small_base=base,large_base=1/P,even_coefficient=C,
              small_odd_coefficient=Da,large_odd_coefficient=Db,
              factor=A,small_debit=small,tail_debit=tail,total=total,
              target=target,cap4_floor=1-4*total,cap2pow33_floor=1-2**33*total,
              ratio_bound=Q(2**3,2**6))
    return dict(tier="Rational algebra plus elementary analysis on paper",
                framework="Reference simplex, lower-half Type I and two prime-free projections",
                rationals={k:pair(x) for k,x in data.items()})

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
    print("PASS",len(data["rationals"]),"rational values, cap 2^33 floor",data["rationals"]["cap2pow33_floor"])
