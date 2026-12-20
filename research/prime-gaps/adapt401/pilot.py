"""Time the frozen 401# policies in paired, counterbalanced order."""
from itertools import permutations
from fit import source,execute,dump,BLOCKS,WINDOWS,HERE,transfer,cli
import numpy as np
import csv
FIRST=32505857
METHODS=('base','transfer','pooled')
ROWS=tuple(range(9,21))

def design():
    with (HERE/'rows.tsv').open() as f:
        return {int(r['row']):[int(r[k]) for k in ('base','coarse','c32','c65','c196')]
                for r in csv.DictReader(f,delimiter='\t')}

def limits_for(c,alt):
    return dict(zip(METHODS,([c,0,0,0],transfer(c),alt)))

def schedules(i):
    methods=list(permutations(METHODS))[(i-ROWS[0])%6]
    return methods,methods[::-1]

def evaluate(root,exe,out):
    cuts=source(root)
    rows=design()
    with (out/'pilot.tsv').open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        w('row first windows pass order policy coarse c32 c65 c196 entered pass32 pass65 selected new stopped tests skipped expected cpu_s best_merit gap best_m'.split())
        for i in ROWS:
            c,*alt=rows[i]
            assert cuts[i]==c
            options=limits_for(c,alt)
            data=dump(root,exe,i,FIRST,BLOCKS,max(v[0] for v in options.values()))
            for rep,order in enumerate(schedules(i),1):
                for turn,label in enumerate(order,1):
                    limits=options[label]
                    mode='base' if label=='base' else 'cascade'
                    pairs,stats=execute(root,exe,i,FIRST,BLOCKS,mode,limits)
                    keep=data
                    after=[]
                    for j,threshold in enumerate(limits,1):
                        if threshold:keep=keep[keep[:,j]<=threshold]
                        after.append(len(keep) if j==1 or threshold else 0)
                    assert after[:3]==list(map(int,stats[14:19:2]))
                    assert len(keep)==int(stats[2])
                    best=max(((float(r[0]),int(r[1]),int(r[5])) for r in map(str.split,pairs.splitlines())),default=(0.,0,0))
                    assert not best[2] or best[2] in keep[:,0]
                    w([i,FIRST,WINDOWS,rep,turn,label,*limits,*after[:3],len(keep),int(np.sum(keep[:,1]>c)),stats[10],
                       stats[4],stats[12],f'{keep[:,5].sum()*1.e-13:.12g}',stats[8][:-1],*best])
                    f.flush()

if __name__=='__main__':
    a=cli()
    evaluate(a.root.resolve(),a.exe,a.out)
