"""Verify every vertex on the 320-bin grid by integer arithmetic."""
import json,sys
from itertools import combinations,combinations_with_replacement,product
from pathlib import Path
from fractions import Fraction as Q
assert __debug__

def rat(q):
    return dict(num=q.numerator,den=q.denominator)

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
            if f==2:R.append((2,2,2,2))
            assert len(R)==4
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
                    record('center' if a==2 else 'corner',hit,v)
    return {k:dict(count=a,pinned=b,error=rat(Q(v,L)),minimum=rat(1+Q(w,L))) for k,(a,b,v,w) in totals.items()}

if __name__=='__main__':
    d=json.loads(Path(__file__).with_suffix('.json').read_text())
    if '--red' in sys.argv:
        d['U'][80][0]=2*d['scale']
        assert abs(d['U'][80][0])*d['bound']['den']<=d['scale']*d['bound']['num'], 'pinned pair at 1/4 from above'
    got=evaluate(d)
    assert got==d['result']
    peak=max(Q(k['error']['num'],k['error']['den']) for k in got.values())
    assert d['bound']==rat(peak)
    assert got['center']['count']==936144 and got['corner']['count']==3744360
    floor=Q(4959006,19609729)
    assert floor<peak<Q(8851622960,35002130829)
    if '--red-price' in sys.argv:
        assert peak<=Q(25288775,10**8),('peak',peak)
    assert peak-floor<Q(277,10**8)
    print('PASS',peak,'gap',peak-floor,got)
