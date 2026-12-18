"""Exact endpoint-deletion search. See Paper 02. Python 3.12 with numpy.
Environment R23_DATA points to pruzze's h4 data directory (see r23_trim.py).
Arguments: path to Giraudin 2611.00516v2.zip, m, direct source price or 0
for the radial price, [unstarred=0]. Never run with assertions disabled.
"""
from fractions import Fraction as F
from math import lcm,prod
import numpy as np
from bisect import bisect_right
from r23_trim_exact import lists
from r23_trim import read_gz,count,rho,loss
import gzip,sys
assert __debug__
def inputs(m,up):
    if m==4:
        assert up
        return 5090000,850,10,F('.930251766176018'),F('15.238803151526'),F('1.945365350719e-11'),F('1.081'),F(1048589,2**20),F('7.93969e-12')
    assert m==5
    return 232500000,35000,4,F('.944209242250749'),F('19.0481293148756') if up else F('19.04804762745624'),F('1.491020798040e-14'),F('1.082'),F(1048577,2**20),F('5.90463e-15')
def endpoints(m,up,d,c):
    k,d0,r,mu,q,C,eta,sigma,J=inputs(m,up)
    assert d0<=d<=k*F('.00055')
    z=2*rho*sigma
    A=rho*q*(k-d)/k-m*(1-F(d,k)*mu+F(d*(d-1),2*k*(k-1))*loss(m)+F('1e-14'))
    if c:
        return A,c*(1+F(r*d,(r-1)*(k-2)))
    beta=mu*(1-prod(F(k-d-j,k-j) for j in range(r)))/r
    return A,(C-2*z*z*J*beta*((1+(eta-1)*mu)/(1-z*mu))**2)*F(k-d0,k-d)**2
def budgets(m,up,c):
    k,d0,r,mu,q,C,eta,sigma,J=inputs(m,up)
    z=2*rho*sigma
    slope=loss(m)/(2*k*(k-1))
    g=2*z*z*J*mu/r*((1+(eta-1)*mu)/(1-z*mu))**2
    # A=a+b*d+e*d^2. Radial cost=(p+h*fall(k-d,r))/(k-d)^2.
    # For direct price use p+h*d.
    a=rho*q-m*(1+F('1e-14'))
    b=(m*mu-rho*q)/k+m*slope
    e=-m*slope
    def fall(x):return prod(range(x-r+1,x+1))
    p,h=((c,c*r/((r-1)*(k-2))) if c else
        ((C-g)*(k-d0)**2,g*(k-d0)**2/fall(k)))
    den=lcm(*(v.denominator for v in (a,b,e,p,h)))
    a,b,e,p,h=(int(v*den) for v in (a,b,e,p,h))
    result=[]
    for d in range(d0,k*11//20000+1):
        num=a+d*(b+d*e)
        bot=p+h*(d if c else fall(k-d))
        assert bot>0
        if not c:num*=(k-d)**2
        result.append((num-1)//bot)
    for i in (0,1,100,len(result)-1):
        A,W=endpoints(m,up,d0+i,c)
        assert result[i]*W<A<=(result[i]+1)*W
    z=np.asarray(result,dtype=np.int64)
    assert np.all(np.diff(z)<=0) and np.all(np.diff(z,2)<=1)
    return z
def prep(m,path):
    if m==5:return lists(path)
    raw=read_gz('h4_k5089150_D82190538.txt.gz','bd59c601025b161e440ec9023a9a783efd2763d349ca4b4bcad91a383beb0800')
    v=np.fromstring(raw.decode(),sep='\n',dtype=np.int64)
    assert len(v)==5089150 and np.all(np.diff(v)>0)
    w=30000
    lo=max(int(v[-1]-v[w]),int(v[-w-1]-v[0]))
    return -v[:w][::-1],v[-w:],lo
def opt(a,b,D,y):
    n=len(y)-1
    assert n<min(len(a),len(b))
    lc=len(b)-np.searchsorted(b,D-a[::-1],side='right')
    rc=len(a)-np.searchsorted(a,D-b[::-1][:n],side='right')
    L=np.r_[0,np.cumsum(lc[:n])]
    R=np.r_[0,np.cumsum(rc)]
    total=int(lc.sum())
    assert total<=len(a)*len(b) and max(abs(y[0]),abs(y[-1]))+6*len(a)*len(b)<2**62
    t=np.arange(n+1,dtype=np.int64)
    def rec(lo,hi,j,h):
        if lo>hi:return (-10**18,)
        i=(lo+hi)//2
        if h==j:
            hi=min(hi,n-j)
            v=y[lo+j:hi+j+1]+L[lo:hi+1]+R[j]-j*t[lo:hi+1]
            ix=int(v.argmax())
            return (int(v[ix])-total,lo+ix,j)
        end=min(h,n-i)+1
        v=y[i+j:i+end]+L[i]+R[j:end]-i*t[j:end]
        ix=int(v.argmax())
        best=(int(v[ix])-total,i,j+ix)
        return max(best,rec(lo,i-1,j+ix,h),rec(i+1,hi,j,j+ix))
    best=rec(0,n,0,n)
    s,i,j=best
    B=count(a[:len(a)-i],b[:len(b)-j],D)
    assert int(y[i+j])-B==s
    return best+(B,)
def search(m,up,c,path):
    a,b,lo=prep(m,path)
    y=budgets(m,up,c)
    hi=int(a[-1]+b[-1])
    assert opt(a,b,lo,y)[0]<0<=opt(a,b,hi,y)[0]
    while hi-lo>2:
        mid=(hi+lo)//4*2
        if opt(a,b,mid,y)[0]>=0:hi=mid
        else:lo=mid
    best=opt(a,b,hi,y)
    red=opt(a,b,lo,y)
    print(m,up,c,hi,best,red,flush=True)
    assert red[0]<0<=best[0]
    _,i,j,B=best
    d=inputs(m,up)[1]+i+j
    A,C=endpoints(m,up,d,c)
    redB=count(a[:len(a)-i],b[:len(b)-j],lo)
    assert B*C<A<=redB*C
    print(d,redB,float(A),float(C),float(A-B*C),flush=True)
    return hi,best,red
if __name__=='__main__':
    search(int(sys.argv[2]),not int(sys.argv[4]) if len(sys.argv)>4 else True,F(sys.argv[3]),sys.argv[1])
