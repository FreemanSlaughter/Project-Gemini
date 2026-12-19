"""Run next to r37_raw.json and r37_mark_radius.py after r37_raw.py."""
from r37_mark_radius import *
V,w,M=setup(20)
sel=[(j,20-j) for j in range(6,10)]
P=Q(7363,45045)
wt=[w[v]*Q(v[0],10)**2/P for v in sel]

def eliminate(rows,rhs):
    piv={}
    for row,b in zip(rows,rhs,strict=True):
        a={j:x for j,x in row.items() if x}
        for j,(t,c) in piv.items():
            e=a.pop(j,0)
            if not e:continue
            b-=c*e
            for k,x in t.items():
                a[k]=a.get(k,0)-x*e
                if not a[k]:del a[k]
        if a:
            j=max(a,key=lambda j:abs(a[j]))
            e=a.pop(j);piv[j]=({k:x/e for k,x in a.items()},b/e)
        else:assert b==0
    return piv

def pins(d,h):
    y=list(map(Q,d['y']))
    assert all(y)
    D={}
    for v in V:
        b=Q(10,v[0])*(4 if v in sel else 2)
        rate=sum(p*m.get(v,0) for p,m in zip(y,M))
        def cost(t):
            u=b*t
            g=int(u)*(2*u-int(u)-1)
            return w[v]/b**2*(g-u if v in sel else g)-rate*t
        pts=[Q(0),Q(2)]+[j/b for j in range(1,1+int(2*b))]
        assert cost(h[v])==min(map(cost,pts))
        pts=[t for t in pts if cost(t)==cost(h[v])]
        if len(set(pts))>1:D[v]=(min(pts),max(pts))
    piv=eliminate([{v:x for v,x in r.items() if v in D} for r in M],[Q(0)]*len(M))
    for v in sel:
        a={v:Q(1)} if v in D else {}
        for j,(t,c) in piv.items():
            e=a.pop(j,0)
            if e:
                for k,x in t.items():
                    a[k]=a.get(k,0)-x*e
                    if not a[k]:del a[k]
        assert not a
    print('movable, rank',len(D),len(piv))

def endpoints(case,d,lo,hi):
    h=dict(zip(V,map(Q,d['h']),strict=True))
    pins(d,h)
    B=Q(d['B'])
    masses={}
    for i,v in enumerate(sel):
        t=40*h[v]/v[0]
        for j,p in [(int(t),1-t%1),(int(t)+1,t%1)]:
            if p:masses[i,j]=wt[i]*p
    O=sum(p for (i,j),p in masses.items() if j%2)
    T=(B-O)/4
    assert set(masses)==({(0,10),(1,9),(2,8),(3,8)}|({(3,7)} if case else set()))
    if case==0:bounds=[(4*wt[0]+O-B)/8,T]
    if case==1:bounds=[(B-O)/100,(B+4-5*O)/8]
    if case==2:bounds=[sum((wt[i]*B-sum(p for (k,j),p in masses.items() if k==i and j%2))/a for i,a in enumerate([100,80,64,64])),1-wt[1]*(9-B)/8]
    print('odd, floor, event endpoints',*[float(x) for x in [O,T]+bounds])
    for spec,goal in zip([lo,hi],bounds):
        cols=[]
        for i,words in enumerate(spec):
            for word in words.split():
                a,b,c,d=map(int,word.split(',') if ',' in word else word)
                x=a+b+c+d
                z=(a-c)**2+(b-d)**2
                s=z-(a-b+c-d)**2
                g=Q(int(abs(a+b-c-d)>=2)+int(abs(b+c-d-a)>=2),2)
                cols.append((i,x,z,s,g))
        A=[]
        for i,x,z,s,g in cols:
            A.append([Q((i,x)==key) for key in masses]+[s*Q(i==j) for j in range(4)]+([z*Q(i==j) for j in range(4)] if case==2 else [Q(z)]))
        rhs=list(masses.values())+[Q(0)]*4+([B*t for t in wt] if case==2 else [B])
        piv=eliminate([dict(enumerate(row)) for row in zip(*A)],rhs)
        assert len(piv)==len(cols)
        sol={}
        for j,(a,b) in reversed(list(piv.items())):
            sol[j]=b-sum(x*sol[k] for k,x in a.items())
        assert min(sol.values())>=0 and sum(sol[j]*c[-1] for j,c in enumerate(cols))==goal
        for i,words in enumerate(spec):
            print(i+6,[(s,str(sol[j]/wt[i])) for s,j in zip(words.split(),[k for k,col in enumerate(cols) if col[0]==i])])
if __name__=='__main__':
    a,b=json.loads(Path(__file__).with_name('r37_raw.json').read_text())
    endpoints(0,a,['5500 3322 3232','3222','2222','2222'],['3322 3232','3222','3221 3212 2222','2222'])
    endpoints(1,b,['10,0,0,0 5500 3232','3222','2222','2221 2222'],['4222','5040 4212','5030 3212','3202 2221 4121 3212'])
    endpoints(2,b,['10,0,0,0 5500 3232','5400 3231 3222','4400 3131 2222','2221 4400 3131 2222'],['10,0,0,0 4222','4212 3231 3222','5210 5030 3212','3202 5210 5030 3212'])
