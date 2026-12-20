"""Check all row highs, catalog comparisons, arm leaders and optional GMP replays."""
from decimal import Decimal as D,getcontext
from pathlib import Path
from math import log
import argparse,sys,math,subprocess
from design import HERE,P,PS,FIRST,END,LIMITS,N,crt
from pilot import execute
from summary import load,ARMS
getcontext().prec=60
H=N//2
last={max(q for q in P if q<=d) for d in LIMITS}
def reconstruct(rs):
    a,b=1,0
    for q,r in zip(PS,rs,strict=True):
        if r<0:continue
        b+=((-b-r)*pow(a,-1,q)%q)*a
        a*=q
    assert (a,b)==crt(rs)
    return a,b

def direct(start,level,fixed):
    # Scalar sieve of actual integers inside the window, and only fixed primes
    # outside. Integrate over possible nearest left primes.
    g=1+int(42.540184521013998*level)
    ok=bytearray([1])*(2*g)
    p=u=1/level
    counts=[]
    for q in P:
        p/=1-1/q
        if q in fixed:
            u/=1-1/q
            i,j=(g-start-H)%q,2*g
        else:
            i,j=g-H+(-start)%q,g+H
        ok[i:j:q]=bytes(len(range(i,j,q)))
        if q in last:
            counts.append(sum(ok[g-H:g+H]))
            if len(counts)==1:
                left=[d for d in range(1,H+1) if ok[g-d]][55]
                right=[d for d in range(H) if ok[g+d]][55]
    empty=[1.]
    for d in range(g):empty.append(empty[-1]*(1-(p if d<H else u)*ok[g+d]))
    remaining,score=1.,0.
    for d in range(1,g):
        v=(p if d<=H else u)*ok[g-d]
        if d>left:score+=remaining*v*empty[max(right+1,g-d)]
        remaining*=1-v
    return counts,(score+remaining*empty[right+1])*1.e13,left,right

def cross(row,first,lo,measures,args):
    assert args.fast and args.ref
    fast,v=execute(args.fast,HERE,row,'cascade',first,1)
    slow,w=execute(args.ref,HERE,row,'cascade',first,1)
    assert fast==slow and v[:8]+v[9:]==w[:8]+w[9:]
    assert any(int(r.split()[2])==lo for r in fast.splitlines())
    dump,_=execute(args.fast,HERE,row,'dump',first,1)
    at=next(r.split() for r in dump.splitlines() if int(r.split()[0])==int(row['best_m']))
    counts,value,_,_=measures
    assert counts==list(map(int,at[1:5]))
    assert math.isclose(float(at[5]),value,rel_tol=1e-10)
    print(row['arm'],row['row'],first,v[2],v[4],v[12],*counts,f'{value:.10g}')

def main(args):
    root=args.root.resolve()
    sys.path.insert(0,str(root/'pursuit'))
    from review import expand,cutoff,catalogue
    prior=catalogue()
    groups=load()
    patterns=(HERE/'patterns.txt').read_text().splitlines()
    hits=[]
    for group in groups:
        for arm in ARMS:
            r=group[arm]
            i=int(r['row'])
            n,*rs=map(int,patterns[i-1].split())
            a,b=reconstruct(rs)
            assert n==int(r['count'])
            lines=(HERE/'logs'/f'{i}.txt').read_text().splitlines()
            best=max(lines,key=lambda x:D(x.split()[0]))
            val,g,x,y,j,m,xoff,yoff=best.split()
            g,x,y,j,m,xoff,yoff=map(int,(g,x,y,j,m,xoff,yoff))
            assert j==i and FIRST<=m<=END and xoff<H<=yoff and xoff<yoff
            assert g==y-x==yoff-xoff and x==a*m+b+xoff
            assert [m,g,xoff,yoff]==[int(r[k]) for k in ('best_m','gap','left','right')]
            merit=D(g)/D(x).ln()
            assert abs(merit-D(r['merit']))<D('1e-9') and abs(merit-D(val))<D('1e-9')
            old=expand(prior[g])
            previous=D(g)/D(old).ln()
            assert x>=old
            first=FIRST+16384*((m-FIRST)//16384)
            measures=direct(a*m+b,log(b+(first+8192)*a),{q for q,c in zip(PS,rs,strict=True) if c>=0})
            sizes,_,left,right=measures
            assert all(c<=int(r[k]) for c,k in zip(sizes,['max16','max32','max65','max196'],strict=True))
            assert xoff<H-left and yoff>H+right
            if args.gapcheck:subprocess.run([args.gapcheck,str(x),str(g)],stdout=subprocess.DEVNULL,check=True)
            hits.append((merit,i,m,g,x,y,previous,r,measures,first))
    assert len({h[4] for h in hits})==len(hits)==60
    above={(h[1],h[2]) for h in hits if h[0]>24}
    printed={(int(line.split()[4]),int(line.split()[5])) for path in (HERE/'logs').glob('*.txt') for line in path.read_text().splitlines() if D(line.split()[0])>24}
    assert printed==above and all(m==max(t[0] for t in hits if t[7]['arm']==r['arm']) for m,_,_,_,_,_,_,r,*_ in hits if m>24)
    if args.fast:
        print('arm row first_m selected screens skipped count16 count32 count65 count196 unit_score_e-13')
    else:
        print('row_highs',len(hits),'best_merit_minus_listed',f'{max(h[0]-h[6] for h in hits):.12f}')
        print('arm row m gap merit prior target lower_prime')
    for k in ARMS:
        merit,i,m,g,lo,hi,prev,row,measures,first=max(h for h in hits if h[7]['arm']==k)
        if args.fast:cross(row,first,lo,measures,args);continue
        path=HERE/f'{k}.tsv'
        cert=HERE/f'{k}.json'
        if args.generate:
            assert args.gapcheck
            subprocess.run([args.gapcheck,str(lo),str(g),path],stdout=subprocess.DEVNULL,check=True)
            subprocess.run([sys.executable,root/'verify/certify.py',str(lo),str(g),cert],stdout=subprocess.DEVNULL,check=True)
        assert path.read_text().splitlines()[0].split()==['gap-v1',str(lo),str(g)]
        subprocess.run([sys.executable,root/'verify/replay.py',path,cert],stdout=subprocess.DEVNULL,check=True)
        print(k,i,m,g,f'{merit:.15f}',f'{prev:.12f}',cutoff(lo)[0],lo)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=Path,default=HERE.parent)
    p.add_argument('--fast',type=Path)
    p.add_argument('--ref',type=Path)
    p.add_argument('--gapcheck',type=Path)
    p.add_argument('--generate',action='store_true')
    main(p.parse_args())
