"""Greedy nested replacements and disjointness audit."""
import argparse,math,sys,csv
from common import (N,HALF,FIRST,LAST,K,TARGET,PS,PRIMES,M,ARMS,LEVELS,HERE,rows,covers,crt,project,distance,prior,reference)
from pathlib import Path
from functools import lru_cache

@lru_cache(None)
def setup(drop):
    fixed=[p for p in PS if p not in drop]
    a=math.prod(fixed)
    ln=math.log(a*((FIRST+LAST+1)/2))
    prob=math.prod(p/(p-1) for p in fixed)/ln
    goal=int(TARGET*ln)+1
    v=[math.prod(1-1/q for q in PRIMES if (q>419 or q in drop) and q<=bound) for bound in LEVELS]
    k=round(K/v[0])
    return goal,v,k,prob,[(1-prob)**i for i in range(2*goal+1)]

def positions(rs,drop,skip=0):
    g=setup(drop)[0]
    ok=bytearray([1])*(2*g)
    for q,r in rs.items():
        if q in drop or q==skip:continue
        j=(g-HALF+r)%q
        ok[j::q]=bytes(len(range(j,len(ok),q)))
    left=[g-i for i in range(g-1,-1,-1) if ok[i]]
    right=[i-g for i in range(g,2*g) if ok[i]]
    n=sum(ok[g-HALF:g+HALF])
    return left,right,n

def mass(x,y,drop):
    g,_,k,p,f=setup(drop)
    assert min(len(x),len(y))>k
    j=len(y)
    val=f[len(x)+k]
    for i in range(k,len(x)):
        while j>k and x[i]+y[j-1]>=g:j-=1
        val+=p*f[i+j]
    return val

def design(root,dest):
    dest.mkdir(parents=True,exist_ok=True)
    previous=prior(root)
    base=(root/'covers8/cover/custom.15200.401').read_text().splitlines()
    origins=rows(root/'covers8','rows.tsv')
    assert len(base)==len(origins)==20
    with (dest/'patterns.txt').open('w') as fp,(dest/'rows.tsv').open('w') as table:
        write=csv.writer(table,delimiter='\t',lineterminator='\n').writerow
        write('row parent arm origin new293 omit1 omit2 offsets score cap16 cap32 cap65 cap196'.split())
        row=0
        for i,(data,origin) in enumerate(zip(base,origins,strict=True),1):
            anchor=int(origin['origin'])
            rs=dict(zip(PS[:-2],map(int,data.split()[1:]),strict=True))
            assert rs[293]==anchor%293
            rs[409]=anchor%409
            rs[419]=anchor%419
            d0=(409,419)
            left,right,_=positions(rs,d0,293)
            def change(a):
                return mass([x for x in left if (HALF-x)%293!=a],[y for y in right if (HALF+y)%293!=a],d0)
            ranked=sorted((a for a in range(293) if a!=anchor%293),key=change,reverse=True)
            for a in ranked:
                rs[293]=a
                b=project(rs)
                if min(distance(b,t) for t in previous)>10**6:break
            else:raise ValueError('No fresh 293 residue')
            previous.add(b)
            def score(drop):
                x,y,_=positions(rs,drop)
                return mass(x,y,drop)
            choices=[p for p in PS if 373<=p<=401]
            q=max(choices,key=lambda p:score((p,419)))
            p=max((p for p in choices if p!=q),key=lambda p:score(tuple(sorted((p,q)))))
            for drop,arm in zip([d0,(q,419),tuple(sorted((p,q)))],ARMS,strict=True):
                row+=1
                x,y,n=positions(rs,drop)
                score0=mass(x,y,drop)
                caps=[round(t+n*v-1050*v0) for t,v,v0 in zip((633,587,547,488),setup(drop)[1],setup(d0)[1],strict=True)]
                print(n,*drop,*rs.values(),file=fp)
                write([row,i,arm,anchor,a,*drop,n,f'{score0:.12g}',*caps])

def audit(root,src):
    old=prior(root)
    seen=[]
    sep=[]
    intervals=[]
    data=rows(src,'rows.tsv')
    assert len(data)==60
    for i,((count,drop,rs),r) in enumerate(zip(covers(src),data,strict=True),1):
        assert i==int(r['row']) and int(r['parent'])==(i+2)//3
        arm=ARMS[(i-1)%3]
        assert arm==r['arm'] and drop==tuple(int(r[k]) for k in ('omit1','omit2'))
        fixed={q:a for q,a in rs.items() if q not in drop}
        a,b=crt(fixed)
        assert all((b+t)%q==0 and 0<=t<q for q,t in fixed.items())
        assert max(fixed)==int(arm) and len(fixed)==len(PS)-2
        assert count==int(r['offsets'])==sum(math.gcd(b+j,a)==1 for j in range(N))
        assert int(r['new293'])==rs[293]!=int(r['origin'])%293
        assert b%M==project(rs)
        low=a*FIRST+b
        high=a*(LAST+(8*16384 if arm!='419' else 0))+b+N-1
        assert (high+a+1).bit_length()<=569
        if arm=='401':
            sep.append(min(distance(b,z) for z in old.union(seen)))
            seen.append(b%M)
            first_drop=None
        else:
            assert b%M==seen[-1] and low>intervals[-1][1]
            if arm=='409':first_drop=drop[0]
            else:assert first_drop in drop
        intervals.append((low,high))
    assert min(sep)>10**6
    print('Rows, windows, maximum input bits',len(data),len(data)*(LAST-FIRST+1)+40*8*16384,max(x[1] for x in intervals).bit_length())
    print('Prior projected classes and minimum separation including reflections',len(old),min(sep))
    print('Minimum within-parent separation',min(lo-intervals[i-1][1] for i,(lo,hi) in enumerate(intervals) if i%3))
    print('Minimum and maximum target gaps',*(2*(int(TARGET*math.log(v)/2)+1) for v in (min(x[0] for x in intervals),max(x[1] for x in intervals))))

if __name__=='__main__':
    pa=argparse.ArgumentParser()
    pa.add_argument('--root',type=Path,default=HERE.parent)
    pa.add_argument('--output',type=Path,default=HERE)
    pa.add_argument('--generate',action='store_true')
    opt=pa.parse_args()
    if opt.generate:design(opt.root,opt.output)
    audit(opt.root,opt.output)
