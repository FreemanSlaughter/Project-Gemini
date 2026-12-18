"""Run python3 -I r23_sec5.py next to r23_sec5.json and r21_i2_remainder800.json.
The lower half reproduces the R21 remainder checker. The upper half proves
the two polynomial bounds and integrates the degree-13 switch exactly up
to one-sided geometric-series remainders. No solver or imports outside stdlib.
"""
from math import factorial
from itertools import product
from pathlib import Path
from fractions import Fraction as F
from collections import Counter,defaultdict
from itertools import combinations
from math import comb
import json,sys
assert __debug__
root=Path(__file__).resolve().parent
def terms(m,p):
    assert min(p,default=1)>0 and sum(p)<=2*m
    r=sum(p)
    rows={():1}
    for j,c in Counter(p).items():
        rows={q+(j,)*a:b*comb(c,a) for q,b in rows.items() for a in range(min(c,(m-sum(q))//j)+1)}
    for q,b in rows.items():
        if q:yield q,b
        if r-sum(q)>m:yield (-r,)+q,b
def span(j,a,b,n):
    return (j*a,j*b) if j>0 else (n+j*b,n+j*a)
def rule(d):
    k=sum(map(int,next(iter(d)).split(',')))
    h=k//2
    assert k==2*h+1
    c=Counter()
    for key,t in d.items():
        p=tuple(map(int,key.split(',')))
        assert sum(p)==k and min(p)>0 and type(t)==int
        # Count choices by multiplicity of each block size.
        choices={():1}
        for x,b in Counter(p).items():
            choices={q+(x,)*i:v*comb(b,i) for q,v in choices.items()
                     for i in range(min(b,(h-sum(q))//x)+1)}
        for q,v in choices.items():
            if q:c[tuple(sorted(q))]+=t*v
    err=sum(abs(v)*2**len(q) for q,v in c.items() if len(q)>1)
    B=2*(sum(c[(r,)] for r in range(1,h+1))-sum(max(0,x) for x in d.values())-err)
    assert B>0
    return k,[F(c[(r,)],comb(k,r)*B) for r in range(1,h+1)]
def floor(path):
    vals=json.loads(Path(path).read_text())
    n=vals['n']
    assert type(n)==int and n%4==0
    M=n//2
    density=[F(0)]*(M+1)
    reward=F(0); tol=F(0)
    counts=Counter()
    den=10**20
    def add(a,b,c):
        assert 0<=a<b<=M
        v=c*n/F(b-a)
        density[a]+=v; density[b]-=v
    rules={int(i):rule(d) for i,d in vals['cuts'].items()}
    for num,label,*p in vals['old']:
        assert type(num)==int and num>0
        mass=F(num,den)
        reward+=mass
        if label==-2:
            i,=p
            add(i,i+1,mass/2);add(M-1-i,M-i,mass/2)
        elif label==-3:
            assert len(p)==3 and sum(p)==n
            for a in p:add(a-1,a+1,mass/4)
        else:
            k,w=rules[label]
            assert len(p)==k and sum(p)==n
            tab=[Counter() for _ in range(len(w)+1)]
            tab[0][0]=1
            for x in p[:-1]:
                for r in range(len(w),0,-1):
                    for a,v in tab[r-1].items():tab[r][a+x]+=v
            for r,c in enumerate(w,1):
                for blue in (0,1):
                    width=k-r if blue else r
                    for a,count in tab[r-blue].items():
                        a+=blue*p[-1]
                        add(a-width,a+width,mass*count*c)
    for m,a,b,ys in vals['blue']:
        assert 2<=m and a<b and a*(2*m+2)>=n and b*(2*m)<=n
        agg=Counter()
        for y,p in ys:
            assert type(y)==int and all(type(j)==int for j in p)
            counts[m]+=1
            reward-=F(max(y,0),den)
            for q,c in terms(m,tuple(p)):agg[q]+=y*c
        for q,v in agg.items():
            if len(q)==1:
                reward+=F(v,den)
                add(*span(q[0],a,b,n),F(v,2*den))
            else:tol+=F(2**len(q)*abs(v),den)
    reward-=tol
    d=excess=F(0)
    for i in range(M):
        d+=density[i]
        w=F(2*n,2*n-2*i-1)
        start=d-w+w*w/(2*n)
        length=min(F(1,n),max(0,start/(w*w)))
        excess+=length*(start-w*w*length/2)
    assert d+density[-1]==0
    logupper=sum(F(2,(2*j+1)*3**(2*j+1)) for j in range(20))+F(9,4*41*3**41)
    assert reward>2*excess
    out=(reward-2*excess)/logupper
    print('old',len(vals['old']),'blue',counts,'price',float(reward),'tol',float(tol),'excess',float(excess))
    print('Phi >=',out.numerator*10**9//out.denominator,'/ 10^9')
    return out

payload=json.loads((root/'r23_sec5.json').read_text())
for key in ('base','difference'):assert all(type(x)==int for x in payload[key])
out=floor(root/'r21_i2_remainder800.json')
N,d=18,7
mode='7'
assert N%2==0 and d>=1
H=N//2
def parts(rem,l=1):
    yield ()
    for i in range(l,min(rem,H-1)+1):
        for r in parts(rem-i,i):yield (i,)+r
keys=[(p,j,a) for p in parts(H) for j in range(int(not p),min(d-len(p),H-sum(p)-len(p))+1) for a in [0]+sorted(set(p))]
def law(changed):
    data=payload['base'][:]
    over=payload['difference'][:]
    constant=over.pop()
    assert len(over)==len(data) and over[-1]==0
    assert all(z==0 or sum(q)+len(q)+j<=8 for z,(q,j,a) in zip(over,keys))
    data=[a+b for a,b in zip(data,over)] if changed else data
    if not changed:constant=0
    edge=data.pop()
    assert len(data)==len(keys)
    cs=dict(zip(keys,data))
    pad=10**18
    den=10**25+(N+1)*pad
    D=d+1
    fac=factorial(D)
    def bern(t,q,v):
        # t fixed integer, T=t+r, q(T)+r v(T)
        power=[sum(comb(j,i)*t**(j-i)*q[j] for j in range(i,d+1)) for i in range(D+1)]
        for i in range(d+1):
            power[i+1]+=sum(comb(j,i)*t**(j-i)*v[j] for j in range(i,d+1))
        return [sum(fac//comb(D,j)*comb(i,j)*power[j] for j in range(i+1)) for i in range(D+1)]
    checks=0
    for p in parts(N-1):
        n=len(p);s=sum(p)
        bins=sorted(set(p))
        C=Counter(p)
        polys={a:[0]*(d+1) for a in [0]+bins}
        polys[0][:2]=[n*pad+constant,pad]
        for l in range(min(H//2,d,n)+1):
            for q,count in Counter(combinations(p,l)).items():
                for a in [0]+sorted(set(q)):
                    z=count if not a else count*q.count(a)//C[a]
                    assert not a or z*C[a]==count*q.count(a)
                    for j in range(d-l+1):
                        polys[a][j]+=z*cs.get((q,j,a),0)
        pairs=[i+j for i,j in combinations(p,2)]
        lo=max(sum(z<=H-2 for z in pairs),len(pairs)-max(n-1,3))
        hi=sum(z<H for z in pairs)
        assert lo<=hi
        def test(t,base,a=0):
            nonlocal checks
            if a:
                # fractional coordinate 1-r
                q=[x+y for x,y in zip(base,polys[a])]
                v=[-x for x in polys[a]]
            else:q=base;v=[0]*(d+1)
            if t is None:bb=[q[0]*fac]
            else:bb=bern(t,q,v)
            for e in set([lo,hi]):
                assert min(bb)+fac*e*edge>=0 and max(bb)+fac*e*edge<=fac*den,(p,t,a,e,min(bb)/fac/den,max(bb)/fac/den)
                checks+=len(bb)
        if not p:test(N-1,polys[0])
        if s==H:test(None,polys[0])
        # all binary vertices of the fractional parts, then one partially filled slot
        for y in product(*(range(C[a]+1) for a in bins)):
            base=[x+sum(b*polys[a][j] for a,b in zip(bins,y)) for j,x in enumerate(polys[0])]
            for t in range(H-s-sum(y)):test(t,base)
            for a,b in zip(bins,y):
                if b<C[a]:
                    for end in [N,H]:
                        t=end-s-sum(y)-1
                        if t>=0:test(t,base,a)
    
    print("law",changed,"checks",checks)
    return cs,constant,den,pad
def integral(m,j):
    val=sum(F(1,(j+r+1)*m**(r+1)) for r in range(26))
    return val,val+F(1,m**26*(m-1))
def contribution(m,j,q):
    return q*integral(m,j)[int(q<0)]
cs,_,den,pad=law(False)
other,c,_,_=law(True)
I=sum(contribution(N,j,cs[(),j,0]+pad*(j==1)) for j in range(1,d+1))
for i in range(1,H):
    I+=contribution(N-i,0,pad+cs[(i,),0,0])+contribution(N-i,1,cs[(i,),0,i])
assert I>0
degree=13
h=F(1,N*degree)
prev=[1];cur=[1,-2]
for i in range(2,degree+1):
    nex=[0]*(i+1)
    for j,x in enumerate(cur):
        nex[j]+=2*x
        nex[j+1]-=4*x
    for j,x in enumerate(prev):nex[j]-=x
    prev,cur=cur,nex
C=[0]+[F(-x,2) for x in cur[1:]]
D0=[c]+[(other[(),j,0]-cs[(),j,0])*N**j for j in range(1,d+1)]
U=[0]*(len(D0)+len(C)-1)
for i,a in enumerate(C):
    for j,b in enumerate(D0):U[i+j]+=a*b
gain=sum(contribution(1/h,i,a*h**i) for i,a in enumerate(U))
print('base',float(2-2*I/(den*integral(2,0)[1])),'gain',float(2*gain/(den*integral(2,0)[1])),'D(0)',float(F(c,den)))
result=2-2*(I+gain)/(den*integral(2,0)[1])
print('upper ceil billionths',(result*10**9).__ceil__())

def read(key):
    z=payload['rationals'][key]
    return F(z['num'],z['den'])
assert read('lower')<out<read('lower_red')
assert read('upper_red')<result<read('upper')
assert out>F(1223097939,10**9) and result<F(1371985591,10**9)
print('Both outward endpoints pass. Moving either endpoint inward by 1e-9 fails the respective certificate.')
