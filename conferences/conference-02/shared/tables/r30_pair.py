"""Full simplex using the original powers and one cutoff. See r30_pair.md."""
from pathlib import Path
from fractions import Fraction as F
from math import comb, factorial as fac, isqrt, prod
import sys,json,runpy
assert __debug__
base=Path(__file__).resolve()
m=runpy.run_path(str(base.with_name('r30_mid.py')))
src,weight,rat=[m[name] for name in ('src','weight','rat')]
b=runpy.run_path(str(src('r28_more.py')))
entry,Q,L,expup=[b[name] for name in ('entry','Q','L','expup')]
N,D,R,H=244,48,32,324
assert N+D+R==H and L==10**52
low,mid=[json.loads(src('r30_'+s+'.json').read_text()) for s in ('low','mid')]
def q(x):return F(x['num'],x['den'])
def band(kind,cases):
    B=[]
    for c in cases:
        assert all(abs(weight(i,c))<9999 for i in range(1,N+1))
        B.append([0]+[weight(i,c)*L//1 for i in range(1,N+1)])
    keys=[(i-j,i+j,*(w[i]*w[j]*(1 if i==j else 2) for w in B)) for i in range(1,N+1) for j in range(1,i+1)]
    vals=[entry(j,kind) for j in range(2*(H+N)+1)]
    def field(i):
        x,y=vals[abs(i)]
        return x,y if i>=0 else -y
    sums=[0]*8
    for n in range(H+1):
        v=[]
        for j in range(2*N+1):
            a,b=field(2*n+j)
            x,y=field(2*n-j)
            v.append((a+x,b+y))
        t=(1 if n==0 else 2*(-1)**n)*sum(comb(R,j) for j in range(max(n-N-D,0),R+1))
        a0=a1=a2=a3=b0=b1=b2=b3=0
        for i,j,w,z in keys:
            x,y=v[i]
            a,b=v[j]
            if kind==1:x,y=x-a,y-b
            else:x,y=a-x,b-y
            xx=x*x
            yy=y*y
            d=2*(xx-yy)
            mag=(xx+yy)**2
            g=x*(xx-3*yy)
            r=d*g-mag*x
            s=d*r-mag*g
            if kind==1:
                a0+=w*s
                b0+=z*s
            else:
                l=d*s-mag*r
                h=d*l-mag*s
                p=d*h-mag*l
                u=d*p-mag*h
                a0+=w*l
                a1+=w*h
                a2+=w*p
                a3+=w*u
                b0+=z*l
                b1+=z*h
                b2+=z*p
                b3+=z*u
        for j,val in enumerate((a0,a1,a2,a3,b0,b1,b2,b3)):sums[j]+=t*val
        if n%60==0:print('node',kind,n,flush=True)
    return [sums[:4],sums[4:]]
def charge(c,k,x):
    a=F(1) if k==7 else F(3,2)
    iw=F(1,fac(k-1)) if k==7 else (2*Q)**((k-1)//2)/prod(range(1,k,2))
    main=F(x,L**(k+2)*2**R)
    err=(2*H+1)*N**2*(k+2)*F(10,L)*10000**2*1000**(k-1)
    W=sum(abs(weight(i,c))*F(i,2)**k for i in range(1,N+1))
    power=a*k+R-1
    tail=2*W**2*(4 if k==7 else 2)**k*prod(a*k+r for r in range(R))/(2**R*power*D**(power//1))
    total=expup(Q*a)*Q**(k-2)*iw*(main+err+tail)/(2*fac(k)**2)
    assert total>0
    return F(isqrt(total.numerator*10**16//total.denominator)+1,10**8)
def assemble(rows):
    doc={}
    for i,j in enumerate(['6','8']):
        c=low[j]['c']
        assert c==mid[j]['c'] and mid[j]['cuts']==[244]*5
        sums=[rows[0][i][0]]+rows[1][i]
        costs=[charge(c,k,x) for k,x in zip(range(7,16,2),sums,strict=True)]
        B=sum(costs)+q(mid[j]['total'])+q(mid[j]['far'])
        C=q(low[j]['L'])+B/2
        ratio=q(low[j]['signed']['E'][0])/C
        doc[j]=dict(c=c,sums=sums,charges=list(map(rat,costs)),B=rat(B),C=rat(C),ratio=rat(ratio))
        print(j,'1e-8 units',*[x*10**8//1 for x in costs+[B,C,ratio]],flush=True)
    return doc
if __name__=='__main__':
    out=base.with_suffix('.json')
    if '--red' in sys.argv:
        t=json.loads(out.read_text())
        assert q(t['6']['ratio'])>3,'three exceeds the six-mode price ratio'
    rows=[band(kind,[low[j]['c'] for j in ['6','8']]) for kind in [1,2]]
    doc=assemble(rows)
    if '--write' in sys.argv:out.write_text(json.dumps(doc,indent=1)+'\n')
    assert doc==json.loads(out.read_text())
    print('PASS')
