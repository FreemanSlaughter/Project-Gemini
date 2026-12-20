"""Compare complete job traces and reconstruct one central gap per wheel by direct sieving."""
import csv
from hashlib import sha256
from math import prod
import sys
from collections import Counter
from paired import BLOCKS,WINDOWS,HERE,options,rows,run,table

def primes(bound=196607):
    live=bytearray([1])*(bound+1)
    for q in range(2,444):
        if live[q]:live[q*q::q]=bytes(len(range(q*q,bound+1,q)))
    return [q for q in range(2,bound+1) if live[q]]

def direct(root,r,record,events):
    q,n=int(r['wheel']),int(r['width'])
    cover=root/f'accelerated10/cover/custom.{n}.{q}'
    pattern=cover.read_text().splitlines()[int(r['row'])-1]
    length,*residues=map(int,pattern.split())
    ps=primes()
    small=[p for p in ps if p<=q]
    a=prod(small)
    b=-sum(x*(a//p)*pow(a//p,-1,p) for x,p in zip(residues,small,strict=True))%a
    merit,gap,lo,hi,row,m,x,y=record.split()
    start=b+a*int(m)
    assert row==r['row'] and start+int(x)==int(lo) and start+int(y)==int(hi)
    assert int(hi)-int(lo)==int(gap)
    alive=bytearray([1])*n
    old=0
    for bound,key in [(q,None),(16384,'max16'),(32768,'max32'),(65536,'max65'),(196607,'max196')]:
        for p in ps:
            if p<=old:continue
            if p>bound:break
            u=-start%p
            alive[u::p]=bytes(len(range(u,n,p)))
        if key:assert sum(alive)<=int(r[key])
        else:assert sum(alive)==length
        if bound==16384:coarse=alive[:]
        old=bound
    cursor=[iter(i for i in range(n//2-1,-1,-1) if coarse[i]),
            iter(i for i in range(n//2,n) if coarse[i])]
    found=[None,None]
    side=0
    want=[]
    while None in found:
        if found[side] is not None:side^=1
        i=next(cursor[side])
        if alive[i]:
            v=start+i
            bit=int(pow(2,v-1,v)==1)
            if bit:
                assert len(want)>=112
                found[side]=v
            want.append(f'screen {m} {i} {bit}')
        else:want.append(f'skip {m} {i}')
        side^=1
    assert found==[int(lo),int(hi)]
    assert [l for l in events if l.startswith((f'screen {m} ',f'skip {m} '))]==want
    return len(want),length*sum(q<p<=16384 for p in ps)

def check(a,r,expected):
    out,log,fields=run(a,r,'trace-compact',BLOCKS)
    assert (out,log)==run(a,r,'trace-fused',BLOCKS)[:2]
    events=out.splitlines()
    totals=Counter(v.split()[0] for v in events)
    assert [totals[k] for k in ['chosen','screen','skip']]==[int(fields[i]) for i in (2,4,12)]
    selected=[int(v.split()[1]) for v in events if v.startswith('chosen ')]
    assert selected==sorted(set(selected))
    assert int(r['first'])<=selected[0]<=selected[-1]<int(r['first'])+WINDOWS
    pairs=[v for v in events if not v.startswith(('chosen ','screen ','skip '))]
    plain=''.join(v+'\n' for v in pairs)
    assert sha256((plain+'\0'+log).encode()).hexdigest()==expected['sha256']
    best=max(pairs,key=lambda v:float(v.split()[0]))
    assert best.split()[5]==expected['m']
    length,nphase=direct(a.root,r,best,events)
    return [r['wheel'],r['row'],WINDOWS,fields[2],fields[4],fields[12],nphase,expected['m'],length,sha256(out.encode()).hexdigest()]

if __name__=='__main__':
    a=options()
    reference={r['group']:r for r in table(HERE/'paired.tsv') if r['pass']==r['row']=='1'}
    write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    write('wheel row windows selected screens skipped phases checked_m direct_events sha256'.split())
    for r in rows(a.root):
        if int(r['row'])==1:
            write(check(a,r,reference[r['group']]))
            sys.stdout.flush()
