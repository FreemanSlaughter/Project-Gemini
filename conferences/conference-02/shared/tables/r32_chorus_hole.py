"""Binary corners on doubling from 160 to 320. Integer checks only."""
import json,sys,hashlib
from collections import Counter
from itertools import combinations,combinations_with_replacement,product
from pathlib import Path
from fractions import Fraction as Q
assert __debug__
here=Path(__file__).resolve()
def rat(v):return dict(num=v.numerator,den=v.denominator)
E=Q(4959006,19609729)

def lower(red=False):
    raw=here.with_name('r31_chorus_strip.json').read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='01852c8a0f4f6fe120f017ea9d04451856594108e98650b83dc65f54fdd2b5ef'
    rows=json.loads(raw)[1]['rows']
    assert len(rows)==1366
    den=10000
    residual=Counter()
    W=0
    C=0
    for X,h,w in rows:
        if red and X==[17,64,79]:continue
        k=len(X)
        assert k in (2,3,4) and sum(X)==160 and len(h)==k and sum(h)==0
        assert all(type(t)==int and 0<abs(t)<200 for t in h)
        z=sorted(2*i*den+t for i,t in zip(X,h))
        assert min(z)>0 and type(w)==int and w
        small=lambda v: v<160*den
        def pin(v):return 80*den<v<96*den
        assert all(sum(t)%den for j in range(1,k) for t in combinations(z,j))
        hit=any(pin(sum(t)) for j in range(1,k) for t in combinations(z,j))
        def u(x):return x//den,int(x%den>den//2)
        def edge(x,y):
            i,a=u(x);j,b=u(y)
            if (i,a)>(j,b):i,j,a,b=j,i,b,a
            return i,j,(x+y)//den-i-j,a,b
        if hit:W+=abs(w)
        else:
            assert w<0 and k==3 and small(z[-1]) and sorted(2*i for i in X)!=[36,128,156]
            C+=w
        if k==2:
            assert small(z[0])
            residual[u(z[0])]+=w
        elif k==3 and small(z[-1]):
            C+=2*w
            for x in z:residual[u(x)]-=w
        elif k==3:
            residual[edge(*z[:2])]+=w
        else:
            assert small(z[-1])
            for x in z:residual[u(x)]+=w
            for x,y in combinations(z,2):
                if small(x+y):
                    residual[u(x)]-=w;residual[u(y)]-=w;residual[edge(x,y)]-=w
    assert not any(residual.values()),'doubled endpoint coefficients do not cancel'
    assert Q(C,W)==E
    return dict(rows=len(rows),constant=C,pinned_weight=W,price=rat(E))
def evaluate(d):
    m=len(d['U']);n=2*m
    assert n==320 and type(d['scale'])==int and d['scale']>0
    L=2*d['scale']
    assert all(type(x)==int for row in d['U']+d['D'] for x in row)
    U=[(2*a,2*b,a+b) for a,b in d['U']]
    # Vertex indices 0,1 are binary and index 2 is the midpoint.
    D={}
    for i,j,c,a,b,v in d['D']:
        assert 0<=i<=j<m and i+j+c<m and c in (0,1)
        assert a in (0,1) and b in (0,1) and c<=a+b<=1+c
        assert (i,j,c,a,b) not in D
        D[i,j,c,a,b]=D[j,i,c,b,a]=v
    pin=[n<=4*x and 10*x<3*n for x in range(n+1)]
    totals={}
    def record(k,flag,v):
        assert v>=-L,(k,'negative density',v+L)
        r=totals.setdefault(k,[0,0,0,-L])
        r[0]+=1
        if flag:
            r[1]+=1
            if abs(v)>r[2]:r[2]=abs(v)
        if v<r[3] or r[0]==1:r[3]=v
    for i in range(m):
        for v in U[i][:2]:record('pair',pin[i],v)
    P={}
    for i,j in combinations_with_replacement(range(m),2):
        for c in range(2):
            if i+j+c>=m:continue
            row=[None]*9
            for a,b in product(range(2),repeat=2):
                if not c<=a+b<=1+c:continue
                v=2*D[i,j,c,a,b]
                record('giant',pin[i] or pin[j] or pin[i+j+c],v)
                row[3*a+b]=v+U[i][a]+U[j][b]
            row[8]=(row[1]+row[3])//2
            P[i,j,c]=row
    for i,j in combinations_with_replacement(range(m),2):
        for a,b,c in product(range(2),repeat=3):
            k=n-i-j-a-b-c
            if not (j<=k<m and 0<a+b+c<3):continue
            record('triple',pin[i] or pin[j] or pin[k],2*L-U[i][a]-U[j][b]-U[k][c])
    pairs=list(combinations(range(4),2))
    for f in (1,2,3):
        shapes=[]
        for bits in product(range(2),repeat=3):
            carries=[(bits[b-1] if a==0 else f-1-bits[5-a-b]) for a,b in pairs]
            if min(carries)<0 or max(carries)>1:continue
            R=[r for r in product(range(2),repeat=4) if sum(r)==f and
               all(t<=r[a]+r[b]<=t+1 for (a,b),t in zip(pairs,carries))]

            assert len(R)==4-int(f==2)
            shapes.append((carries,[(r,[3*r[a]+r[b] for a,b in pairs]) for r in R]))
        for i,j,k in combinations_with_replacement(range(m),3):
            l=n-f-i-j-k
            if not k<=l<m:continue
            X=(i,j,k,l)
            flag=pin[i] or pin[j] or pin[k] or pin[l]
            ends=[(X[a],X[b]) for a,b in pairs]
            for carries,vertices in shapes:
                low=[(q,a,b,t) for q,((a,b),t) in enumerate(zip(ends,carries)) if a+b+t<m]
                assert len(low)==3
                hit=flag or any(pin[a+b+t] for q,a,b,t in low)
                (r,A),(s,B),(t,C)=[(q,P[a,b,c]) for q,a,b,c in low]
                for (a,b,c,e),ind in vertices:
                    v=U[i][a]+U[j][b]+U[k][c]+U[l][e]-A[ind[r]]-B[ind[s]]-C[ind[t]]
                    record('corner',hit,v)
    return {k:dict(count=a,pinned=b,error=rat(Q(v,L)),minimum=rat(1+Q(w,L))) for k,(a,b,v,w) in totals.items()}

def group(d,j):
    # 0 means approach from above, 1 from below
    S=d['scale']
    g=[]
    for a in product((0,1),repeat=3):
        if not 0<sum(a)<3:continue
        z=(j,128,192-j)
        if z[-1]-a[-1]>=160:continue
        g.append(Q(3*S-sum(d['U'][i-v][v] for i,v in zip(z,a)),S))
    return g
def results(d):
    totals=evaluate(d)
    assert totals['corner']['count']==3744360
    upper=max(Q(x['error']['num'],x['error']['den']) for x in totals.values())
    assert upper>=E
    g=group(d,36)
    assert len(g)==6
    return dict(totals=totals,upper=rat(upper),slack=[rat(v) for v in g],gap=rat(upper-E))

def center(d):
    # Chamber with all three carries from position zero equal to one.
    X=(30,49,110,129)
    assert sum(X)==318
    low=[(X[i],X[j],int(i==0)) for i,j in combinations(range(4),2)
         if X[i]+X[j]+int(i==0)<160]
    assert len(low)==3 and any(80<=i+j+c<96 for i,j,c in low)
    U=[sum(row) for row in d['U']]
    D={(i,j,c,a,b):v for i,j,c,a,b,v in d['D']}
    v=sum(U[i] for i in X)-sum(U[i]+U[j]+D[i,j,c,0,1]+D[i,j,c,1,0] for i,j,c in low)
    return Q(v,2*d['scale'])

if __name__=='__main__':
    d=json.loads(here.with_suffix('.json').read_text())
    assert lower('--red-dual' in sys.argv)==d['lower']
    slack=group(d,36)
    assert len(slack)==6 and min(slack)>Q(1,10**6)
    assert center(d)>Q(2627,10000)>E and d['center']==rat(center(d))
    if '--red-center' in sys.argv:
        assert center(d)<=E,'center at (30,49,110,129) fails the corner price'
    if '--red' in sys.argv:
        assert min(group(d,34))>0,'the adjacent old charged location is tight'
    if '--red-slack' in sys.argv:
        assert min(slack)>Q(1,1000),'overstated minimum over six approaches'
    rep=results(d)
    assert rep==d['report']
    assert rep['upper']==rat(E) and rep['gap']==rat(Q(0))
    assert all(min(group(d,j))==0 for j in (32,34,38,40))
    print('PASS',rep['upper'],'triple slack',min(slack),'vertices',sum(v['count'] for v in rep['totals'].values()))
