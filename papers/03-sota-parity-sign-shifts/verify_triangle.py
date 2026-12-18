"""Exact upper estimates from neighbourhood triangle counts."""
from functools import cache
from math import gcd
from fractions import Fraction as F
from pathlib import Path
import json,sys
# The last entry follows from (4,6) by the order-166 matrix obstruction.
CAP={(4,5):25,(4,6):41,(5,5):46,(6,6):165}
CAP.update({(3,j):v for j,v in enumerate([18,23,28,36,41,50,59],6)})
S=1<<32
def roof(U):
    # Concave majorant of 2U(i)-3i^2. Raise every slope to the next multiple of 1/S.
    hull=[]
    for i,t in enumerate(U):
        y=2*t-3*i*i
        while len(hull)>=2:
            (a,u),(b,v)=hull[-2:]
            if (v-u)*(i-b)>(y-v)*(b-a):break
            hull.pop()
        hull.append((i,y))
    Q=[0]
    for (a,u),(b,v) in zip(hull,hull[1:]):
        step=-((u-v)*S//(b-a))
        offset=Q[-1]
        Q.extend(offset+j*step for j in range(1,b-a+1))
    assert len(Q)==len(U)
    assert all(x>=S*(2*U[i]-3*i*i) for i,x in enumerate(Q))
    assert all(2*Q[i]>=Q[i-1]+Q[i+1] for i in range(1,len(Q)-1))
    return Q

def slice_bounds(A,B,n):
    m=n-1
    left=max(0,n-len(B))
    right=min(m,len(A)-1)
    if left>right:return None
    shift=S*m*(m+2)
    def val(i):return A[i]+B[m-i]+shift
    a,b=left,right
    while a<b:
        c=(a+b)//2
        if val(c)<val(c+1):a=c+1
        else:b=c
    peak=a
    if val(peak)<0:return None
    def side(end,red):
        def deg(i):return i if red else m-i
        if val(end)>=0:return (n*deg(end)//2)*2
        pos,neg=peak,end
        while abs(pos-neg)>1:
            mid=(pos+neg)//2
            if val(mid)>=0:pos=mid
            else:neg=mid
        p,q=val(pos),val(neg)
        return 2*((n*(deg(pos)*(p-q)+p))//(2*(p-q)))
    r,b=side(right,True),side(left,False)
    if r+b<n*m:return None
    return r,b

@cache
def profiles(k,l):
    if k>l:return profiles(l,k)[::-1]
    if k==2:return ([0]*l,[i*(i-1) for i in range(l)])
    A=roof(profiles(k-1,l)[0])
    B=roof(profiles(k,l-1)[1])
    x,y=[0],[0]
    for n in range(1,CAP.get((k,l),len(A)+len(B))+1):
        if (k,l) in CAP and n==CAP[k,l]:break
        z=slice_bounds(A,B,n)
        if z is None:break
        x.append(z[0]);y.append(z[1])
    return x,y

def run():
    # Explicit tests for the equality case at n=165. The rank proof is on paper.
    assert all(40*164+3*d*(164-d)-164*163==-3*(d-82)**2 for d in range(165))
    assert 165%3==0 and 165%9!=0 and 166==2*83
    assert all((x*x+1)%3!=0 for x in range(3))
    cap6=roof(profiles(5,6)[0])
    assert slice_bounds(cap6,cap6,165)==(13530,13530)
    assert slice_bounds(cap6,cap6,166) is None
    table=[[len(profiles(k,l)[0]) for k in range(2,l+1)] for l in range(2,13)]
    rows=[]
    for k,Q,start,end,expected in [(6,30,7,619,165),(7,210,137,2567,558),
                                    (12,2310,221,1577173,327682)]:
        R=table[k-2][-1]
        phi=sum(gcd(j,Q)==1 for j in range(Q))
        blocks,rem=divmod(end-start+1,Q)
        tail=sum(gcd(start+j,Q)==1 for j in range(rem))
        assert R==expected==blocks*phi+tail
        assert gcd(end,Q)==1
        L=F(phi,Q*(R-1))
        rows.append(dict(k=k,Q=Q,A=start,B=end,D=end-start,R=R,phi=phi,
            blocks=blocks,rem=rem,tail=tail,red_truncate_right=R-1,
            slope=dict(num=str(L.numerator),den=str(L.denominator))))
    return dict(tier='Exact rational',framework='Two-colour neighbourhood edge bounds for simultaneous shifts',
        caps=[[k,l,v] for (k,l),v in sorted(CAP.items())],
        table=table,rows=rows,red='At 165 the triangle inequality alone permits both degree sums 13530. The matrix obstruction is necessary for this step.')
if __name__=='__main__':
    assert __debug__
    data=run()
    print(data['rows'])
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(data,indent=2)+'\n')
