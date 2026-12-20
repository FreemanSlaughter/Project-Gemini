"""Check ordinary modular sieving and nearest-prime integration on four decision classes."""
from math import isqrt,log
import sys
from replay import parse,groups,dump

bounds=(16384,32768,65536,196607,262143)
sieve=bytearray([1])*(bounds[-1]+1)
for q in range(2,isqrt(bounds[-1])+1):
    if sieve[q]:
        sieve[q*q::q]=bytes(len(range(q*q,len(sieve),q)))
primes=[q for q in range(2,len(sieve)) if sieve[q]]
milestones={max(q for q in primes if q<=b) for b in bounds}

def direct(wheel,n,x,L):
    # Fixed wheel outside the window, with all five sieves inside.
    goal=1+int(42.540184521013998*L)
    h=n//2
    low=x+h-goal
    ok=bytearray([1])*(2*goal)
    p=1/L
    counts=[]
    for q in primes:
        p/=1-1/q
        if q<=wheel:
            outside=p
            lo,hi=(-low)%q,2*goal
        else:
            lo,hi=goal-h+(-x)%q,goal+h
        if lo<hi:ok[lo:hi:q]=bytes(len(range(lo,hi,q)))
        if q in milestones:
            counts.append(sum(ok[goal-h:goal+h]))
            if len(counts)==1:
                left=[d for d in range(1,h+1) if ok[goal-d]][55]
                right=[d for d in range(h) if ok[goal+d]][55]
    # Integrate the nearest left endpoint against empty right prefixes.
    empty=[1.]
    for d in range(goal):
        empty.append(empty[-1]*(1-ok[goal+d]*(p if d<h else outside)))
    remaining,score=1.,0.
    for d in range(1,goal):
        v=ok[goal-d]*(p if d<=h else outside)
        if d>left:
            score+=remaining*v*empty[max(right+1,goal-d)]
        remaining*=1-v
    return counts,score+remaining*empty[right+1]

def main():
    opt=parse()
    sys.path.insert(0,str(opt.root/'pursuit'))
    from review import cover
    print('wheel row class multiplier c16 c32 c65 c196 c262 relative_error')
    for group in groups():
        wheel,n,i,first,limits=group
        if i not in [1,8]:continue
        A,B=cover(wheel,n,i,opt.campaign)
        L=log(A*(first+8*16384)+B)
        data=dump(opt,group)
        d=limits[-1]
        new=(440*d+225)//450
        probes={}
        for m,(*_,r,q,s) in data.items():
            kind=('direct' if r<=d-2 else 'both' if r<=d and q<=new else
                  'base' if r<=d else 'edge' if q<=new else None)
            if kind:probes.setdefault(kind,m)
        assert len(probes)==4
        for kind,m in sorted(probes.items()):
            counts,score=direct(wheel,n,A*m+B,L)
            *expected,s=data[m]
            err=abs(score/s-1)
            assert counts==expected and err<1.e-10
            print(wheel,i,kind,m,*counts,f'{err:.2g}',flush=True)
if __name__=='__main__':main()
