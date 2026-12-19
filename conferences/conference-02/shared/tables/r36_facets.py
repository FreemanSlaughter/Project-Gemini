"""Run beside r36_facets.json and the two files of 026, Python >=3.10."""
from r36_lag_lines import *
root=Path(__file__).parent
D=json.loads((root/'r36_lag_exact.json').read_text())
S=json.loads((root/'r36_facets.json').read_text())
K=Q(31,20)
A,B,C=[Q(*D[k]) for k in ['A','B','value']]
def row(i):
    v,_,mix=D['rows'][i]
    mu=Q(10,min(v))
    p=[1,0,0,0,0]
    for j in v:
        for k in range(4,j-1,-1):p[k]-=p[k-j]
    W=Q(20*sum((5-i)*c for i,c in enumerate(p))**2,75*z(v))/mu**2
    return tuple(v),mu,W,mix,D['directions'][i]
rows=list(map(row,range(len(D['rows']))))
def cut(face):
    k=face['face']
    v,mu,W,mix,ds=rows[abs(k)]
    a,b,c=map(Q,[0,0,0])
    for (w,p),(f,g) in zip(mix,ds):
        t=metrics(w)[0]/mu
        a+=Q(*f)*t
        b+=Q(*g)*t
        c+=Q(*p)*t
    return (a,b,Q(33,20)-c) if k==30 else (-a,-b,c-Q(59,36)) if k==-30 else (a,b,Q(7,5)-c) if k==273 else (-a,-b,c-Q(41,60))
def certify(face):
    a,b,c=cut(face)
    F,G,h=(Q(*face[k]) for k in ['A','B','step'])
    assert F==A-h*a>0 and G==B-h*b>0 and h>0
    prices=[Q(*q) for q in face['marks']]
    y=defaultdict(Q)
    for (v,_),p in zip(D['marks'],prices,strict=True):
        for u in parts(20-sum(v)):y[tuple(sorted(v+list(u)))]+=p/z(u)
    lower=sum(prices)-K*(F+G)
    lines=iter(face['lines'])
    used=set()
    for v,mu,W,_,_ in rows:
        s=r=Q()
        if W:
            s,r=map(lambda p:Q(*p),next(lines))
            assert s>=0
            used.add((s,r))
        lower+=W*r+2*min(0,s*W*mu-y[v])
    assert lower==C-h*c
    print('face',face['face'],len(used),'lines',max(check(F,G,s,r) for s,r in used),'passes',flush=True)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=2) as ex:list(ex.map(certify,S))
def attain(u,v):
    t={ (20,):Q() }
    total=[Q()]*3
    for key,mu,W,mix,ds in rows:
        t[key]=Q()
        prob=Q()
        for (word,p),(f,g) in zip(mix,ds,strict=True):
            r=Q(*p)+Q(*f)*u+Q(*g)*v
            assert r>=0 or W==0 # replace zero-weight rows by rounding constant counts
            prob+=r
            mean,*terms=metrics(word)
            t[key]+=r*mean/mu
            for k,x in enumerate(terms):total[k]+=r*W*x
        assert prob==1 and 0<=t[key]<=2
    for key,_ in D['marks']:
        assert sum(t[tuple(sorted(key+list(w)))]/z(w) for w in parts(20-sum(key)))==1
    assert total==[K+u,K+v,C-A*u-B*v]
def polygon():
    from itertools import combinations
    cuts=list(map(cut,S))
    # Order bounding lines around the origin and exclude unbounded rays.
    cuts=[cuts[k] for k in (0,2,1,3)]
    assert all(c>0 for a,b,c in cuts)
    crosses=[a*e-b*d for (a,b,c),(d,e,f) in zip(cuts,cuts[1:]+cuts[:1])]
    assert min(crosses)>0 or max(crosses)<0
    for a,b,c in cuts:print('line',float(a),float(b),float(c),'common cap delta',float(c/(a+b)))
    for (a,b,c),(d,e,f) in combinations(cuts,2):
        det=a*e-b*d
        if not det:continue
        u,v=(c*e-b*f)/det,(a*f-c*d)/det
        if all(x*u+y*v<=z for x,y,z in cuts):
            attain(u,v)
            print('attained',float(u),float(v))
if __name__=='__main__':polygon()
