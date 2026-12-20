"""Recompute four survival counts and the conditional merit probability using modular division."""
from math import prod,log,isqrt
from paired import first,blocks,here,scan,limits
import sys
from pathlib import Path
bits=bytearray([1])*196608
for q in range(2,isqrt(len(bits))+1):
    if bits[q]:bits[q*q::q]=bytes(len(range(q*q,len(bits),q)))
primes=[q for q in range(2,len(bits)) if bits[q]]
wheel=[q for q in primes if q<=401]
A=prod(wheel)
def base(line):
    c,*rs=map(int,line.split())
    return -sum(a*(A//q)*pow(A//q,-1,q) for q,a in zip(wheel,rs,strict=True))%A
B={i:base(line) for i,line in enumerate((here/'cover/custom.15200.401').read_text().splitlines(),1)}
def direct(i,m):
    start=B[i]+m*A
    # All windows in this sample are scored at the log of its common midpoint.
    L=log(B[i]+(first+8192*blocks)*A)
    g=1+int(L*42.540184521013998)
    ok=bytearray([1])*(2*g)
    h=7600
    p=o=1/L
    counts=[]
    milestones={max(q for q in primes if q<=cut) for cut in (16384,32768,65536,196607)}
    for q in primes:
        p/=1-1/q
        if q<=401:
            o=p
            x,y=(g-h-start)%q,2*g
        else:
            x,y=g-h+(-start%q),g+h
        ok[x:y:q]=bytes(len(range(x,y,q)))
        if q in milestones:
            counts.append(sum(ok[g-h:g+h]))
            if len(counts)==1:
                left=[d for d in range(1,h+1) if ok[g-d]][55]
                right=[d for d in range(h) if ok[g+d]][55]
    # Condition on the first prime on the right. Demand an empty left prefix
    # and an empty left interval at distances strictly smaller than g-d.
    none=[1.]
    for d in range(1,g):
        none.append(none[-1]*(1-(p if d<=h else o)*ok[g-d]))
    remaining,score=1.,0.
    for d in range(g):
        chance=(p if d<h else o)*ok[g+d]
        if d>right:score+=remaining*chance*none[max(left,g-d-1)]
        remaining*=1-chance
    return counts,(score+remaining*none[left])*1.e13
def validate(exe):
    print('row class m depth16 depth32 depth65 depth196 score_x1e13')
    for i in (1,31):
        a,b,c,d=limits[i]
        raw,_=scan(exe,i,'dump')
        seen=set()
        for line in raw.splitlines():
            m,u,v,w,z,s=line.split()
            m,u,v,w,z=map(int,[m,u,v,w,z])
            if v>b or w>c:continue
            assert u<=a
            kind='low' if z<=d-5 else 'high' if z>d+5 else ('kept' if z<=d else 'added') if float(s)>=3.15 else ('lost' if z<=d else 'out')
            if kind in seen:continue
            counts,x=direct(i,m)
            assert counts==[u,v,w,z]
            assert abs(x-float(s))<1.e-10*x
            print(i,kind,m,*counts,f'{x:.10g}')
            seen.add(kind)
        assert seen=={'kept','out','low','high','lost','added'}
if __name__=='__main__':validate(Path(sys.argv[1]) if len(sys.argv)>1 else here/'build/border')
