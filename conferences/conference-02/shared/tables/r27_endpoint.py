"""Dickman ratios throughout s>=19/6 by monotonicity. Natural-number recurrence."""
from pathlib import Path
from fractions import Fraction as Q
import sys,json
assert __debug__
def rat(x):return dict(num=x.numerator,den=x.denominator)
def read(x):return Q(x["num"],x["den"])
here=Path(__file__).resolve().parent
p=here/'r27_cubic.json'
data=json.loads((p if p.exists() else here.parents[1]/'shared/tables'/p.name).read_text())
targets=list(map(read,data['R']))
S=10**19
def run(N,up):
    def div(x,y): return (x+up*(y-1))//y
    C=[S]+[0]*N
    out=[]
    for k in range(2,11):
        B=[0]
        for j in range(1,N+1):
            B.append(div(C[j-1]+(j-1)*B[j-1],k*j))
        tail=div(S,2**N*(N+1)*(N+2)) if up else 0
        B[0]=div(sum(div(B[j],j+1) for j in range(1,N+1))+tail,k-1)
        C=B
        if k>=3:
            valtail=div(S*5**(N+1),2**N*(N+1)*6**(N+1)) if up else 0
            y=0
            for j in range(N,-1,-1):
                y=C[j]+div(5*y,6)
            out.append(y+valtail)
    return out
def check(N):
    low=run(N,0)
    high=run(N,1)
    ratios=[Q(19*h,6*low[0]) for h in high[1:]]
    return low,high,ratios
if __name__=='__main__':
    for n in [24,25]:
        lo,hi,values=check(n)
        if n==24: control=values[-1]
        if n==25 or '--red' in sys.argv:
            for i,x in enumerate(values):
                assert x<targets[i], (n,i,x,targets[i])
    assert control>targets[-1]
    out=dict(scope='Dickman ratio bounds for s >= 19/6. Positive right-end series. Analytic monotonicity is separate.',
             scale=S,degree=25,lower=lo,upper=hi,ratios=list(map(rat,values)),
             targets=data['R'],red_degree=24,red_last=rat(control))
    file=here/'r27_endpoint.json'
    if '--generate' in sys.argv:file.write_text(json.dumps(out,indent=2)+'\n')
    assert out==json.loads(file.read_text())
    print('all 7 strict gates at degree 25. Last upper bound',values[-1])
