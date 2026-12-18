"""Full finite checks for November-window deletions with the small-coordinate improvement. Run without -O.
Requires numpy. Supply Kapila's prime_gap_verified_certificates.zip as argv[1].
Set R23_DATA to the data folder or place h4_k5089150_D82190538.txt.gz and h4_witness.csv.gz next to this script from
https://github.com/pruzze/bounded-gaps-witnesses/tree/e04144013918630e5663f4cc17c5c87851d89d37/kapila_h2_h5/data
Analytic assumptions: Paper 02 prop:slicing and Kapila v2, plus the Q enclosures in
the same repository's src/qcert/logs/log_m{4,5}.txt for the two upgraded rows.
Assumes Giraudin 2611.00516v2 Thm 1 and signed prime description for both H5 rows.
Does not assume any H4 finite checks. No optimality or literature priority claim.
"""
import os
from r23_dispersion import check_source,loss
from fractions import Fraction as F
from math import comb,prod,isqrt
from hashlib import sha256
from zipfile import ZipFile
from pathlib import Path
import gzip,sys,json
import numpy as np
assert __debug__

def radial():
    # Bernstein coefficients of (1+.081x)^2-(5x^2+.08)(1-.525x)^2
    a,z,c=F('.081'),F('.525'),F('.08')
    p=[1-c,2*a+2*c*z,a*a-c*z*z-5,10*z,-5*z*z]
    for s in range(16):
        t=[sum(p[j]*comb(j,i)*s**(j-i)/16**j for j in range(i,5)) for i in range(5)]
        for i in range(5):
            assert sum(t[j]*F(comb(i,j),comb(4,j)) for j in range(i+1))>0

def sieve(a,b):
    assert a>isqrt(b)
    p=bytearray([1])*(b-a+1)
    for v in range(2,isqrt(b)+1):
        i=(-a)%v
        p[i::v]=bytes(len(range(i,len(p),v)))
    return np.flatnonzero(np.frombuffer(p,dtype='u1'))+a

def count(l,h,D):
    return int((len(h)-np.searchsorted(h,D-l,'right')).sum())

def read_gz(name,digest):
    src=(Path(os.environ.get('R23_DATA',Path(__file__).parent))/name).read_bytes()
    assert sha256(src).hexdigest()==digest
    return gzip.decompress(src)

def verify_four(i,j,D):
    raw=read_gz('h4_k5089150_D82190538.txt.gz','bd59c601025b161e440ec9023a9a783efd2763d349ca4b4bcad91a383beb0800')
    a=np.fromstring(raw.decode(),sep='\n',dtype=np.int64)
    K=5089150
    assert a.size==K and (a[0],a[-1])==(-37934836,44318042) and np.all(np.diff(a)>0)
    bitmap=bytearray(int(a[-1]-a[0]+1))
    np.frombuffer(bitmap,dtype='u1')[a-a[0]]=1
    primes=bytearray([1])*(K+1)
    primes[:2]=bytes(2)
    for p in range(2,isqrt(K)+1):
        if primes[p]:
            primes[p*p::p]=bytes(len(range(p*p,K+1,p)))
    f=iter(read_gz('h4_witness.csv.gz','5d36c8ec6e9d29ee9dcfcb4adb14e9440cac41cecfec0e2158f9123b9f80f455').splitlines())
    next(f)
    for p in np.flatnonzero(np.frombuffer(primes,dtype='u1')).tolist():
        q,r=map(int,next(f).split(b','))
        assert q==p and 0<=r<p and 1 not in bitmap[(r-int(a[0]))%p::p]
    a=a[i:K-j]
    return [count(-a[a<a[-1]-t],a[a>a[0]+t],t) for t in (D,D-2)]

def verify_five(i,j,D):
    x,y,w=2427786701,2391510637,3200000
    assert D-2>max(x,y,x+y-w) and 0<=i<117071452 and 0<j<115393548
    # The ith-trimmed surviving subset is contained in the ith-trimmed full
    # prime interval. Every survivor still has i greater original magnitudes.
    left,right=sieve(x-w,x),sieve(y-w,y)
    return [count(left[:len(left)-i],right[:len(right)-j],t) for t in (D,D-2)]

def rational(v):
    return F(int(v['numerator']),int(v['denominator']))

rho=F(151320927303522335,2**59)
def check(archive,m,i,j,D,B,up):
    if m==4:
        k,d0,r,mu,C,eta,sigma,J=5090000,850,10,F('.930251766176018'),F('1.945365350719e-11'),F('1.081'),F(1048589,2**20),F('7.93969e-12')
        V=F('.875')
        q,Q=F('15.238803151526'),F('15.238803151527')
        assert up
        actual,redB=verify_four(i,j,D)
    else:
        k,d0,r,mu,C,eta,sigma,J=232500000,35000,4,F('.944209242250749'),F('1.491020798040e-14'),F('1.082'),F(1048577,2**20),F('5.90463e-15')
        V=F('.901')
        q,Q=F('19.0481293148756') if up else F('19.04804762745624'),F('19.0481293148757')
        actual,redB=verify_five(i,j,D)
    assert B==actual
    d=d0+i+j
    K=k-d
    z=2*rho*sigma
    assert K<=k-d0 and eta>=F('1.081') and F('.525')<=z<1
    data=json.loads(archive.read(f'prime_gap_verified/verified_final/m{m}_final.json'))
    p=data['pair_calculation']
    assert (p['original_k'],p['k'])==(k,k-d0)
    assert (rational(p['rho']),rational(p['eta']),rational(p['sigma']))==(rho,eta,sigma)
    M=rational(p['radial']['moment_upper'])
    assert M<=5*V+F('.08') and J<=rational(p['J_lower'])
    if up:
        assert q<=Q-rational(data['support_loss_upper'])
    else:
        assert q<=rational(data['q_lower'])
    assert 2*z*z*M*rational(p['J_upper'])<=C
    assert mu*(1-prod(F(k-d0-jj,k-jj) for jj in range(r)))/r<=rational(p['beta_lower'])
    beta1=mu*(1-prod(F(K-jj,k-jj) for jj in range(r)))/r
    s=check_source(archive,m)
    assert F(d,k)<=F('.00055')
    beta2=F(d,k)*mu-F(d*(d-1),2*k*(k-1))*loss(m)-F('1e-14')
    gain=2*z**2*J*beta1*((1+(eta-1)*mu)/(1-z*mu))**2
    cost=(C-gain)*F(k-d0,K)**2
    A=rho*q*K/k-m*(1-beta2)
    # Outward decimal endpoints for short rational replays.
    Alo=F(A*10**15//1,10**15)
    Chi=F(-((-cost*10**24)//1),10**24)
    margin=Alo-B*Chi
    assert A>=Alo and cost<=Chi and margin>0
    budget=Alo//Chi
    print(m,up,K,D,B,budget,redB,Alo*10**15,Chi*10**24,margin*10**24,flush=True)
    assert budget*Chi < Alo < (budget+1)*Chi and redB>budget
    assert A < redB*cost
    return {f'm{m}_{int(up)}_{key}':F(v) for key,v in dict(redB=redB,budget=budget,s=s,loss=loss(m),k=k,d=d,K=K,D=D,B=B,i=i,j=j,V=V,mu=mu,q=q,C0=C,Jlo=J,eta=eta,sigma=sigma,rho=rho,beta1=beta1,beta2=beta2,cost=cost,A=A,Alo=Alo,Chi=Chi,margin=margin).items()}

def verify(name,upgrade=False):
    radial()
    with ZipFile(name) as archive:
        rows=(check(archive,4,439,585,82188138,4165780,True)
               |check(archive,5,530,17247,4817175124,3249948107,False))
        if upgrade:
            rows.update(check(archive,5,0,35703,4816790336,3242530101,True))
        return rows

if __name__=='__main__':
    verify(sys.argv[1],'--upgrade' in sys.argv)
