"""Paired timings with three methods, reversing execution order after the first pass."""
import csv
from common import HERE,WINDOWS,dump,execute,load_rows,options
import numpy as np
from itertools import permutations
FIRST=31457281
TEST=tuple(range(9,21))
METHODS=('normal','compact','retuned')

def new_rows():
    with (HERE/'limits.tsv').open() as f:
        return {int(r['row']):[int(r[k]) for k in ('coarse','c32','c65','c196')]
                for r in csv.DictReader(f,delimiter='\t')}

def orders(i):
    first=list(permutations(METHODS))[(i-TEST[0])%6]
    return first,first[::-1]

def accepted(data,limits):
    z=data
    sizes=[]
    for j,c in enumerate(limits,1):
        z=z[z[:,j]<=c]
        sizes.append(len(z))
    return z,sizes

def measure(a):
    old=load_rows(a.root)
    new=new_rows()
    with (a.out/'pilot.tsv').open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        w('row first windows pass order method c16 c32 c65 c196 entered pass32 pass65 selected new stopped tests skipped expected cpu_s merit gap m'.split())
        for i in TEST:
            prev=old[i][1:]
            baseline={}
            data=dump(a.root,a.compact,i,FIRST,max(prev[0],new[i][0]))
            ref,_=accepted(data,prev)
            for j,methods in enumerate(orders(i),1):
                for t,label in enumerate(methods,1):
                    exe=a.normal if label=='normal' else a.compact
                    limits=new[i] if label=='retuned' else prev
                    out,log=execute(a.root,exe,i,FIRST,'cascade',limits)
                    keep,sizes=accepted(data,limits)
                    assert sizes==[int(log[k]) for k in [14,16,18,2]]
                    # Require byte-identical pair streams and all non-timing counters.
                    result=(out,log[:8]+log[9:])
                    key=tuple(limits)
                    assert baseline.setdefault(key,result)==result
                    new_count=int(np.sum(~np.isin(keep[:,0],ref[:,0])))
                    best=max(((float(r[0]),int(r[1]),int(r[5])) for r in map(str.split,out.splitlines())),default=(0.,0,0))
                    assert not best[2] or best[2] in keep[:,0]
                    w([i,FIRST,WINDOWS,j,t,label,*limits,*sizes,new_count,log[10],log[4],log[12],
                       f'{keep[:,5].sum()*1.e-13:.12g}',log[8][:-1],*best])
                    f.flush()

if __name__=='__main__':measure(options())
