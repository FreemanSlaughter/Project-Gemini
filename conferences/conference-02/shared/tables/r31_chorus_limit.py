"""Integer samples for the odd-grid limit theorem. Run with Python 3 -I."""
from math import comb
from pathlib import Path
from fractions import Fraction as Q
import sys,json
assert __debug__
def rat(x):return {'num':x.numerator,'den':x.denominator}
def data():
    K=[1]
    for j in range(1,13):
        A=sum(comb(j,i)*v for i,v in enumerate(K))
        B=sum(comb(j+2,i)*v for i,v in enumerate(K))
        K.append(1+B+(comb(j+2,2)-1)*(1+A))
        assert K[-1]>=1+A
    examples=[]
    for k in (1,2,3,10,100,1000):
        n=10*k+3
        t=3*k+1
        r=n-t
        N=10*t*r-n
        q,rem=divmod(N,n)
        s=q*t
        assert rem==r and N%2==1 and 10*N==21*n*n-6*n-1
        assert 10*t-3*n==1 and 10*s-3*N==-1
        assert 4*s>N and N>2*n*n
        examples.append(dict(n=n,N=N,t=t,s=s,coarse=rat(Q(t,n)),fine=rat(Q(s,N))))
    count=0
    for n in range(3,82,2):
        R=(21*n*n-6*n-1)//10
        for N in range(R+1+(R%2),R+2*n+1,2):
            assert 10*N>21*n*n-6*n-1 and N%2
            q,r=divmod(N,n)
            for t in range(1,n):
                for s in (q*t+max(0,r+t-n),q*t+min(t,r)):
                    assert abs(n*s-N*t)<=t*(n-t)
                    for a,b in [(1,2),(1,4),(3,10)]:
                        assert (b*t-a*n)*(b*s-a*N)>0,(n,N,t,s,a,b)
                        count+=1
    return dict(absolute_bounds=K,examples=examples,endpoint_checks=count)
if __name__=='__main__':
    got=data()
    assert got==json.loads(Path(__file__).with_suffix('.json').read_text())
    if '--red' in sys.argv:
        x=got['examples'][0]
        assert 10*x['s']>3*x['N'], ('rounding crosses 3/10 at equality',x)
    if '--red-quadratic' in sys.argv:
        x=got['examples'][-1]
        assert 10*x['N']<=20*x['n']**2,('2n^2 is insufficient',x)
    print('PASS',got['endpoint_checks'],got['absolute_bounds'][:5],got['examples'][0])
