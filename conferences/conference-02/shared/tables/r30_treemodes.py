"""Test exact interpolation, positive kernel and width budget."""
from fractions import Fraction as Q
from pathlib import Path
from math import prod
import argparse
import json


def pair(x):
    return dict(num=x.numerator, den=x.denominator)


def poly(xs):
    p=[0,1]
    for x in xs:
        p=[x*v+w for v,w in zip(p+[0],[0]+p)]
    return p


def ev(p,t):
    v=0
    for c in reversed(p):
        v=v*t+c
    return v


def case(fs):
    d=len(fs)
    b=max(2,(max(d,max(fs))-1).bit_length())
    L=b*(d+1)
    xs=[i*i for i in fs]
    p=poly(xs)
    assert min(p[1:])>=1 and sum(p)<2**(3*L)
    assert all(ev(p,-x)==0 for x in xs)
    cols=[]
    for i,x in enumerate(xs):
        others=xs[:i]+xs[i+1:]
        den=-x*prod(y-x for y in others)
        q=[Q(c,den) for c in poly(others)]
        assert all(ev(q,-y)==int(y==x) for y in xs)
        cols.append(q)
    norm=max(sum(abs(q[i]) for q in cols) for i in range(1,d+1))
    assert norm<2**(3*L)
    return dict(indices=fs, b=b, min_m=512*L*(d+1),
                kernel=p[1:], inverse_norm=pair(norm))


def certificate(red):
    width=448 if red else 512
    margins=dict(width=Q(86,1000)-Q(40,width),
                 tilted=Q(13,10)**8-8,
                 residual=Q(3,8)*Q(7,8)-Q(7,80)-Q(3,64)-Q(78+2,4096)-Q(16+2,1024),
                 box=40-32-Q(13,2)-Q(2,4),
                 payment=Q(64,40)-1-Q(1,20)-Q(1,2))
    for name,value in margins.items():
        if value<=0:
            raise SystemExit('FAIL: '+name)
    cases=[[1],[4],[1,3,5,7,4,8],list(range(1,10,2))]
    for j in [10,12,20]:
        fs=[1,3]+[4*i+1 for i in range(1,j-1)]
        cases.extend([fs,fs+[4,8]])
    return dict(margins={k:pair(v) for k,v in margins.items()},cases=[case(fs) for fs in cases])


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--red',action='store_true')
    ap.add_argument('--write',action='store_true')
    args=ap.parse_args()
    data=certificate(args.red)
    path=Path(__file__).with_suffix('.json')
    if args.write:
        path.write_text(json.dumps(data,indent=2)+'\n')
    assert json.loads(path.read_text())==data
    print('PASS',[(len(c['indices']),c['min_m']) for c in data['cases']])
