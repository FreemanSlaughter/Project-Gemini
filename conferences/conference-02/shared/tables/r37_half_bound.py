"""Rational upper bounds for pooled frequency of a low random half count."""
from r37_mark_radius import setup
from fractions import Fraction as Q
from pathlib import Path
from math import floor
import json

V,w,M=setup(20)
sel=[(j,20-j) for j in range(6,10)]
P=Q(7363,45045)
def replay(d):
    y=list(map(Q,d['y']))
    c=Q(d['c'])
    h=d['h']
    assert c>0 and y[0]>0 and len(y)==len(M) and h>=0
    norm=sum(map(abs,y))
    cap=c*Q(31,20)-sum(y)+norm*Q(d['eps'])
    for v in V:
        s=sum(p*r.get(v,0) for p,r in zip(y,M))
        if not w[v]:
            assert s<=0
            continue
        mu=Q(10,v[0])
        W=w[v]/mu**2
        k=max(0,1+floor(s*mu/(c*w[v])))
        def f(j):return c*W*j*(j-1)/4-s*j/(2*mu)
        lower=f(k)
        if v in sel:
            lower=min(lower, f(min(k,h))-W/P)
        cap-=lower
    def up(x):return -floor(-x*10**8)/10**8
    print(h,d['eps'],'upper',up(cap),'T slope',up(y[0]/20),'error slope',up(norm))
if __name__=='__main__':
    for row in json.loads(Path(__file__).with_name('r37_halfprice.json').read_text()):
        replay(row)
