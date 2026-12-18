"""Finite check of the first-maximum deletion argument in r29-ballot.md.

Sample m labels independently and uniformly in bins 0..J. The integer
envelope 2^(J+l-b) bounds 2^J X/s_l for a small label in bin b >= l.
This is a discrete proxy only. The bridge and dilation bounds are on paper.
"""
import argparse
import json
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import factorial, prod
from pathlib import Path


def packet(x):
    return dict(num=x.numerator, den=x.denominator)


def path(hist):
    vals=[0]
    for n in hist[:-1]:
        vals.append(vals[-1]+1-n)
    return vals


def certify(red):
    result=[]
    for J in range(1,8):
        prev=[0]*(J+1)
        prev[J]=1
        for m in range(1,9):
            count=[0]*(J+1)
            costs=[0]*(J+1)
            checks=0
            for bins in combinations_with_replacement(range(J+1),m):
                hist=[bins.count(i) for i in range(J+1)]
                weight=factorial(m)//prod(map(factorial,hist))
                d=path(hist)
                a=max(d)
                l=d.index(a)
                count[a]+=weight
                for b,n in enumerate(hist):
                    if not n or (not red and b<l):
                        continue
                    hist[b]-=1
                    sub=path(hist)
                    hist[b]+=1
                    if sub.index(a)!=l or max(sub)>a+1:
                        raise SystemExit(f"first attainment fails: bins={bins}, delete={b}, d={d}, reduced={sub}")
                    costs[a]+=weight*n*2**(J+l-b)
                    checks+=1
            assert sum(count)==(J+1)**m
            ratios=[]
            for a,cost in enumerate(costs):
                bound=m*(2**(J+1)-1)*sum(prev[:a+2])
                assert cost<=bound
                if bound:
                    ratios.append(Q(cost,bound))
            result.append(dict(J=J,m=m,deletions=checks,words=sum(count),max_ratio=packet(max(ratios))))
            prev=count
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--write",action="store_true")
    p.add_argument("--red",action="store_true")
    args=p.parse_args()
    data=certify(args.red)
    path=Path(__file__).with_suffix(".json")
    if args.write:
        path.write_text(json.dumps(data,indent=2)+"\n")
    if json.loads(path.read_text())!=data:
        raise SystemExit("table mismatch")
    print(len(data),"cases,",sum(r["deletions"] for r in data),"deletions,",sum(r["words"] for r in data),"weighted words")
