"""Probe the staged counts and conditional model by direct modular arithmetic."""
from pathlib import Path
from math import prod,log
import sys

root=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root/'rank8'))
from check import primes,milestones

n,h=15000,7500
qs=[q for q in primes if q<=397]
a=prod(qs)
def verify(start,L):
    # Evaluate the two-sided tail by summing over the nearest allowed left endpoint.
    g=int(L*42.540184521013998)+1
    origin=start+h-g
    flags=bytearray([1])*(2*g)
    counts=[]
    p=1/L
    for q in primes:
        p/=1-1/q
        if q<=397:
            exterior=p
            lo,hi=-origin%q,2*g
        else:
            lo,hi=g-h+(-start)%q,g+h
        flags[lo:hi:q]=bytes(len(range(lo,hi,q)))
        if q in milestones:
            counts.append(sum(flags[g-h:g+h]))
            if len(counts)==1:
                left=[x for x in range(1,h+1) if flags[g-x]][55]
                right=[x for x in range(h) if flags[g+x]][55]
    # right_empty[k] is the probability that offsets 0..k-1 contain no prime.
    right_empty=[1.]
    for k in range(g):
        right_empty.append(right_empty[-1]*(1-flags[g+k]*(p if k<h else exterior)))
    empty=1.
    total=0.
    for k in range(1,g):
        prob=flags[g-k]*(p if k<=h else exterior)
        if k>left:total+=empty*prob*right_empty[max(right+1,g-k)]
        empty*=1-prob
    return counts,1e13*(total+empty*right_empty[right+1])

print('row checked maximum_relative_difference')
for i,line in enumerate(Path('cover/custom.15000.397').read_text().splitlines(),1):
    r=list(map(int,line.split()[1:]))
    b=-sum(x*(a//q)*pow(a//q,-1,q) for x,q in zip(r,qs,strict=True))%a
    L=log((24117249+12*8192)*a+b)
    data=Path(f'build/train.{i}').read_text().splitlines()
    errors=[]
    for j in range(32):
        m,w,x,y,z,s=data[(2*j+1)*len(data)//64].split()
        counts,score=verify(a*int(m)+b,L)
        assert counts==list(map(int,[w,x,y,z]))
        errors.append(abs(float(s)-score)/score)
    assert max(errors)<1e-10
    print(i,len(errors),f'{max(errors):.3g}')
