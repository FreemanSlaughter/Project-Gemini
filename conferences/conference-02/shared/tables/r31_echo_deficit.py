"""Integer replay of the signed-triple deficit bracket. Run next to the JSON."""
import sys,json
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations_with_replacement as cwr,product,combinations

assert __debug__
def rat(q):
    return {'num':q.numerator,'den':q.denominator}
def evaluate(data):
    U=data['U']
    m=len(U)
    n=2*m
    assert m%10==0
    M=data['scale']
    assert M>0 and type(M)==int
    assert all(len(t)==2 and all(type(x)==int for x in t) for t in U)
    D={(i,j,c,a,b):v for i,j,c,a,b,v in data['D']}
    assert len(D)==len(data['D']) and all(type(t)==int for row in data['D'] for t in row)
    def val(i,j,c,a,b):
        if i>j or (i==j and a>b):i,j,a,b=j,i,b,a
        return D[i,j,c,a,b]
    # r and s are TWICE the within-bin fractional coordinates.
    # Functions below return deviations scaled by 2M.
    def pair(i,r):
        return (2-r)*U[i][0]+r*U[i][1]
    def giant(i,j,c,r,s):
        assert 2*c<=r+s<=2*c+2
        if c==0:
            return (2-r-s)*val(i,j,0,0,0)+r*val(i,j,0,1,0)+s*val(i,j,0,0,1)
        return (r+s-2)*val(i,j,1,1,1)+(2-s)*val(i,j,1,1,0)+(2-r)*val(i,j,1,0,1)
    peaks,counts,mins,examples={},{},{},{}
    def record(kind,indices,value,details):
        assert kind=="balanced3" or value>=-2*M,(kind,indices,details,value)
        counts[kind]=counts.get(kind,0)+1
        mins[kind]=min(mins.get(kind,value),value)
        if not any(n<=4*i and 10*i<3*n for i in indices):return
        if abs(value)>peaks.get(kind,-1):
            peaks[kind]=abs(value)
            examples[kind]=[indices,details,value]
    for i in range(m):
        for r in (0,2):record('pair',[i],pair(i,r),r)
    for i,j in cwr(range(m),2):
        for c,r,s in product(range(2),(0,2),(0,2)):
            if i+j+c<m and 2*c<=r+s<=2*c+2:
                record('giant3',[i,j,i+j+c],giant(i,j,c,r,s),(r,s))
    for k in (3,4):
        for X in cwr(range(m),k):
            f=n-sum(X)
            if not 1<=f<k:continue
            for r in product((0,2),repeat=k):
                if sum(r)!=2*f:continue
                if k==3:
                    record('balanced3',X,4*M-sum(pair(i,t) for i,t in zip(X,r)),r)
                    continue
                # For each binary corner enumerate ALL compatible carry patterns.
                # When f=2 each chamber has three binary vertices.
                # Count the center separately below.
                for bits in product(range(2),repeat=3):
                    if not all(0<=f-1-b<=1 and 2*b<=r[0]+r[j]<=2*b+2 for j,b in enumerate(bits,1)): continue
                    quad(X,f,r,bits,pair,giant,record,m)
            if k==4 and f==2:
                for bits in product(range(2),repeat=3):
                    quad(X,f,(1,1,1,1),bits,pair,giant,record,m)
    assert counts['corners4']>=3*counts['centers4']
    return dict(counts=counts,minimum_density={k:rat(1+Q(v,2*M)) for k,v in mins.items()},
        max_error={k:rat(Q(v,2*M)) for k,v in peaks.items()},examples=examples)
def quad(X,f,r,bits,pair,giant,record,m):
    terms=[pair(i,t) for i,t in zip(X,r)]
    value=sum(terms)
    hit=list(X)
    for a,b in combinations(range(4),2):
        c=bits[b-1] if a==0 else f-1-bits[5-a-b]
        assert 2*c<=r[a]+r[b]<=2*c+2
        t=X[a]+X[b]+c
        if t<m:
            hit.append(t)
            value-=terms[a]+terms[b]+giant(X[a],X[b],c,r[a],r[b])
    assert len(hit)==7
    record('centers4' if r[0]==1 else 'corners4',hit,value,(r,bits))
from collections import Counter
import json,sys,math
def check(a,red=False):
    c=Counter()
    n=a['n']
    price=loss=0
    outside=[]
    for index,(X,w) in enumerate(a['rows']):
        assert type(w)==int and w and all(type(v)==int and v>0 for v in X)
        assert X==sorted(X) and sum(X)==n and 2<=len(X)<=4
        if red and index==0:w-=1
        hit=False
        for h in range(len(X)+1):
            for S in combinations(X,h):
                t=sum(S)
                assert 2*t!=n and 4*t!=n and 10*t!=3*n
                if 4*t>n and 10*t<3*n:hit=True
                if 2*t<n:c[S]+=(-1)**len(X)*w
        if hit:price+=abs(w)
        else:
            assert len(X)==3 and 2*X[-1]<n and w<0
            outside.append([X,-w])
            loss-=w
    assert not any(v for k,v in c.items() if k),'nonzero sublist coefficient'
    g=math.gcd(c[()],price,loss)
    row=[v//g for v in (c[()],price,loss)]
    q=Q(c[()]-loss,price)
    b=Q(c[()]-loss,loss)-Q(price,4*loss)
    return dict(count=len(a['rows']),off_band=outside,divisor=g,normalized=row,floor=rat(q),required_deficit_at_quarter=rat(b))
if __name__=='__main__':
    assert __debug__
    table=json.loads(Path(__file__).with_suffix('.json').read_text())
    dual=table['dual']
    got=check(dual,'--red' in sys.argv)
    assert got==dual['summary'] and dual['n']==627
    assert [X for X,w in got['off_band']]==[[62,252,313],[63,251,313]]
    f=got['required_deficit_at_quarter']
    lo=Q(f['num'],f['den'])
    assert Q(152164,10**6)<lo<Q(1,6)
    print('lower',lo,'rows',got['count'])
    primal=table['primal']
    assert len(primal['U'])==40
    assert all(a==b for a,b in primal["U"])
    cells={}
    for i,j,c,a,b,v in primal["D"]:
        assert cells.setdefault((i,j,c),v)==v
    ans=evaluate(primal)
    assert json.loads(json.dumps(ans))==primal['summary']
    assert all(r==rat(Q(1,4)) for r in ans['max_error'].values())
    f=ans['minimum_density']['balanced3']
    hi=-Q(f['num'],f['den'])
    assert hi==Q(1,6) and 0<hi-lo<Q(14503,10**6)
    if '--red-floor' in sys.argv:
        assert hi<=Q(1,6)-Q(1,10**9),('raised floor fails',hi)
    print('upper',hi,'centers',ans['counts']['centers4'])
