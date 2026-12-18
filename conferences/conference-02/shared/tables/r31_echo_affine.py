"""Independent integer replay of affine profiles. Run next to the JSON."""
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
        assert value>=-2*M,(kind,indices,details,value)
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
    if data['control']:
        # X=(0,9,14,15), fractional residues (49,53,49,49)/100.
        # The low pairs are all incident to X[0]. Their carries are 1,0,0.
        assert m==20
        x,y=Q(49,100),Q(53,100)
        assert 3*x+y==2 and 2*x<1<x+y
        bad=(-2*pair(0,2*x)-giant(0,9,1,2*x,2*y)
             -giant(0,14,0,2*x,2*x)-giant(0,15,0,2*x,2*x))/(2*M)
        assert bad==Q(516487,1388000)>Q(37,100)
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
if __name__=='__main__':
    data=json.loads(Path(__file__).with_suffix('.json').read_text())
    assert [len(row['U']) for row in data]==[20,30,20]
    assert [row['control'] for row in data]==[False,False,True]
    for row in data:
        got=evaluate(row)
        assert json.loads(json.dumps(got))==row['result']
        errors={k:Q(q['num'],q['den']) for k,q in got['max_error'].items()}
        center=errors.pop('centers4')
        other=max(errors.values())
        bound=Q(row['bound']['num'],row['bound']['den'])
        if row['control']:
            assert other==Q(351,1388) and center==Q(10541,27760)
            assert other==bound<center
            if '--red-center' in sys.argv:
                assert center<=bound,('missing center',center,bound)
        else:
            assert max(center,other)==bound<Q(169,668)
            assert bound=={20:Q(5871,23210),30:Q(4256,16827)}[len(row['U'])]
            assert 0<Q(4256,16827)-Q(3438933,13613314)<Q(312,10**6)
            if '--red' in sys.argv:
                assert max(center,other)<=bound-Q(1,10**12),('lowered maximum',bound)
        print('control' if row['control'] else 'certified',len(row['U'])*2,other,center,got['counts'])
