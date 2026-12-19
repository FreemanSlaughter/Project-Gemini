"""Exact row faces at the four vertices of the Round 36 Island 1 price region.
Run python3 r36_walls.py with r36_words.json alongside. Requires numpy.
"""
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import json
import numpy as np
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
        width=27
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


tab=json.loads(Path(__file__).with_name('r36_words.json').read_text())
corners=[(F(1217,420),F(3271,840)),(F(776,273),F(2095,546)),
         (F(779,273),F(2101,546)),(F(61,21),F(3277,840))]
for A,B in corners:
    J=A+B+1
    eps=A-1-B*B/8
    assert eps>0
    for name,words in tab.items():
        signed=name=='free'
        points=list(map(point,words))
        steps=[face(x,y,signed) for x,y in zip(points,points[1:])]
        print(A,B,name,len(steps),'lines, max relaxations',max(steps),flush=True)
