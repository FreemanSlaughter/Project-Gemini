"""Reconstruct all retained candidate windows, check witnesses and replay proof leaders."""
import argparse,csv,math,subprocess,sys
from decimal import Decimal as D
from pathlib import Path
from common import HERE,PRIMES,N,HALF,FIRST,LAST,K,STEP,ARMS,LEVELS,TARGET,rows,covers
from scan import run

ENDPOINTS={max(p for p in PRIMES if p<=bound) for bound in LEVELS}

def reconstruct(rs,drop):
    a,b=1,0
    for q,t in rs.items():
        if q in drop:continue
        b+=((-b-t)*pow(a,-1,q)%q)*a
        a*=q
    assert 0<=b<a
    return a,b

def direct(origin,drop):
    # Recount all four stages by ordinary modular division, independent of CRT wheel strikes.
    ok=bytearray([1])*N
    omitted=bytearray(N)
    counts=[]
    for p in PRIMES:
        j=-origin%p
        if p not in drop:ok[j::p]=bytes(len(range(j,N,p)))
        else:omitted[j::p]=bytes([1])*len(range(j,N,p))
        if p in ENDPOINTS:
            if not counts:
                extra=sum(ok[j] and omitted[j] for j in range(N))
                for j in range(N):
                    if omitted[j]:ok[j]=0
                coarse=ok.copy()
            counts.append(sum(ok))
    return coarse,ok,counts,extra

def score(origin,rs,drop,coarse,inner,ln):
    # Integrate over the nearest left prime and possible empty right intervals.
    g=1+int(TARGET*ln)
    p=math.prod(q/(q-1) for q in PRIMES)/ln
    outer=math.prod(q/(q-1) for q in rs if q not in drop)/ln
    lo=origin+HALF-g
    ok=bytearray([1])*(2*g)
    for q in rs:
        if q in drop:continue
        j=-lo%q
        ok[j::q]=bytes(len(range(j,len(ok),q)))
    ok[g-HALF:g+HALF]=inner
    left=[j for j in range(1,HALF+1) if coarse[HALF-j]][K-1]
    right=[j for j in range(HALF) if coarse[HALF+j]][K-1]
    empty=[1.]
    for j in range(g):
        empty.append(empty[-1]*(1-(p if j<HALF else outer)*ok[g+j]))
    hold=1.
    prob=0.
    for j in range(1,g):
        z=(p if j<=HALF else outer)*ok[g-j]
        if j>left:prob+=hold*z*empty[max(right+1,g-j)]
        hold*=1-z
    return (prob+hold*empty[right+1])*1.e13

def verify(args):
    root=args.root.resolve()
    sys.path.insert(0,str(root/'pursuit'))
    from review import catalogue,expand,cutoff
    prior=catalogue()
    checks=root/'verify'
    patterns=list(covers(HERE))
    design=rows(HERE,'rows.tsv')
    prefix='repeat-' if args.repeat else ''
    arms=ARMS[:2] if args.repeat else ARMS
    start,end=(LAST+1,LAST+8*STEP) if args.repeat else (FIRST,LAST)
    scans=rows(HERE,prefix+'scans.tsv')
    hits=rows(HERE,prefix+'hits.tsv')
    assert len(patterns)==len(design)==60 and len(scans)==len(arms)*20
    for s in scans:
        group=[r for r in hits if r['row']==s['row']]
        if not group:assert int(s['gap'])==0
        else:
            best=max(group,key=lambda r:D(r['merit']))
            assert all(s[k]==best[k] for k in ('m','gap','left','right','merit'))
    winners={a:max((r for r in hits if design[int(r['row'])-1]['arm']==a),key=lambda r:D(r['merit'])) for a in arms}
    print('row','arm','m','gap','merit','prior','target','count16','count32','count65','count196','omitted_strikes','proof',sep='\t')
    for r in sorted(hits,key=lambda r:(int(r['row']),int(r['m']))):
        i=int(r['row'])-1
        param=design[i]
        arm=param['arm']
        n,drop,rs=patterns[i]
        m,x,y,g=[int(r[k]) for k in ('m','left','right','gap')]
        assert start<=m<=end and y-x==g>0 and x<HALF<=y
        a,b=reconstruct(rs,drop)
        origin=a*m+b
        lo=origin+x
        merit=D(g)/D(lo).ln()
        old=expand(prior[g])
        assert abs(merit-D(r['merit']))<D('1e-9')
        assert lo>old
        needed=cutoff(lo)[0]
        assert needed>g
        coarse,inner,counts,extra=direct(origin,drop)
        assert all(c<=int(param[key]) for c,key in zip(counts,('cap16','cap32','cap65','cap196'),strict=True))
        assert sum(coarse[max(x+1,0):HALF])>=K and sum(coarse[HALF:min(y,N)])>=K
        for seq in (range(HALF-1,-1,-1),range(HALF,N)):
            prefix=[origin+j for j in seq if coarse[j]][:K]
            assert all(pow(2,v-1,v)!=1 for v in prefix)
        retain=r==winners[arm] or merit>=24
        name=f"w{i+1}-{m}"
        if args.gapcheck:
            certs=[HERE/(name+'.tsv')] if args.generate and retain else []
            subprocess.run([args.gapcheck,str(lo),str(g),*certs],check=True,stdout=subprocess.DEVNULL)
        if retain:
            w=HERE/(name+'.tsv')
            e=HERE/(name+'.json')
            if args.generate:
                subprocess.run([sys.executable,checks/'certify.py',str(lo),str(g),e],check=True,stdout=subprocess.DEVNULL)
            with w.open() as f:assert f.readline().split()==['gap-v1',str(lo),str(g)]
            subprocess.run([sys.executable,checks/'replay.py',w,e],check=True,stdout=subprocess.DEVNULL)
        print(i+1,arm,m,g,f'{merit:.12f}',f'{D(g)/D(old).ln():.12f}',needed,*counts,extra,name if retain else '-',sep='\t',flush=True)
        if args.exe:
            first=FIRST+STEP*((m-FIRST)//STEP)
            raw,v=run(args.exe.resolve(),HERE,param,'dump',first,1)
            d=next(line.split() for line in raw.splitlines() if int(line.split()[0])==m)
            assert counts==list(map(int,d[1:5]))
            ln=math.log(a*(first+STEP//2)+b)
            prob=score(origin,rs,drop,coarse,inner,ln)
            assert math.isclose(float(d[5]),prob,rel_tol=1e-10)
            if args.ref and retain:
                def block(exe):
                    text,log=run(exe.resolve(),HERE,param,'cascade',first,1)
                    assert any(int(l.split()[5])==m and int(l.split()[2])==lo for l in text.splitlines())
                    return text,log[:8]+log[9:]
                assert block(args.exe)==block(args.ref)
if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--root',type=Path,default=HERE.parent)
    cli.add_argument('--gapcheck',type=Path)
    cli.add_argument('--exe',type=Path,help='Check counts and projected scores on retained rows')
    cli.add_argument('--ref',type=Path,help='Together with --exe, compare GMP and accelerated leader blocks')
    cli.add_argument('--generate',action='store_true')
    cli.add_argument('--repeat',action='store_true')
    options=cli.parse_args()
    assert not options.generate or options.gapcheck
    assert not options.ref or options.exe
    verify(options)
