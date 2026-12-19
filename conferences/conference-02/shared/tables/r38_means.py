"""Two mean-only inequalities in the n=20 permutation model, R38 I2."""
from r37_mark_radius import setup,Q,Path,json,z,prod
from math import comb
V,w,M=setup(20)
M=M[:67]
prices=json.loads(Path(__file__).with_suffix('.json').read_text())
assert len(prices)==2
for i,(scale,beta,t,g,tt) in enumerate([(2,3, Q(1564,1000),Q(5414,1000),Q(10,100)),(80,153,88,Q(24827,100),Q(4,100))],1):
    def coefficient(v,n):
        if len(v)!=n or v[0]<i:
            return 0
        # Ordered compositions with each part at least i.
        return Q((2 if n==2 else 6)*prod(v),z(v)*comb(20-n*i+n-1,n-1))
    assert all(sum(coefficient(v,n) for v in V)==1 for n in [2,3])
    y=[Q(scale*p,10**7) for p in prices[i-1]]
    assert len(y)==67 and 0<y[0]/20<=t
    for v in V:
        s=sum(p*r.get(v,0) for p,r in zip(y,M))
        assert s<=beta*coefficient(v,2)+scale*coefficient(v,3)
    bound=sum(y)-sum(map(abs,y))/2000
    print(i,'bound',float(bound),'T coefficient',float(y[0]/20))
    assert bound>g
    assert g-Q(105,100)*(scale+beta)>t*tt
