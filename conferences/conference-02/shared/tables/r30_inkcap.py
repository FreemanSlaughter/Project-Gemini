"""Factorial-normalized simplex convolution, full and capped, fixed-point residual check."""
from fractions import Fraction as F
from pathlib import Path
import sys,json
S=10**70
D=80
def solve(H,cap):
    # coordinates in 1/16000 units; h=H/16000
    R=16000
    a=0
    panels=[]
    while a<8000:
        w=min(8000-a,(a+H)//4)
        panels.append((a,w))
        a+=w
    m=len(panels)
    panels+= [(a+8000,w) for a,w in panels]
    old=[]
    error=0
    rows=[]
    for k in range(1,16):
        new=[]
        left=0
        residual=0
        for j,(a,w) in enumerate(panels):
            b=cap and j>=m
            den=a+k*H
            if k==1:
                p=[0 if b else R*S]+[0]*D
            else:
                p=[left]+[w*(old[j][i-1]-(old[j-m][i-1] if b else 0))//i for i in range(1,D+1)]
                left+=integrals[j]-(integrals[j-m] if b else 0)
            u=[]
            last=0
            for c in p:
                last=(c-w*last)//den
                u.append(last)
            tail=w*abs(last)
            if k>1:tail+=(w*(abs(old[j][-1])+ (abs(old[j-m][-1]) if b else 0))+D)//(D+1)
            residual=max(residual,D+1+(tail+D+2*m*(D+1)+den-1)//den)
            new.append(u)
        error+=residual
        old=new
        integrals=[sum(w*c//(i+1) for i,c in enumerate(u)) for (_,w),u in zip(panels,old)]
        if k>=7 and k%2:
            value=sum(old[-1])
            assert value>error and 2*error*10**12<value-error
            rows.append((F(value-error,S),F(value+error,S)))
    return rows
def rat(x):return dict(num=x.numerator,den=x.denominator)
data=[]
for n in [4,10,30,80,200]:
    full=solve(n*16,False)
    bal=solve(n*16,'--red' not in sys.argv)
    for k,((lo,hi),(a,b)) in enumerate(zip(full,bal),start=0):
        assert 0<a<=b<lo<=hi
        if n==4 and k==0: assert 10000*b < 4278*lo < 655**2*lo/100
        data.append(dict(k=7+2*k,h=rat(F(n,1000)),full=[rat(lo),rat(hi)],balanced=[rat(a),rat(b)]))
        print(n,7+2*k,lo*10**12//1,a*10**12//1,b*10000//lo)
out=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:out.write_text(json.dumps(data,indent=2)+'\n')
assert data==json.loads(out.read_text())
