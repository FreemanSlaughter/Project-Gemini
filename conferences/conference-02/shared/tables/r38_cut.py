"""R38 Island 2. Minimum part 3 vs 4 for pair coverage, 67 marks."""
from r37_mark_radius import setup, Q, Path, json, Counter
data=json.loads(Path(__file__).with_suffix('.json').read_text())
V,w,M=setup(20)
M=M[:67]
def covered(i):
    return [v for v in V if len(v)>=3 and v[0]>=i and w[v]]
S=covered(3)
b=sum(w[v] for v in S)
y=[Q(t,10**6) for t in data['prices']]
s={v:sum(p*r.get(v,0) for p,r in zip(y,M)) for v in V}
assert len(y)==67 and 0<y[0]/20< Q(294,100)
c=[610,771,784,700,647,613,594,294]
assert sum(c)==5013
def minimum(v):
    if v not in S:
        if len(v)==2 and v[0]>=3:
            assert s[v]<=Q(c[v[0]-3],1000)
        else:
            assert s[v]<=0
        return 0
    t=Q(v[0],20)
    def f(j):
        return w[v]*j*(j-1)*t*t/b-s[v]*j*t
    j=max(0,1+s[v]*b//(2*t*w[v]))
    assert f(j)<=f(j+1) and (not j or f(j)<=f(j-1))
    return f(j)
bound=sum(y)-sum(map(abs,y))/2000+sum(map(minimum,V))
print('K3 + 5.013 H + 2.94 T >=',float(bound),'floor',float((bound-Q(5013,1000)*Q(11,10)-Q(31,20))/Q(294,100)))
assert bound>Q(7264,1000)
S=covered(4)
h=Counter()
mass=Counter()
k=Q(0)
for v,j,x in data['witness']:
    v=tuple(v)
    x=Q(x)
    assert v in V and x>=0 and (j is None)==(v not in S)
    if j is None:
        h[v]+=x
    else:
        assert type(j) is int and j>=0
        mass[v]+=x
        t=Q(v[0],20)
        h[v]+=x*j*t
        k+=x*w[v]*t*t*j*(j-1)
assert all(mass[v]==1 for v in S)
assert all(h[v]==1 for v in V if len(v)==2)
assert all(sum(row.get(v,0)*h[v] for v in V)==1 for row in M)
k/=sum(w[v] for v in S)
print('T=0, K4',float(k))
assert k<Q(13444,10000)
