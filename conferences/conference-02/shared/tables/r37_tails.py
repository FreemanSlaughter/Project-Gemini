"""Run next to r37_tails.json and r37_mark_radius.py."""
from r37_mark_radius import *
V,w,M=setup(20)
K=Q(31,20)
four=[(i,20-i) for i in range(6,10)]
W={v:w[v]*Q(v[0],10)**2 for v in V}
P=sum(W[v] for v in four)
def run(d,base=False):
    h={v:Q(t)*Q(d.get('scale',1)) for v,t in zip(V,d['h'],strict=True)}
    y=list(map(Q,d['y']))
    assert len(y)==len(M) and all(0<=a<=2 for a in h.values())
    c=Q(1) if base else Q(d['ws']['2'])
    assert c>0
    low=sum(y)
    H=U=U4=C4=Q(0)
    for v in V:
        slope=sum(t*r.get(v,0) for t,r in zip(y,M))
        mu=Q(10,v[0])
        b=2*mu
        def term(x):
            j=int(b*x)
            return W[v]*j*(2*b*x-j-1)/4
        low+=min(c*term(x)-slope*x for x in [Q(2)]+[i/b for i in range(1+int(2*b))])
        H+=term(h[v])
        t=b*h[v];j=int(t)
        for k,p in [(j,j+1-t),(j+1,t-j)]:
            U+=W[v]*p*(k*k//4)
            if v in four:
                assert k>=1
                U4+=W[v]*p*(k*k//4)
                C4+=W[v]*p*Q(k*k-1,4)
    eps=max(abs(sum(x*h[v] for v,x in row.items())-1) for row in M)
    assert U>K
    if base:
        assert eps==0 and low<=H
        print('exact marks',float(H-low),float(4*(K-H)/P),float(4*(K-low)/P))
        assert 4*(K-H)/P>Q(13444898,10**8) and 4*(K-low)/P<Q(1344491,10**7)
        return
    p=Q(d['p'])
    limit=K-P*p/4
    lower=(low-c*limit)/sum(map(abs,y))
    assert 0<lower<=eps and H<=limit
    if p==1:assert C4<=K<=C4+U-U4
    print(p, 'epsilon x 1e9',floor(10**9*lower),-floor(-10**9*eps),'T x 1e6',floor(10**6*20*(low-c*limit)/y[0]))
if __name__=='__main__':
    data=json.loads(Path(__file__).with_suffix('.json').read_text())
    run(data['base'],True)
    for d in data['radii']:run(d)
