"""Exact implications of the two Arb runs. No external packages needed."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
from hashlib import sha256
import json

def check(ok):
    if not ok: raise ValueError("invalid certificate")

def load(name):
    return json.loads(Path(__file__).with_name(name).read_text())

def make():
    walk=load("r22_walk.json")
    k=110070
    primes=bytearray([1])*(k+1)
    for p in range(2,isqrt(k)+1):
        if primes[p]:
            for i in range(p*p,k+1,p):primes[i]=0
    ps=[i for i in range(2,k+1) if primes[i]]
    a,b=walk['lo'],walk['hi']
    alive=bytearray([1])*(b-a+1)
    check(len(ps)==len(walk['residues'])==10460 and not walk['remove'])
    for p,r in zip(ps,walk['residues']):
        check(0<=r<p)
        for i in range((r-a)%p,len(alive),p):alive[i]=0
    X=[a+i for i,v in enumerate(alive) if v]
    check(len(X)==k and sha256("".join("%d\n"%v for v in X).encode()).hexdigest()==walk["tuple_sha256"])
    def count(d):
        i=total=0
        for y in X:
            while y-X[i]>d:i+=1
            total+=i
        check(max(X[-1]-X[300],X[-301]-X[0])<d)
        check(total==sum(y-x>d for x in X[:300] for y in X[-300:]))
        return total
    params=load("r23_beads.json")["rationals"]
    def value(key):return F(int(params[key]['num']),int(params[key]['den']))
    q,rho=value('q'),value('rho')
    check(q==F('11.42892269521') and rho==F(9457552011682609,2**55))
    check((k*value("numerator")/value("m2")+value("gain")-value("debit"))/value("norm")>q)
    trace,loss,den=map(F,['3.425208e-13','1e-51','0.000016151322120'])
    # (sqrt(trace)+sqrt(loss))^2 <= trace+3e-31 by separate upper bounds.
    pad=F('3e-31')
    check(trace<F('1e-6')**2 and loss<F('1e-25')**2 and 2*F('1e-6')*F('1e-25')+loss<pad)
    cost=F('2.12070e-8')
    check((trace+pad)/den<cost)
    d=1357336
    t,red=count(d),count(d-2)
    check((t,red)==(4239,4246))
    def gain(n):return rho*q-3-n*cost
    check(gain(t)>F('2.52236e-8') and gain(4240)>F('4.01665e-9') and gain(red)<gain(4241)<0)
    vals=dict(trace=trace,loss=loss,pad=pad,den=den,price=cost,q=q,rho=rho,
              span=d,pairs=t,margin=gain(t),budget=4240,budget_margin=gain(4240),
              red_count=4241,red_margin=gain(4241),red_span=d-2,red_pairs=red,red_span_margin=gain(red))
    return dict(tier="Arb + rational | preprint inputs",framework="Six-cell trial on X. q from r23_beads and raw trace from r23_fine_pair.",
                rationals={key:dict(num=v.numerator,den=v.denominator) for key,v in vals.items()})

if __name__=='__main__':
    check(make()==load('r23_cell.json'))
    print("4239 at 1357336 passes, 4240 passes, 4241 fails, 4246 at 1357334 fails")
