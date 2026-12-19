"""Run alongside r37_mark_radius.py and r37_boundary.json."""
from r37_mark_radius import *
V,w,M=setup(20)
def check(d):
    y=list(map(Q,d['y']))
    h=dict(zip(V,map(Q,d['h']),strict=True))
    assert len(y)==len(M)
    assert all(sum(c*h[v] for v,c in r.items())==1 for r in M)
    lo,hi=map(Q,d['theta'])
    caplo,caphi=[Q(x) if x else None for x in d['cap']]
    assert all(x>=0 and (not caplo or x<=caplo) for x in h.values())
    dual=sum(y)-Q(31,20)
    base=excess=each=Q(0)
    invisible=[]
    for v in V:
        s=sum(p*r.get(v,0) for p,r in zip(y,M))
        if not w[v]:
            if s>0:invisible.append((v,s))
            if caphi:dual+=min(0,-caphi*s)
            else:assert s<=0
            continue
        mu=Q(10,v[0]);W=w[v]/mu**2;t=mu*h[v]
        def g(x):
            j=int(2*x)
            return j*x-Q(j*(j+1),4)
        base+=W*g(t)
        if len(v)==2 and 6<=v[0]<=9:
            assert 0<t and h[v]<Q(9,5)
            b=(lo-2-Q(v[0],20))/4
            z=W*(t*t+b*t-g(t))
            excess+=z;each+=max(0,z)
            # Lower bound after subtracting mark slope. Relax t >= 0 to the line.
            a=(hi-2-Q(v[0],20))/4-s/(W*mu)
            price=-a*a/4
            if d['ind']:
                # Tangent to the quadratic at the witness and any integer facet.
                k=2*t+a
                for j in range(16):
                    l=j-s/(W*mu)
                    if l*k<0:
                        price=max(price,(-l*t*t+k*Q(j*(j+1),4))/(l-k))
            dual+=W*price
        else:
            j=max(0,1+floor(s/(W*mu)))
            x=Q(j,2)
            if caphi and not d.get("zero_only"):x=min(x,mu*caphi)
            dual+=W*g(x)-s*x/mu
    cost=base+(each if d['ind'] else max(0,excess))
    print(d['cap'],d['ind'],d['theta'],'slack, gap',float(Q(31,20)-cost),float(dual))
    if d.get("zero_only"):
        assert caphi and not caplo
        assert len(invisible)==56
        mass=sum(s for v,s in invisible)
        assert dual>Q("0.2017")*mass
        print("Zero weight rows only. Weighted ceiling",float(caphi+dual/mass))
    if d.get("robust"):
        assert y[0]>0
        print("T and epsilon",floor(10**8*20*dual/y[0]),floor(10**10*dual/sum(map(abs,y))))
    assert cost<=Q(31,20) and dual>0
if __name__=='__main__':
    for d in json.loads(Path(__file__).with_suffix('.json').read_text()):check(d)
