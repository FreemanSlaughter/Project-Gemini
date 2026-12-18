import json
import sys
from fractions import Fraction as Q
from math import comb, perm
from pathlib import Path


def bin_masses():
    scale, bins = 10**9, 512

    def logceil(a, b):
        assert b <= a <= 6*b
        v = Q(a-b, a+b)
        upper = 2*sum(v**(2*i+1)/(2*i+1) for i in range(50))
        upper += 2*v**101/(101*(1-v*v))
        return -(-upper*scale//1)

    # Positive-index bin masses, with the constant term added below.
    w = [0]+[logceil(i+1, i) for i in range(1, bins)]
    powers = [[1]+[0]*bins]
    for _ in range(15):
        row = [0]*(bins+1)
        for j, x in enumerate(powers[-1]):
            if x:
                for i in range(1, min(bins, bins+1-j)):
                    row[i+j] += x*w[i]
        powers.append(row)

    return logceil,powers
logceil,powers=bin_masses()
def recur(t,k):
 w=[logceil(t,1024)]+[logceil(i+1,i) for i in range(1,512)]
 P=10**10
 v=[P]*513
 c=Q(0)
 for j in range(17,k-1,-1):
    b=[]
    for i in range(513):
        # x in [i,i+j]/512, remaining sum < 2-x
        a=512-i
        den=(2*k+1-j)*(a-j)-(512+a-j)
        if den<=0 or a<=j:b.append(P);continue
        z=sum(w[r]*(a-r)*v[i+r] for r in range(a))
        b.append(min(P,-(-(z*(a-j))//(10**9*a*den))))
    v=b
    if j<=k+1:
        tot=sum(comb(j,l)*w[0]**(j-l)*sum(a*b for a,b in zip(v,powers[l])) for l in range(j+1))
        c+=Q(tot,P*10**(9*j)*perm(2*k+1,j))
 return c
if __name__=='__main__':
 doc=dict(tier="Exact integer arithmetic",framework="Paper 03 capped sieve hypotheses with triangular extensions through size 18",rationals={})
 for k,t in [(10,4050),(11,3490),(12,3447),(13,3441),(14,3440)]:
    c=recur(t,k)
    upper=Q(-(-c*10**11//1),10**11)
    theta=Q(1,2)-Q(52,9*t)-Q(1,10**8)
    g=theta*Q('2.0071443')-Q('1.000200463')-2*Q('1.000403')*upper
    print(t,k,upper*10**11,g*10**8//1)
    assert g>0
    for name,x in [('k',Q(k)),('tail',c),('upper',upper),('margin',g)]:
        doc['rationals'][str(t)+'_'+name]=dict(num=str(x.numerator),den=str(x.denominator))
 if len(sys.argv)==2:Path(sys.argv[1]).write_text(json.dumps(doc,indent=2)+'\n')
