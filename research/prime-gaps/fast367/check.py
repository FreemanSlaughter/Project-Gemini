"""Compare every decision on the timing and archived blocks and replay the certified gaps directly."""
from common import START,BATCH,BLOCKS,options,settings,run,table,HERE
from hashlib import sha256
from collections import Counter
import csv
import sys
from math import prod

def small_primes(limit=196607):
    p=bytearray([1])*(limit+1)
    for q in range(2,444):
        if p[q]:p[q*q::q]=bytes(len(range(q*q,limit+1,q)))
    return [q for q in range(2,limit+1) if p[q]]

def direct(root,row,primes,limits):
    i=int(row['run'][1:])
    m=int(row['multiplier'])
    src=(root/'sprint9/cover/custom.13800.367').read_text().splitlines()[i-1]
    residues=list(map(int,src.split()[1:]))
    qs=[q for q in primes if q<=367]
    wheel=prod(qs)
    b=-sum((wheel//q)*pow(wheel//q,-1,q)*r for q,r in zip(qs,residues,strict=True))%wheel
    origin=b+m*wheel
    good=bytearray([1])*13800
    prev=0
    for depth,cap in zip((16384,32768,65536,196607),limits,strict=True):
        for q in primes:
            if q>depth:break
            if q<=prev:continue
            offset=(-origin)%q
            good[offset::q]=bytes(len(range(offset,len(good),q)))
        assert sum(good)<=cap
        if depth==16384:
            coarse=good[:]
            assert sum(good)==int(row['survivors'])
        prev=depth
    indices=[iter(x for x in range(6899,-1,-1) if coarse[x]),iter(x for x in range(6900,13800) if coarse[x])]
    found=[None,None]
    want=[]
    side=0
    while None in found:
        if found[side] is not None:side^=1
        k=next(indices[side])
        if good[k]:
            y=origin+k
            ok=int(pow(2,y-1,y)==1)
            if ok:
                assert len(want)>=112
                found[side]=y
            want.append(f'screen {m} {k} {ok}')
        else:
            want.append(f'skip {m} {k}')
        side^=1
    assert found==list(map(int,(row['first_prime'],row['second_prime'])))
    return want

def compare(a,limits,i,first,blocks,row=None):
    raw,log,v=run(a,'trace-compact',i,first,blocks,limits)
    jobs=['trace-paired']
    if row is not None:jobs.append('trace-gmp')
    for exe in jobs:
        other,stats,_=run(a,exe,i,first,blocks,limits)
        assert other==raw and stats==log
    events=raw.splitlines()
    counts=Counter(l.split(' ',1)[0] for l in events)
    assert [counts[k] for k in ['chosen','screen','skip']]==[int(v[n]) for n in (2,4,12)]
    chosen=[int(l.split()[1]) for l in events if l.startswith('chosen ')]
    assert chosen==sorted(set(chosen)) and first<=chosen[0]<=chosen[-1]<first+blocks*BATCH
    peak=max(Counter(((m-first)//BATCH+15)//16 for m in chosen).values())
    direct_count=0
    if row is not None:
        m=row['multiplier']
        positions=[l for l in events if l.startswith((f'screen {m} ',f'skip {m} '))]
        assert positions==direct(a.root,row,primes,limits)
        direct_count=len(positions)
        assert any(l.split()[2:4]==[row['first_prime'],row['second_prime']] for l in events if len(l.split())==8)
    return ['timing' if row is None else 'archive',i,first,blocks*BATCH,v[2],v[4],v[12],peak,direct_count,sha256(raw.encode()).hexdigest()]

if __name__=='__main__':
    a=options()
    primes=small_primes()
    cuts=settings(a)
    writer=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    writer('sample row first windows selected tests skipped peak_jobs direct_events sha256'.split())
    for row in table(a.root/'sprint9/results.tsv'):
        i=int(row['run'][1:])
        first=1+(int(row['multiplier'])-1)//BATCH*BATCH
        assert first+BATCH<=START or START+BLOCKS*BATCH<=first
        writer(compare(a,cuts[i],i,first,1,row))
        sys.stdout.flush()
    for i,limits in cuts.items():
        writer(compare(a,limits,i,START,BLOCKS))
        sys.stdout.flush()
