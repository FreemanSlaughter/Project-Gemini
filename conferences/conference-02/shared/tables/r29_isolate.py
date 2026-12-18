"""Finite excursion and two-test checks. The analytic proof is in r29-isolate.md."""
from fractions import Fraction as Q
from math import comb
import json
import argparse
from pathlib import Path


def packet(x):
    return dict(num=x.numerator,den=x.denominator)


def excursion(m,red):
    # Allocate labelled balls to m bins. Keep the number of words and
    # the two cumulative costs, both scaled by 2^m for exact updates.
    dp={0:(1,0,0)}
    for j in range(1,m+1):
        nxt={}
        for s,(ways,h,t) in dp.items():
            for end in range(s,(m if red else j)+1):
                n=end-s
                mult=comb(m-s,n)
                a,b,c=nxt.get(end,(0,0,0))
                nxt[end]=(a+mult*ways,
                          b+mult*(h+(ways<<(m+end-j))),
                          c+mult*(t+((ways*n)<<j)))
        dp=nxt
    ways,h,t=dp[m]
    assert ways==(m**m if red else (m+1)**(m-1))
    assert ways*m>=m**m
    avgH,avgT=Q(h,ways<<m), Q(t,ways<<m)
    if avgH+avgT>=32:
        raise SystemExit(f"m={m}, combined mean exceeds finite check 32")
    return dict(m=m,words=ways,probability=packet(Q(ways,m**m)),
                exponential_cost=packet(avgH),mass_cost=packet(avgT))


def solve():
    # Normalize u by U_B and divide the second equation by V_O.
    # These corners test the two-row algebra, not the analytic bounds.
    rows=[]
    for a in (-1,1):
        for b in (Q(-1,8),Q(1,8)):
            for t in (Q(0),Q(1,8)):
                u=(1-a*t)/(1-a*b)
                v=t-u*b
                assert u+a*v==1 and b*u+v==t
                assert 0<u<2 and abs(v)<Q(1,2)
                rows.append(dict(a=a,b=packet(b),t=packet(t),u=packet(u),v=packet(v)))
    return rows


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--red', action='store_true')
    p.add_argument('--write', action='store_true')
    args=p.parse_args()
    data=dict(excursions=[excursion(m,args.red) for m in list(range(1,16,2))+[21,31,41,53,65,81,101]],
              two_test_corners=solve())
    path=Path(__file__).with_suffix('.json')
    if args.write:
        path.write_text(json.dumps(data,indent=2)+'\n')
    if data!=json.loads(path.read_text()):
        raise SystemExit("certificate mismatch")
    print('PASS',len(data['excursions']),'excursions and',len(data['two_test_corners']),'corners')
