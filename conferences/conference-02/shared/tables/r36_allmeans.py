"""Exact row faces at the prices of Round 36 Island 1 note 020.
Run python3 r36_allmeans.py with r36_words.json alongside. Requires numpy.
"""
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import json
import numpy as np
A=F('2.86773101283071')
B=F('3.86307751847684')
J=A+B+1
eps=A-1-B*B/8
assert eps>0
def point(w):
    n=len(w)
    return F(sum(w),n),sum((A*d+B*w[i-1]+w[(i-2)%n])*d for i,d in enumerate(w))/n

def face(x,y,signed):
    s=(y[1]-x[1])/(y[0]-x[0])
    b=x[1]-s*x[0]
    if signed:
        z=s/(2*J)
        c=b+J*z*z
        assert 0<=z<=1
        def cost(i,j,k):
            u,v,w=i-z,j-z,k-z
            return (u+B*v/2+w)**2/2+eps*(u*u+2*v*v+w*w)/4-c
        width=25
        labels=range(-width,width+1)
    else:
        assert s<29*A
        labels=range(15)
        def cost(i,j,k):
            return A*k*k+B*j*k+i*k-s*k-b
    # Integer array for a quadratic in three variables.
    o=cost(0,0,0)
    unit=[(1,0,0),(0,1,0),(0,0,1)]
    lin=[(cost(*u)-cost(*[-v for v in u]))/2 for u in unit]
    diag=[cost(*u)-o-h for u,h in zip(unit,lin)]
    cross=[cost(*[a+b for a,b in zip(u,v)])-cost(*u)-cost(*v)+o for u,v in zip(unit,unit[1:]+unit[:1])]
    coeff=[o]+lin+diag+cross
    scale=lcm(*(v.denominator for v in coeff))
    d,e,f,g,h,r,t,u,v,w=[int(a*scale) for a in coeff]
    i=np.array(labels,dtype=object)[:,None,None];j=i.reshape(1,-1,1);k=i.reshape(1,1,-1)
    E=d+e*i+f*j+g*k+h*i*i+r*j*j+t*k*k+u*i*j+v*j*k+w*k*i
    p=np.zeros((len(labels),len(labels)),dtype=object)
    for steps in range(40):
        best=(E+p[:,:,None]).min(axis=0)
        if (best>=p).all():break
        p=np.minimum(p,best)
    else:raise ValueError((x[0],y[0],p.min()))
    if signed:
        assert p.max()==0 and eps*width**2/4-c>=F(-p.min(),scale)
    return steps

for name,words in json.loads(Path(__file__).with_name('r36_words.json').read_text()).items():
    signed=name=='free'
    lo,hi=(-5,6) if signed else (0,10)
    assert all(1<=len(w)<=18 and all(type(i)==int and lo<=i<=hi for i in w) for w in words)
    points=list(map(point,words))
    assert points[0][0]==0 and points[-1][0]==(F(1,2) if signed else 5)
    assert all(x[0]<y[0] for x,y in zip(points,points[1:]))
    steps=[face(x,y,signed) for x,y in zip(points,points[1:])]
    print(name,len(steps),'supporting lines, at most',max(steps),'relaxations')

# The last nonnegative boundary and the length-18 obstruction.
tab=json.loads(Path(__file__).with_name('r36_words.json').read_text())
floor=list(map(point,tab['floor']))
free=list(map(point,tab['free']))
assert all(max(w)<=5 for w in tab['free'] if point(w)[0]<=F(5,14))
def interp(t):
    for (a,b),(c,d) in zip(floor,floor[1:]):
        if a<=t<=c:return b+(d-b)*(t-a)/(c-a)
u=dict(free)
loss=interp(F(83,18))-u[F(7,18)]-J*(25-10*F(7,18))
assert loss>F('0.011')
assert F(5,14) in u and not any(F(5,14)<t<F(7,18) for t in u)
slopes=[(d-b)/(c-a) for (a,b),(c,d) in zip(free,free[1:])]
assert all(a<b for a,b in zip(slopes,slopes[1:]))
assert (10**14*u[F(1,6)]).denominator==18
print("Last boundary loss at 83/18 =",loss)
