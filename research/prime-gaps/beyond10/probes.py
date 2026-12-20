"""Check all winning stage counts and independently integrate record chances."""
import argparse
import csv
from decimal import Decimal as D
from math import log,prod
from pathlib import Path
import sys
from design import wheel,primes,here,N
from pilot import run,cuts
from summarize import read
from verify import center

def integrate(q,origin,L):
    goal=1+int(42.540184521013998*L)
    h=N//2
    low=origin+h-goal
    alive=bytearray([1])*int(2*goal)
    milestones={max(p for p in primes if p<=depth) for depth in (16384,32768,65536,196607)}
    counts=[]
    for p in primes:
        if p<=q:
            start,stop=-low%p,2*goal
        else:
            start,stop=goal-h+(-origin)%p,goal+h
        alive[start:stop:p]=bytes(len(range(start,stop,p)))
        if p in milestones:
            counts.append(sum(alive[goal-h:goal+h]))
            if len(counts)==1:
                left=[d for d in range(1,h+1) if alive[goal-d]][55]
                right=[d for d in range(h) if alive[goal+d]][55]
    # Conditional probability of a prime at each unsieved position.
    inside=prod(p/(p-1) for p in primes)/L
    outside=prod(p/(p-1) for p in wheel(q))/L
    empty=[1.]
    for j in range(goal):
        empty.append(empty[-1]*(1-alive[goal+j]*(inside if j<h else outside)))
    pclear=1.
    chance=0.
    for d in range(1,goal):
        pp=alive[goal-d]*(inside if d<=h else outside)
        if d>left:chance+=pclear*pp*empty[max(right+1,goal-d)]
        pclear*=1-pp
    return counts,chance+pclear*empty[right+1]

def probes(exe):
    settings={(int(r['wheel']),int(r['row'])):cuts(r) for r in read(here/'rows.tsv')}
    winners={}
    for r in read(here/'pilot.tsv'):
        key=(int(r['wheel']),r['policy'])
        if key not in winners or D(r['merit'])>D(winners[key]['merit']):winners[key]=r
    assert len(winners)==12
    write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    write('wheel policy row m depth16 depth32 depth65 depth196 probability relative_error'.split())
    for (q,policy),r in sorted(winners.items()):
        i,m=int(r['row']),int(r['multiplier'])
        first=1+16384*((m-1)//16384)
        a,b=center(q,i)
        counts,value=integrate(q,a*m+b,log(a*(first+8192)+b))
        _,raw=run(exe,here,q,i,'dump',settings[q,i],first,1)
        trial=next(t for t in map(str.split,raw.splitlines()) if int(t[0])==m)
        assert counts==list(map(int,trial[1:5]))
        err=abs(value-float(trial[5])*1e-13)/value
        assert err<1e-10
        write([q,policy,i,m,*counts,f'{value:.12g}',f'{err:.5g}'])
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('exe',type=Path)
    probes(p.parse_args().exe)
