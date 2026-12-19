"""Optimal mean vectors. Run beside r36_words.json (024), r36_lag_exact.json and r36_lag_lines.py (026)."""
from r36_lag_lines import Q,metrics,parts,z,json,Path,defaultdict
from functools import lru_cache
metrics=lru_cache(None)(metrics)
root=Path(__file__).resolve().parent
words=json.loads((root/'r36_words.json').read_text())
data=json.loads((root/'r36_lag_exact.json').read_text())
A,B=(Q(*data[k]) for k in ('A','B'))
assert Q(1,280)<A+1-B<Q(1,182) and 80*(A+1-B)<9-3*A<86*(A+1-B)
V=[tuple(row[0]) for row in data['rows']]
idx={v:i for i,v in enumerate(V)}
M=[]; y=defaultdict(Q)
for v,p in data['marks']:
    row={}
    for u in parts(20-sum(v)):
        if not v and len(u)==1:continue
        i=idx[tuple(sorted(v+list(u)))]
        row[i]=Q(1,z(u))
        y[i]+=row[i]*Q(*p)
    M.append(row)
# Catalogue 024 over the required interval. Coordinates are (mean,F,C1,C2).
knots={metrics(tuple(w))[0]:metrics(tuple(w)) for w in words['floor']}
for k in range(5,21):
    for e in (1,-1):
        for w in words['free']:
            p=metrics(tuple(k+e*x for x in w))
            if 5<=p[0]<=20:knots[p[0]]=p
def price(p):return A*p[1]+B*p[2]+p[3]
knots=sorted(knots.values())
def between(p,q,t):
    return tuple(a+(b-a)*(t-p[0])/(q[0]-p[0]) for a,b in zip(p,q))
G={}; W={}; H={}
for i,(v,s,mix) in enumerate(data['rows']):
    mu=Q(10,min(v))
    H[i]=sum(metrics(tuple(w))[0]*Q(*p) for w,p in mix)/mu
    c=[1,0,0,0,0]
    for j in v:
        for k in range(4,j-1,-1):c[k]-=c[k-j]
    W[i]=Q(20*sum((5-j)*a for j,a in enumerate(c))**2,75*z(v))/mu**2
    if W[i]==0:
        if y[i]==0:G[i]=Q(0),Q(2),Q(0),Q(0)
        continue
    k=next(j for j,p in enumerate(knots) if p[0]>=2*mu)
    choices=knots[:k]+[between(knots[k-1],knots[k],2*mu)]
    values=[W[i]*price(p)-y[i]*p[0]/mu for p in choices]
    low=min(values)
    tie=[p for p,a in zip(choices,values) if a==low]
    p,q=tie[0],tie[-1]
    assert p[0]<=mu*H[i]<=q[0]
    if len(tie)>1:
        assert all(between(p,q,r[0])==tuple(r) for r in tie)
        G[i]=(p[0]/mu,q[0]/mu,*[W[i]*mu*(q[j]-p[j])/(q[0]-p[0]) for j in [1,2]])
print('positive weight and tied',sum(bool(W[i]) for i in G),'zero and tied',sum(not W[i] for i in G))
# Eliminate increments in h. First all marks, then both pooled costs.
piv={}
for row in M[::-1]+[{i:v[k] for i,v in G.items()} for k in [2,3]]:
    a={i:row[i] for i in G if row.get(i)}
    for j,r in piv.items():
        if j not in a:continue
        c=a.pop(j)
        for i,b in r.items():
            a[i]=a.get(i,0)-c*b
            if not a[i]:del a[i]
    if a:
        j=max(a,key=lambda i:abs(a[i]))
        c=a.pop(j)
        piv[j]={i:b/c for i,b in a.items()}
free=sorted(set(G)-set(piv))
kernel={i:{i:Q(1)} for i in free}
for j,a in reversed(list(piv.items())):
    r=defaultdict(Q)
    for i,b in a.items():
        for l,v in kernel[i].items():r[l]-=b*v
    kernel[j]={l:v for l,v in r.items() if v}
print('rank',len(piv),'free',free)
print('moving',sum(bool(k) for k in kernel.values()))
print('moving positive',[(V[i],k) for i,k in kernel.items() if W[i] and k])
print('exchange',[(V[i],k[329]) for i,k in kernel.items() if 329 in k])
# A point internal to every moving interval.
direction=dict(zip(free,[-1,40,-1,1,-1,0,0,-1,-1,5,1,-1,-1,0,1],strict=True))
for i,k in kernel.items():
    if k:
        h=H[i]+sum(direction[j]*v for j,v in k.items())/100000
        assert G[i][0]<h<G[i][1],(i,h,G[i])
print('dimension',len(free))
# Vertex test for the same internal direction, and both ends of the exchange.
def grad(i):
    v,s,mix=data['rows'][i]
    return [sum(metrics(tuple(w))[0]*Q(*d[j]) for (w,p),d in zip(mix,data['directions'][i]))*min(v)/10 for j in (0,1)]
edges=[]
for i,j in [(30,1),(273,1),(30,0),(388,0)]:
    a,b=grad(i)
    edges.append((a,b,G[i][j]-H[i]))
for (a,b,c),(d,e,f) in zip(edges,edges[1:]+edges[:1]):
    u,v=(c*e-b*f)/(a*e-b*d),(a*f-c*d)/(a*e-b*d)
    for i,k in kernel.items():
        if not k:continue
        x,y=grad(i)
        h=H[i]+x*u+y*v
        assert G[i][0]<h+sum(direction[j]*w for j,w in k.items())/100000<G[i][1]
        assert G[i][0]<=h<=G[i][1]
        assert G[i][0]<=h+k.get(329,0)*Q(1,420)<=G[i][1]
print('all corners')
