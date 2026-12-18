"""Exact signed threshold checks using only the standard library. Run beside cb23_tail.json."""
from math import comb, isqrt
from fractions import Fraction as F
from pathlib import Path
import sys,json

def rat(f):return dict(num=f.numerator,den=f.denominator)
def polynomial(n,r,b):
    # Average product of j coordinates on a row having r plus signs.
    return sum(F(z * sum((-1)**(j-i)*comb(r,i)*comb(n-r,j-i) for i in range(j+1)),comb(n,j)) for j,z in enumerate(b) if z)
def check(row,red=False):
    H=row['H']
    n=len(H)
    assert sorted(set(H))==H and H[0]==0 and 50<=n<=89 and H[-1]<=486
    for p in range(2,n+1):
        assert len({t%p for t in H})<p
    b=row['b']
    assert len(b)==n+1 and b[0]>0
    assert max(polynomial(n,r,b) for r in range(50))<=0
    L=sum((j-1)*abs(b[j]) for j in range(3,n+1))
    M=abs(b[2])+sum(j*abs(b[j]) for j in range(1,n+1))
    def margin(s):return b[0]*(s*s)-L*s-M
    s=(L+isqrt(L**2+4*b[0]*M))//(2*b[0])+1
    assert margin(s-1)<=0<margin(s) and s*s>H[-1]
    if red and margin(s-1)<=0:raise SystemExit('RED: threshold root one lower fails the strict margin')
    return dict(n=n,span=H[-1],L=L,M=M,s=s,green=margin(s),red=margin(s-1),
      fraction=rat(F(margin(s),(s*s)*sum(map(abs,b)))))
if __name__=='__main__':
    if not __debug__:raise RuntimeError("run with assertions enabled")
    doc=json.loads(Path(__file__).with_suffix('.json').read_text())
    for row in doc['rows']:
        if check(row,"--red" in sys.argv)!=row["checks"]:raise ValueError("replay mismatch")
        v=row['checks']
        print(v['n'],v['span'],v['s'],v['s']**2, v['green'],v['red'])
