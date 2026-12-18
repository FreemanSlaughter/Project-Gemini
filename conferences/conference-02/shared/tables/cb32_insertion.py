"""Finite tests of the insertion identity and rational twin-count implication."""
from fractions import Fraction as Q
from pathlib import Path
import json,argparse
from math import prod

def factors(m):
    ans=[]
    q=2
    while q*q<=m:
        while m%q==0:
            ans.append(q)
            m//=q
        q+=1
    if m>1: ans.append(m)
    return ans

def falling(k,j):
    return prod(k-i for i in range(j))

def rat(x):
    return dict(num=x.numerator,den=x.denominator)

def verify(ok,msg):
    if not ok: raise SystemExit('FAIL '+msg)

def check(red):
    margin=1-Q(11,10)+Q(9,20)-Q(11,60)
    verify(margin==Q(1,6),'margin')
    X=10000
    L=Q(2)
    # Any positive L works in the exact identities. This is a rational test value.
    fac=[factors(i) for i in range(2*X+3)]
    primes={i for i,s in enumerate(fac) if len(s)==1}
    def good(m):
        s=fac[m]
        return s[-1]**2>m and len(s)==len(set(s))
    A=[Q(0)]*4
    G=[Q(0)]*4
    twins=0
    for p in sorted(primes):
        if not X<p<=2*X: continue
        m=p+2
        k=len(fac[m])-1
        twins+=int(k==0)
        for j in range(4):
            value=falling(k,j)*L**(-k)
            A[j]+=value
            if good(m):G[j]+=value
    D=[b-a for a,b in zip(A,A[1:])]
    bound=A[0]-A[1]+A[2]/2-A[3]/6
    verify(bound<=twins and bound==A[0]/3-2*D[0]/3+D[1]/3-D[2]/6,'defects')
    inserted=[Q(0)]*3
    for q in primes:
        for b in range(max(2,(X+2)//q+1),(2*X+2)//q+1):
            m=b*q
            if m-2 not in primes or not good(m):continue
            if not red and q*q>m:continue
            k=len(fac[b])-1
            for j in range(3):
                inserted[j]+=falling(k,j)*L**(-k-1)
    verify(inserted==G[1:],f'counting the giant gives {inserted[0]} versus {G[1]}')
    return dict(tier='Finite exact identities and scalar margin',framework='Arithmetic test interval only, proposed asymptotic bounds open',X=X,test_L=rat(L),margin=rat(margin),twins=twins,lower=rat(bound),A=list(map(rat,A)),good=list(map(rat,G)),inserted=list(map(rat,inserted)))
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--write',action='store_true')
    ap.add_argument('--red',action='store_true')
    args=ap.parse_args()
    data=check(args.red)
    path=Path(__file__).with_suffix('.json')
    if args.write:path.write_text(json.dumps(data,indent=2)+'\n')
    verify(json.loads(path.read_text())==data,'replay mismatch')
    print('PASS', data)
