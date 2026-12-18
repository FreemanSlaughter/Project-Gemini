"""Quartic relaxations. Each --red flag requires one fewer test."""
import json,sys
from math import lcm
from fractions import Fraction as Q
from pathlib import Path
if not __debug__:raise RuntimeError
def rat(x):return dict(num=x.numerator,den=x.denominator)
def scaled(x):
    d=lcm(*(y.denominator for y in x))
    return dict(den=d,nums=[int(y*d) for y in x])
def dot(x,y):return sum(u*v for u,v in zip(x,y,strict=True))
def solve(M,y):
    aug=[list(map(Q,[*r,b])) for r,b in zip(M,y,strict=True)]
    for i in range(len(y)):
        j=next(k for k in range(i,len(y)) if aug[k][i])
        aug[i],aug[j]=aug[j],aug[i]
        a=aug[i][i]
        aug[i]=[x/a for x in aug[i]]
        for k in range(len(y)):
            if k!=i:
                a=aug[k][i]
                aug[k]=[x-a*z for x,z in zip(aug[k],aug[i])]
    return [r[-1] for r in aug]
def row(g,t,k):
    a=[1,t,t*t,t**3]
    p=a+[t**4]+[0]*6
    q=[0]*4+[t**4]+a+[0]*2
    r=[4*y-x for x,y in zip(p,q)]
    r[-2:]=[1,t]
    return [p,q,r][g][: [0,5,9,11][k]]
def sign(g,t):return (-1)**(t+int(g!=1))
def cert(n,nodes):
    k=len(nodes)
    pairs=[(g,t) for g,ts in enumerate(nodes) for t in ts]
    A=[row(g,t,k) for g,t in pairs]
    obj=row(0,0,k)
    b=[sign(g,t)*(3 if g==2 else 1) for g,t in pairs]
    x=solve(A,b)
    y=solve(list(zip(*A)),obj)
    assert all(w*r>0 for w,r in zip(y,b))
    assert [dot(y,c) for c in zip(*A)]==obj
    assert dot(x,obj)==dot(y,b)
    scores=[[dot(row(g,t,k),x) for t in range(n+1)] for g in range(k)]
    assert all(sign(g,t)*v<=(3 if g==2 else 1) for g,s in enumerate(scores) for t,v in enumerate(s))
    if k==1:assert max(map(abs,scores[0]))<=4
    value=1+x[0]
    print(n,k,value,scaled(x),scaled(y))
    return dict(n=n,nodes=nodes,witness=scaled(x),weights=scaled(y),cap=rat(value))
cases=[
cert(38,[[1,6,19,32,37]]),
cert(39,[[1,6,19,34,39]]),
cert(37,[[1,6,19,32],[0,5,18,31,36]]),
cert(38,[[1,6,19,34],[0,5,18,33,38]]),
cert(36,[[1,6,19,32],[0,5,31,36],[4,17,30]]),
cert(37,[[1,6,19,32],[0,5,18],[6,19,32,37]])]
for i,c in enumerate(cases):
    a=c['cap']['num']-3*c['cap']['den']
    assert (-1)**i*a>0
    if i%2==0 and ('--red' in sys.argv or '--red'+str(c['n']) in sys.argv):
        assert a<0,'earlier count fails'
p=Path(__file__).with_suffix('.json')
obj=dict(scope='scalar, common leading, and affine relation with common leading',cases=cases)
if p.exists():assert json.loads(p.read_text())==obj
else:p.write_text(json.dumps(obj,indent=2)+'\n')
