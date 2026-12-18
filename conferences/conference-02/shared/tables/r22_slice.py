"""Run python3 r22_slice.py prime_gap_verified_certificates.zip (requires numpy).
Kapila's bundle: https://github.com/a-kapila/maths-proofs/tree/main/prime-gaps
Conditional on the analytic inputs in Sections 8-11 and signed-prime tuple in 12.3.
No argument replays the analytic margins and the upper count for m=5 only.
"""
from fractions import Fraction as F
from math import comb,prod,isqrt
from hashlib import sha256
from zipfile import ZipFile
import json,sys
import numpy as np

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

def four(archive,K,D):
    path='prime_gap_verified/prime_gap_boundary_bundle/baseline/inherited/tuples/'
    raw=archive.read(path+'h4.csv')
    assert sha256(raw).hexdigest()=='4e8a733c2ad0d7ab2e6f8e7239f54bb844d2341fce87f328d4d325559f7ffe42'
    a=np.fromstring(raw.decode(),sep='\n',dtype=np.int64)[2305:2305+K]
    assert len(a)==K and np.all(np.diff(a)>0) and (a[0],a[-1])==(-37934836,44347442)
    bitmap=bytearray(int(a[-1]-a[0]+1))
    np.frombuffer(bitmap,dtype='u1')[a-a[0]]=1
    primes=bytearray([1])*(K+1)
    primes[:2]=bytes(2)
    for p in range(2,isqrt(K)+1):
        if primes[p]:
            primes[p*p::p]=bytes(len(range(p*p,K+1,p)))
    with archive.open(path+'h4_witness.csv') as f:
        next(f)
        for p in np.flatnonzero(np.frombuffer(primes,dtype='u1')).tolist():
            q,r=map(int,next(f).split(b','))
            assert q==p and 0<=r<p and 1 not in bitmap[(r-int(a[0]))%p::p]
    return count(-a[a<a[-1]-D],a[a>a[0]+D],D)

def five(K,D):
    x,y,w=2401174519,2430930259,4000000
    assert D>max(x,y,x+y-w)
    cut=232465000-K
    assert 0<cut<116921133
    return count(sieve(x-w,x),sieve(y-w,y)[:-cut],D)

def rational(v):
    return F(int(v['numerator']),int(v['denominator']))

rho=F(151320927303522335,2**59)
def row(m,archive=None):
    if m==4:
        k,d0,r,mu,q,C,eta,sigma,J=(5090000,850,10,F('.930251766176018'),F('15.23857870587577'),F('1.945365350719e-11'),F('1.081'),F(1048589,2**20),F('7.93969e-12'))
        d,D,B,V=850,82234776,4078328,F('.875')
        A_lo,C_hi=F('.00007932864327'),F('1.94506519e-11')
    else:
        k,d0,r,mu,q,C,eta,sigma,J=(232500000,35000,4,F('.944209242250749'),F('19.04804762745624'),F('1.491020798040e-14'),F('1.082'),F(1048577,2**20),F('5.90463e-15'))
        d,D,B,V=51800,4829981400,3308213800,F('.901')
        A_lo,C_hi=F('.00004932308916'),F('1.49092385e-14')
    K=k-d
    z=2*rho*sigma
    assert K<=k-d0 and eta>=F('1.081') and F('.525')<=z<1
    if archive:
        data=json.loads(archive.read(f'prime_gap_verified/verified_final/m{m}_final.json'))
        p=data['pair_calculation']
        assert (p['original_k'],p['k'])==(k,k-d0)
        assert (rational(p['rho']),rational(p['eta']),rational(p['sigma']))==(rho,eta,sigma)
        M=rational(p['radial']['moment_upper'])
        assert M<=5*V+F('.08') and J<=rational(p['J_lower'])
        assert q<=rational(data['q_lower']) and 2*z*z*M*rational(p['J_upper'])<=C
        assert mu*(1-prod(F(k-d0-j,k-j) for j in range(r)))/r<=rational(p['beta_lower'])
        if m==4:
            assert four(archive,K,D)==B
    if m==5:
        assert five(K,D)==B
    beta1=mu*(1-prod(F(K-j,k-j) for j in range(r)))/r
    beta2=F(d,k)*mu-F(d*(d-1),2*k*(k-1))*(r*V-mu+F(1,4*r))
    gain=2*z**2*J*beta1*((1+(eta-1)*mu)/(1-z*mu))**2
    cost=(C-gain)*F(k-d0,K)**2
    A=rho*q*K/k-m*(1-beta2)
    margin=A_lo-B*C_hi
    print(m,K,D,B,float(A),float(cost),float(A-B*cost),margin,float(margin))
    assert A>=A_lo and cost<=C_hi and margin>0
    return {f'm{m}_{name}':F(v) for name,v in dict(k=k,d=d,K=K,D=D,B=B,V=V,mu=mu,q=q,C0=C,Jlo=J,eta=eta,sigma=sigma,rho=rho,beta1=beta1,beta2=beta2,cost=cost,A=A,Alo=A_lo,Chi=C_hi,margin=margin).items()}

if __name__=='__main__':
    radial()
    if len(sys.argv)==2:
        with ZipFile(sys.argv[1]) as archive:
            for m in (4,5): row(m,archive)
        print('Checked H4 residues and count, H5 upper count, source endpoints and margins.')
    else:
        for m in (4,5): row(m)
        print('Partial replay only. Supply Kapila archive to check H4 tuple and source endpoints.')
