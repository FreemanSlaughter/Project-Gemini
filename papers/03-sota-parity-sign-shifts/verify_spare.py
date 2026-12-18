"""Exact arithmetic for the distance-130 Selberg weight."""
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path
import json
import sys

lib = run_path(str(Path(__file__).with_name('verify_krylov.py')))
H = [0,4,6,10,16,18,28,30,34,36,48,58,60,64,66,70,76,78,84,88,94,100,
     106,108,114,118,120,126,130]
v = [5711586881884987169552551, -315283230086526622402074000,
     5134407852861055155017553596, -38858983809600658837557587098,
     166052633652922917694598150525, -445427151559018310617471189038,
     799627788028689900341240175978, -1000000000000000000000000000000,
     892666983759591292074511951395, -575854143647295637012025753981,
     268856479104508086895308082344, -89915090562179616105413313384,
     20984666061357351024946040974, -3243685039734367442807478392,
     298274299444974501953428603, -12347410059208992863587550]


def moment():
    assert sorted(set(H))==H and len(H)==29 and H[-1]==130
    for p in range(2,30):
        assert len({x%p for x in H}) < p
    mu = list(lib['moments'](28,31))
    I,J = (sum(x*y*mu[i+j+r] for i,x in enumerate(v)
               for j,y in enumerate(v)) for r in (0,1))
    assert I>0 and J/I > Q('3.41679')
    return J/I


def loglo(n):
    u = Q(n-1,n+1)
    return 2*sum(u**(2*j+1)/(2*j+1) for j in range(120))


def one_small():
    # x(1.3-.3x)^2 times chord for log(24-x) and geometric lower sum
    assert loglo(23)>Q('3.135494') and loglo(24)>Q('3.178053')
    ans = 0
    for i,c in enumerate([169,-78,9]):
        for j,d in enumerate([3178053,3135494-3178053]):
            for k in range(5):
                l = 2+i+j+k
                ans += Q(c*d,10**8*25**k*l)*(1-Q(5,28)**l)
    return ans


def two_small():
    # Lower left value of the increasing second difference and of 1/(1-(x+y)/25).
    # Upper right value of xy in the denominator.
    n = 512
    q = 28*n
    def phi(i):
        u = max(0,q-i)
        return 7*q*u + 3*u*u
    total = 0
    for i in range(5*n,q,23):
        for j in range(5*n,q,23):
            diff = 10*q*q-phi(i)-phi(j)+phi(i+j)
            assert diff>=0
            num = diff**2*25*q*23**2
            den = 2*(10*q*q)**2*(i+23)*(j+23)*(25*q-i-j)
            total += (10**15*num)//den
    return Q(total,10**15)


def run():
    lower = {}
    coeff = dict(lib['buch']['coefficients']({25}))[25]
    for key,val in zip(['A','B','C'],[1+coeff[2],one_small(),two_small()]):
        lower[key] = Q(val*10**6//1,10**6)
    mass = sum(lower.values())
    M = Q('3.41679')
    R = Q('0.2099999')
    delta = Q(1,25)
    norm = Q('1.03')
    gap = R*M+delta*mass/norm-1
    print(lower,gap,float(gap),flush=True)
    assert gap>0 and R+delta<Q(1,4)
    lower.update(M=M,R=R,delta=delta,norm=norm,gap=gap,ratio=moment())
    return dict(tier='Exact integers and fractions', framework='Spare Selberg square',
                shifts=H, coeff=v, rationals={key:dict(num=str(x.numerator),
                    den=str(x.denominator)) for key,x in lower.items()})


if __name__=='__main__':
    result = run()
    if len(sys.argv)==2:
        Path(sys.argv[1]).write_text(json.dumps(result,indent=2)+'\n')
