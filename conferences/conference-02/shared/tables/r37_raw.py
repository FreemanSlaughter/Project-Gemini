"""Exact dual and overlap-consistent primal. Run beside r37_raw.json and r37_mark_radius.py."""
from r37_mark_radius import setup
from fractions import Fraction as Q
from pathlib import Path
import json
V,w,M=setup(20)
sel=[(j,20-j) for j in range(6,10)]
def mu(v):return Q(10,v[0])
W={v:w[v]/mu(v)**2 for v in V}
P=sum(W[v] for v in sel)
for row in json.loads(Path(__file__).with_suffix('.json').read_text()):
    y=list(map(Q,row['y']))
    h=dict(zip(V,map(Q,row['h']),strict=True))
    B,eps=Q(row['B']),Q(row['eps'])
    assert len(y)==len(M) and min(h.values())>=0 and max(h.values())<=2
    assert eps==max(abs(sum(h[v]*c for v,c in m.items())-1) for m in M)
    for v in V:
        b=mu(v)*(4 if v in sel else 2)
        rate=sum(p*m.get(v,0) for p,m in zip(y,M))
        def cost(t):
            u=b*t
            g=int(u)*(2*u-int(u)-1)
            return W[v]*((g-u)/16 if v in sel else g/4)
        assert cost(h[v])-rate*h[v]==min(cost(t)-rate*t for t in [Q(0),Q(2)]+[j/b for j in range(int(2*b)+1)])
    assert sum(y)-eps*sum(map(abs,y))==sum(h[v]*c*p for m,p in zip(M,y) for v,c in m.items())
    # Sum caps, stationarity and local S=0.
    base={10:(3,3,2,2),9:(3,2,2,2),8:(2,2,2,2),7:(2,2,2,1)}
    def stats(word):
        a,b,c,d=word
        return [sum(i*(i-1) for i in word)/Q(4),Q((a+c)*(b+d),4),(a-c)**2+(b-d)**2,(a-b+c-d)**2]
    def minimal(x):
        s=stats(base[x])
        if x==10:
            return [(2*a+b)/Q(3) for a,b in zip(s,stats((3,2,3,2)))]
        return s
    def sums(mix):return [sum(q*row[i] for q,row in mix) for i in range(4)]
    def interp(u,v,t):
        q=(t-u[2])/(v[2]-u[2])
        assert 0<=q<=1
        return sums([(1-q,u),(q,v)])
    lo=[];hi=[]
    for v in sel:
        z=4*mu(v)*h[v]
        for x,r in [(int(z),1-z%1),(int(z)+1,z%1)]:
            if not r:continue
            u=minimal(x);q=stats((x,0,0,0))
            if eps:
                u=q=interp(u,q,B)
            lo.append((W[v]*r,u));hi.append((W[v]*r,q))
    F,C,D,H=sums(lo) if eps else interp(sums(lo),sums(hi),P*B)
    assert D==H==P*B
    other=Q(0)
    for v in V:
        if v not in sel:
            z=2*mu(v)*h[v]
            other+=W[v]*int(z)*(2*z-int(z)-1)/2
    assert F+C+other==Q(31,10) and 0<=C-F<=other
    print('raw',float(B),'error',float(eps),'outside switch',float((C-F)/other))
    print('at raw 4.98, T floor at eps=0',float(20*(P*(Q(249,50)-B)/16+eps*sum(map(abs,y)))/y[0]))
