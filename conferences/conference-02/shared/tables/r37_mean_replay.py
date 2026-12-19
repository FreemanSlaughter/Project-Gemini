"""Rational lower bounds. Use beside r37_mark_radius.py and r37_mean_replay.json."""
from r37_mark_radius import setup
from fractions import Fraction as Q
from pathlib import Path
from math import floor
import json
V,w,M=setup(20)
def mu(v):return Q(10,v[0])
W={v:w[v]/mu(v)**2 for v in V}
sel=[(i,20-i) for i in range(6,10)]
P=sum(W[v] for v in sel)
U=sum(W[v]*mu(v) for v in sel)
def replay(d):
    y=list(map(Q,d['y']))
    c=Q(d['c'])
    assert c>0 and y[0]>0
    raw=d['raw']
    B=Q('4.98') if raw else Q(0)
    norm=sum(map(abs,y))
    ans=sum(y)-norm/2000-c*(Q(31,20)-P*B/16)
    for v in V:
        s=sum(r*m.get(v,0) for r,m in zip(y,M))
        if v in sel:s-=W[v]*mu(v)/U
        if not W[v]:
            assert s<=0,(v,float(s))
            continue
        D=int(raw and v in sel)
        m=4 if D else 2
        # Integer y=m*mu*h minimizes a quadratic. Between knots use affine interpolation.
        z=(1+D+s*m/(mu(v)*c*W[v]))/2
        j=max(0,floor(z+Q(1,2)))
        ans+=c*W[v]*j*(j-1-D)/m**2-s*j/(m*mu(v))
    print(len(y),B,'min ratio',float(ans),'T at 1.05',float(20*(ans-Q(21,20))/y[0]),'per raw',float(c*P/16),'mark norm',float(norm),'empty',float(y[0]))
    return ans
if __name__=='__main__':
    for d in json.loads(Path(__file__).with_suffix('.json').read_text()):replay(d)
