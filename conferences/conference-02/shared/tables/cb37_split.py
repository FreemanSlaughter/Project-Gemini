"""Run beside Room 1 r37_mark_radius.py and r37_quarter.json."""
from r37_mark_radius import setup,Q,Path,json
V,w,M=setup(20)
prices=list(map(Q,json.loads(Path(__file__).with_name('r37_quarter.json').read_text())))
assert len(prices)==67 and 0<prices[0]<=20 and sum(w.values())==1
a=sum(prices)-sum(map(abs,prices))/2000
knot={}
for v in V:
    s=sum(y*r.get(v,0) for y,r in zip(prices,M))
    if len(v)==2:assert 0<=s<=3*w[v]
    if not w[v]:
        assert s<=0
        knot[v]=0
        continue
    mu=Q(10,v[0])
    W=w[v]/mu**2
    j=max(0,1+int(s//(mu*W)))
    def cost(t):return W*t*(t-1)/4-s*t/(2*mu)
    assert cost(j)<=cost(j+1) and (not j or cost(j)<=cost(j-1))
    knot[v]=cost(j)
for name,S in [('four',[(i,20-i) for i in range(6,10)]),('all',[v for v in V if len(v)==2])]:
    b=sum(w[v] for v in S)
    target=a+sum(knot[v] for v in V if v not in S)
    print(name,b,'target',float(target))
    for h in [Q(5,4),Q(1)]:
        print('at h',h,'off threshold',float((target-3*b*h)/(1-b)),'T floor at 1.55',float(target-3*b*h-Q(31,20)*(1-b)))
