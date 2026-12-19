"""Triple support at one interior price of the Round 36 Island 1 region.
Run python3 r36_flow.py with r36_words.json alongside. Requires numpy.
"""
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import json
import numpy as np
def point(w):
    n=len(w)
    return F(sum(w),n),sum((A*d+B*w[i-1]+w[(i-2)%n])*d for i,d in enumerate(w))/n

def face(x,y,signed,good):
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
        assert s+3*F(1,10**8)<29*A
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
    fee=F(1,10**8)
    scale=lcm(fee.denominator,*(v.denominator for v in coeff))
    d,e,f,g,h,r,t,u,v,w=[int(a*scale) for a in coeff]
    i=np.array(labels,dtype=object)[:,None,None];j=i.reshape(1,-1,1);k=i.reshape(1,1,-1)
    E=d+e*i+f*j+g*k+h*i*i+r*j*j+t*k*k+u*i*j+v*j*k+w*k*i
    E-=scale//fee.denominator
    for g in good:E[tuple(i-labels.start for i in g)]+=scale//fee.denominator
    p=np.zeros((len(labels),len(labels)),dtype=object)
    for steps in range(40):
        best=(E+p[:,:,None]).min(axis=0)
        if (best>=p).all():break
        p=np.minimum(p,best)
    else:raise ValueError((x[0],y[0],p.min()))
    if signed:
        assert p.max()==0 and eps*width**2/4-c-fee>=F(-p.min(),scale)
    return steps


tab=json.loads(Path(__file__).with_name('r36_words.json').read_text())

def edges(w):
    return {(w[(i-2)%len(w)],w[i-1],w[i]) for i in range(len(w))}
A=F('2.87');B=F('3.86535');J=A+B+1;eps=A-1-B*B/8
for name,words in tab.items():
    for w,v in zip(words,words[1:]):
        good=edges(w)|edges(v)
        nodes=lambda w:{(x,y) for x,y,z in edges(w)}
        assert len(nodes(w))==len(w) and len(nodes(v))==len(v)
        common=nodes(w)&nodes(v)
        assert len(good)-len(nodes(w)|nodes(v))+1+(not common)==2
        face(point(w),point(v),name=='free',good)

    print('done',name)
