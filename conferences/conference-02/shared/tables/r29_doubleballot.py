"""Finite bin-assignment tests for r29-doubleballot.md.

All histograms are integrated with the multinomial multiplicity, before
absolute values. The analytic inequalities and sine estimates are on paper.
"""
import argparse
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import prod, factorial
from pathlib import Path
import json


def ratio(n,d):
    q=Q(n,d)
    return dict(num=q.numerator,den=q.denominator)


def histogram(k,weights):
    # weights contains J bin masses and a last bin below the Jth cutoff.
    J=len(weights)-1
    sums=[0]*(J+1)
    for word in combinations_with_replacement(range(J+1),k):
        counts=[word.count(i) for i in range(J+1)]
        D=max(i-sum(counts[:i]) for i in range(J+1))
        ways=factorial(k)//prod(map(factorial,counts))
        sums[D]+=ways*prod(weights[i] for i in word)
    assert sum(sums)==sum(weights)**k
    return sums


def certify(red):
    rows=[]
    for k in [3,5,7]:
        bridge=histogram(k,[1]*k+[0])
        for signed in [[2,-2,0],[1,0,-3,1,2,-1],[3,-2,1,0,-1,0,3],[2,0,-1,3,1,0,-2,4]]:
            # Units 1/2. C bounds the excess cumulative mass.
            J=len(signed)-1
            weights=list(map(abs,signed))
            t=sum(weights)
            C=max(sum(weights[:i])-2*i for i in range(J+1))
            parts=histogram(k,signed)
            positive=histogram(k,weights)
            for j in range(k+1):
                l=min(J,max(0,(t*j-k*C)//(2*k)))
                assert k*sum(weights[:l])<=t*j
                assert 2*(j-l)<=C+2+abs(2*k-t)+2*max(0,k-J)
            for a,value in enumerate(parts):
                upper=sum(positive[:a+1])
                limit=abs(sum(signed))**k if red else upper
                if abs(value)>limit:
                    raise SystemExit(f"deficit {a}, length {k}, weights {signed}: {abs(value)} exceeds {limit}")
                b=a+(C+2+abs(2*k-t))//2+max(0,k-J)
                uniform=sum(bridge[:b+1])
                assert upper*k**k<=uniform*t**k
                rows.append(dict(k=k,bins=signed,a=a,bridge_slack=b,
                                 signed_kernel=ratio(value,2**k*factorial(k)),
                                 envelope=ratio(upper,2**k*factorial(k)),
                                 probability=ratio(upper,t**k),
                                 uniform_bound=ratio(uniform,k**k)))
    assert any(r['uniform_bound']['num']<r['uniform_bound']['den'] for r in rows)
    return rows


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--red',action='store_true')
    parser.add_argument('--write',action='store_true')
    args=parser.parse_args()
    data=certify(args.red)
    path=Path(__file__).with_suffix('.json')
    if args.write:
        path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data:
        raise SystemExit("certificate mismatch")
    print(len(data),"signed bin and bridge checks pass")
