"""Check the reproduced ledger, all joins and every gap certificate, optionally regenerate proofs."""
from pathlib import Path
from collections import Counter
import sys,os,csv,json,argparse
from search import HERE,BASE,UNIT,jobs
ROOT=Path(os.environ.get('GAP_ROOT',HERE.parent))
sys.path[:0]=[str(ROOT/'frontier11'),str(ROOT/'check11')]
from audit import prime,check_pair
from gap import check,create

def prev(n):
    while not prime(n):n-=1
    return n

def follow(n):
    while not prime(n):n+=1
    return n

def rows(path):
    with path.open() as f:return list(csv.DictReader(f,delimiter='\t'))

def full():
    first=BASE
    right=prev(first)
    local=[]
    count=0
    special=[]
    for line in (HERE/'full.txt').read_text().splitlines():
        kind,*vals=line.split()
        if kind=='interval':
            lo,hi,n,p,q,g,x=map(int,vals)
            assert hi>lo==first and n>10**7 and p==follow(lo) and q==prev(hi-1)
            assert right<=p and p-right<=900
            check_pair(right,p-right)
            assert p<=x<x+g<=q and g>=240
            check_pair(x,g)
            first=hi
            right=q
            count+=n
            local.append((p,q,g,x))
        else:
            assert kind=='gap'
            x,g=map(int,vals)
            assert g>=900 and lo<=x<x+g<hi
            check_pair(x,g)
            special.append((x,g))
    assert first==BASE+UNIT+320 and len(local)==8
    assert sorted((x,g) for p,q,g,x in local if g>=900)==sorted(special)
    assert tuple(special[0])==(147000000088207212871,906)
    assert check(json.loads((HERE/'full.json').read_text()))==(special[0][0],sum(special[0]))
    assert check(json.loads((HERE/'boundary.json').read_text()))==(prev(BASE),follow(BASE))
    crossed=0
    for (p,q,g,x),entry in zip(local,(HERE/'overlap.txt').read_text().splitlines(),strict=True):
        a,b,num,hit,size,links,t,tests,u,gaps,v=entry.split()
        assert [int(k) for k in (a,b,size,hit)]==[p,q,g,x] and int(num)==int(v)>0
        assert (links,tests,gaps)==('links','tests','gaps') and int(t)>0 and int(u)>0
        crossed+=int(num)
    count-=sum(prime(x) for x in range(BASE+UNIT,first))
    print('Full sieve, trimmed width and prime count',UNIT,count)
    print('Eight independently matched local maxima, overlapping gaps above 700',crossed)
    print('Boundary gap',prev(BASE),follow(BASE),follow(BASE)-prev(BASE))
    return special

def proofs(work,partial):
    logs=sorted(work.glob('??-?.txt'))
    out=HERE/'proofs'
    out.mkdir(exist_ok=True)
    hits=[]
    for log in logs:
        lines=log.read_text().splitlines()
        if partial and (not lines or not lines[-1].startswith('DONE ')):continue
        assert lines[0].startswith('CHAIN ') and lines[-1].startswith('DONE ')
        for line in lines[1:-1]:
            t,g,p,q=line.split()
            g,p,q=map(int,(g,p,q))
            assert t=='GAP' and q-p==g
            dest=out/f'{p}.json'
            if not dest.exists():
                data=create(p,g)
                assert check(data)==(p,q)
                dest.write_text(json.dumps(data,separators=(',',':'))+'\n')
            hits.append((log.stem,p,q,g))
    with (HERE/'gaps.tsv').open('w') as f:
        emit=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        emit('id first last gap'.split())
        emit(['full',147000000088207212871,147000000088207213777,906])
        for hit in hits:emit(hit)
    print('Recorded sparse gaps',len(hits),'largest',max((g,p) for _,p,q,g in hits) if hits else '-')

def summary():
    events=rows(HERE/'gaps.tsv')
    groups=Counter(e['id'] for e in events)
    printed=full()
    assert [(int(e['first']),int(e['gap'])) for e in events if e['id']=='full']==printed
    needed={}
    for e in events:
        tag=e['id']
        p,q,g=map(int,(e['first'],e['last'],e['gap']))
        assert q-p==g and g>900
        check_pair(p,g)
        if tag=='full':continue
        path=HERE/'proofs'/f'{p}.json'
        assert check(json.loads(path.read_text()))==(p,q)
        assert p not in needed
        needed[p]=path
    assert set((HERE/'proofs').glob('*.json'))==set(needed.values())
    k0=BASE+UNIT
    low_prime=prev(k0)
    last_prime=follow(k0)
    coverage=Counter()
    total=Counter()
    for plan,log,replay in zip(jobs(),rows(HERE/'scans.tsv'),rows(HERE/'replay.tsv'),strict=True):
        tag,lo,hi,bound=plan
        assert lo==k0 and tag==log['id']==replay['id']
        assert tuple(map(int,(log['low'],log['high'],log['threshold'])))==(lo,hi,bound)
        assert all(replay[x]==log[x] for x in ('low','high','threshold','first','last','links','excess','bytes','sha256'))
        assert len(log['sha256'])==64 and int(log['sha256'],16)>0
        assert int(log['links'])<=int(log['bytes'])<=3*int(log['links'])
        p,q=int(log['first']),int(log['last'])
        assert p==low_prime<=lo<hi<=q==follow(hi)
        assert p<last_prime and prime(p) and prime(last_prime)
        assert int(log['excess'])==groups[tag]
        local=[r for r in events if r['id']==tag]
        assert all(p<=int(e['first'])<int(e['last'])<=q and int(e['gap'])>bound for e in local)
        count=int(log['links'])
        # All sampled right endpoints plus the final anchor and any above-cutoff positions.
        shift=int(log['sha256'][:16],16)%512
        expected=(count+511-shift)//512
        assert expected<=int(replay['examined'])<=expected+groups[tag]+1
        total.update(links=int(log['links']),screens=int(log['screens']),bytes=int(log['bytes']),
                     examined=int(replay['examined']),excess=groups[tag])
        low_prime,last_prime=prev(hi),q
        k0=hi
        coverage[bound]+=hi-lo
    assert sum(groups.values())==total['excess']+len(printed)
    assert k0==BASE+40*UNIT and coverage=={900:19*UNIT,1854:20*UNIT}
    assert all(int(x['gap'])<=1854 for x in events), 'Record candidate needs manual review'
    print('Sparse range',BASE+UNIT,k0)
    print('Sparse widths by threshold',sorted(coverage.items()))
    print('Sparse links, screens, chain bytes, sampled endpoints, excess gaps',*(total[k] for k in ['links','screens','bytes','examined','excess']))
    best=max(int(e['gap']) for e in events)
    for e in events:
        if int(e['gap'])==best:print('Largest gap in first two trillion',e['first'],e['last'],best)
    print('No gap exceeding 1854 between',prev(BASE),'and',last_prime)
    print('Total width',k0-BASE)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run the checks with assertions enabled')
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--generate',type=Path)
    cli.add_argument('--partial',action='store_true')
    cli.add_argument('--full-only',action='store_true')
    a=cli.parse_args()
    if a.generate:proofs(a.generate,a.partial)
    elif a.full_only:full()
    else:summary()
