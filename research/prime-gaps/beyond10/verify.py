"""Check row highs, create certificates and prove each distinct arm winner."""
import argparse
from collections import Counter,defaultdict
import csv
from decimal import Decimal as D
from pathlib import Path
import subprocess
import sys
from design import here,primes,wheel,bounds,N,blocks
from pilot import cuts,original,run
from summarize import read

def center(q,i):
    line=(here/'cover'/f'custom.{N}.{q}').read_text().splitlines()[i-1]
    # Independently accumulate the Chinese remainder solution.
    a,b=1,0
    for p,r in zip(wheel(q),map(int,line.split()[1:]),strict=True):
        b+=a*((-b-r)*pow(a,-1,p)%p)
        a*=p
    return a,b

def check_counts(origin,x,y):
    alive=bytearray([1])*N
    counts=[]
    j=0
    for bound in (16384,32768,65536,196607):
        while j<len(primes) and primes[j]<=bound:
            p=primes[j]
            offset=(-origin)%p
            alive[offset::p]=bytes(len(range(offset,N,p)))
            j+=1
        if not counts:
            for side in (range(7599,-1,-1),range(7600,N)):
                prefix=[k for k in side if alive[k]][:56]
                assert len(prefix)==56 and all(x<k<y and pow(2,origin+k-1,origin+k)!=1 for k in prefix)
        counts.append(sum(alive))
    return tuple(counts)

def check(args):
    root=args.root.resolve()
    sys.path.insert(0,str(root/'pursuit'))
    from review import catalogue,expand,cutoff
    listing=catalogue()
    for name in ('pursuit','aim','early359','expansion','frontier','cascade','staged9','sprint9'):
        for r in read(root/name/'results.tsv'):
            g=int(r['gap'])
            if int(r['first_prime'])<expand(listing[g]):listing[g]=r['first_prime']
    base={(int(r['wheel']),int(r['row'])):cuts(r) for r in read(here/'rows.tsv')}
    info={}
    keep=defaultdict(set)
    results={}
    logs=[]
    for rec in read(here/'pilot.tsv'):
        q,i=int(rec['wheel']),int(rec['row'])
        arm=rec['policy']
        limits=base[q,i] if arm=='retuned' else original(base[q,i])
        a,b=center(q,i)
        rows=[]
        for line in (here/'logs'/f'{q}-{i}-{arm}.txt').read_text().splitlines():
            v,*values=line.split()
            g,p,u,k,m,x,y=map(int,values)
            merit=D(g)/D(p).ln()
            assert abs(D(v)-merit)<D('1e-9') and k==i and 1<=m<=blocks(q)*16384
            assert u-p==g==y-x>0 and x<N//2<=y and p==a*m+b+x
            rows.append((merit,m,g,p,x,y))
        assert all(y[0]>x[0] or y[0]>24 for x,y in zip(rows,rows[1:]))
        if not rows:
            assert int(rec['gap'])==0
            continue
        best=max(rows)
        assert tuple(int(rec[k]) for k in ('multiplier','gap','left','right'))==(best[1],best[2],best[4],best[5])
        assert abs(D(rec['merit'])-best[0])<D('1e-9')
        for merit,m,g,p,x,y in rows:
            old=expand(listing[g])
            if merit<best[0] and merit<24 and p>=old:continue
            key=q,i,m
            if key not in info:
                counts=check_counts(a*m+b,x,y)
                info[key]=merit,g,p,old,x,y,counts
                if args.gapcheck:
                    subprocess.run([args.gapcheck,str(p),str(g)],check=True,stdout=subprocess.DEVNULL)
            assert info[key][:6]==(merit,g,p,old,x,y)
            assert all(c<=w for c,w in zip(info[key][6],limits,strict=True))
            keep[key].add(arm)
            if (q,arm) not in results or merit>results[q,arm][0]:
                results[q,arm]=(merit,key)
    assert len(results)==12 and len({v[2] for v in info.values()})==len(info)
    winners={k for v,k in results.values()}|{k for k,(v,g,p,old,*_) in info.items() if v>24 or p<old}
    if args.generate:(here/'proofs').mkdir(exist_ok=True)
    verified=set()
    write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    write('wheel row multiplier policy gap merit prior target depth16 depth32 depth65 depth196 first_prime second_prime divisors witnesses'.split())
    for key in sorted(winners,key=lambda k:-info[k][0]):
        q,i,m=key
        v,g,p,old,x,y,counts=info[key]
        path=here/'proofs'/f'{q}-{i}-{m}'
        w=path.with_suffix('.tsv')
        cert=path.with_suffix('.json')
        if args.generate:
            if not w.exists():subprocess.run([args.gapcheck or root/'verify/gapcheck',str(p),str(g),w],check=True,stdout=subprocess.DEVNULL)
            if not cert.exists():subprocess.run([sys.executable,root/'verify/certify.py',str(p),str(g),cert],check=True,stdout=subprocess.DEVNULL)
        with w.open() as f:
            assert f.readline().split()==['gap-v1',str(p),str(g)]
            kinds=Counter(r.split()[1] for r in f)
        subprocess.run([sys.executable,root/'verify/replay.py',w,cert],check=True,stdout=subprocess.DEVNULL)
        arms=[a for (t,a),(_,k) in results.items() if k==key]
        if args.ref:
            first=1+(m-1)//16384*16384
            for arm in arms:
                lim=base[q,i] if arm=='retuned' else original(base[q,i])
                log,raw=run(args.ref,here,q,i,'cascade',lim,first,1)
                assert any(list(map(int,line.split()[1:]))==[g,p,p+g,i,m,x,y] for line in raw.splitlines())
                if args.exe:
                    lg,out=run(args.exe,here,q,i,'cascade',lim,first,1)
                    assert out==raw and lg[:8]+lg[9:]==log[:8]+log[9:]
                verified.add((q,arm))
        write([q,i,m,'+'.join(sorted(keep[key])),g,f'{v:.12f}',f'{D(g)/D(old).ln():.12f}',cutoff(p)[0],
               *counts,p,p+g,kinds['D'],kinds['M']])
        sys.stdout.flush()
    if args.ref:assert verified==set(results)
    print('Distinct retained pairs',len(info),'proved',len(winners),'above merit 24',sum(t[0]>24 for t in info.values()),
          'improved listed starts',sum(t[2]<t[3] for t in info.values()),file=sys.stderr)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=Path,default=here.parent)
    p.add_argument('--gapcheck',type=Path,help='GMP check every retained pair, including non-winners')
    p.add_argument('--generate',action='store_true')
    p.add_argument('--ref',type=Path,help='Repeat each winning block with ordinary marks and GMP')
    p.add_argument('--exe',type=Path,help='Compare the vectorized block output and counters to --ref')
    check(p.parse_args())
