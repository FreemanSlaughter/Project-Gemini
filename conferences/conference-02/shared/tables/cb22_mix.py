"""Exact test of the cubic-to-quartic profile direction for 1,3,5 factors.
Scaled width delta=1/25. The lower threshold a in [0,1] varies.
"""
from fractions import Fraction as F
from math import factorial,prod,comb
from pathlib import Path
import json

def buchstab():
    # Paper 03 verify_buchstab, retaining both signs of the error.
    # On [i/2,(i+1)/2] put u=2v-i, (i-2+u)c'_j(u)=c_{j-1}(v-1).
    scale=10**22
    degree=36
    zero=([0]*(degree+1),0)
    init=[zero,([scale]+[0]*degree,0)]+[zero]*4
    prev2=prev=init
    lo,hi={},{}
    for i in range(4,50):
        row=init[:2]
        for j in range(2,6):
            if i<2*j:
                row.append(zero)
                continue
            rhs,eps=prev2[j-1]
            prevp,err=prev[j]
            p=[sum(prevp)]
            residual=0
            for l in range(degree):
                v,b=divmod(rhs[l]-l*p[l],(i-2)*(l+1))
                p.append(v)
                residual+=b
            residual+=abs(degree*p[-1]-rhs[-1])
            err+=(eps+residual+i-3)//(i-2)
            row.append((p,err))
        prev2,prev=prev,row
        if i%2:
            lo[(i+1)//2]=[F(sum(p)-e,scale) for p,e in row]
            hi[(i+1)//2]=[F(sum(p)+e,scale) for p,e in row]
    return lo,hi

def weights():
    lo,hi=buchstab()
    bot=[F(i,1000) for i in (6882,6447,5269,3178,1000)]
    top=[F(i,1000) for i in (6883,6492,5436,3460,1191)]
    for m in range(5):
        inds=[j-m for j in (1,3,5) if j>m]
        v=25-m
        # v*(sum c)' < sum c on [25-m,25] for m>=1.
        if m:
            assert F(v,v-1)*sum(hi[24][i-1] for i in inds if i>=2)<sum(lo[v][i] for i in inds)
        assert bot[m]<=sum(lo[25][i] for i in inds)
        assert top[m]>=F(25,v)*sum(hi[v][i] for i in inds)
    return bot,top

def energy(j,a):
    return sum((-1)**(i+k)*comb(j,i)*comb(j,k)*(1-a**(i+k))/(i+k)
               for i in range(1,j+1) for k in range(1,j+1))

def test(a,b,q):
    I=[energy(j,a) for j in range(5)]
    J=[energy(j,b) for j in range(5)]
    lower=sum(bot[m]*prod(J[3-i] for i in range(m))/factorial(m) for m in range(5))
    upper=0
    for m in range(1,5):
        T=F(m,4)*(I[4]**(m-1)-(1-(1-a)**4)**2*prod(I[3-i] for i in range(m-1)))
        V=I[4]**m
        z=min(T,2*V/(2-q))
        upper+=top[m]*(z-(2-q)*z*z/(4*V))/factorial(m)
    return lower*(F(2,9)+F(q,21))-upper

if __name__=='__main__':
    bot,top=weights()
    rows={}
    mesh=[F(x,100) for x in (0,6,12,20,30,45,65,100)]
    for a,b in zip(mesh,mesh[1:]):
        print(a,b,end=' ')
        for q in (0,1):
            gap=test(a,b,q)
            print(float(gap),end=' ')
            rows[f'a{int(100*a)}to{int(100*b)}_q{q}']=dict(num=str(gap.numerator),den=str(gap.denominator))
        print()
    assert all(1000*int(v['num'])>71*int(v['den']) for v in rows.values())
    upper0=sum(top[m]*energy(3,F(0))**m/factorial(m) for m in range(5))
    assert upper0<20
    eps=F(1,28)
    gain=(F(71,1000)-upper0*eps/21)*eps
    E=F(9,5)-F(2,5)*eps+F(3,35)*eps**2
    assert gain>F(1,800) and gain/(25*E)>F(1,36000)
    for k,v in dict(baseline_upper=upper0,negative_step=eps,score_gain_lower=gain/(25*E)).items():
        rows[k]=dict(num=str(v.numerator),den=str(v.denominator))
    Path('cb22_mix.json').write_text(json.dumps(dict(framework='Paper 03, j=1,3,5. delta=1/25. Lower endpoints and upper endpoints in hundredths, q=0 is normalized derivative test. Positive gap excludes gain.',rationals=rows),indent=2)+'\n')
