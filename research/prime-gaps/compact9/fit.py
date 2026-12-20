"""Time individual levels and retune the staged sieve by a pooled grid search."""
from pathlib import Path
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
import argparse,sys,csv
here=Path(__file__).resolve().parent

def parse():
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=Path,default=here.parent)
    p.add_argument('--exe',type=Path,default=here/'build/new')
    p.add_argument('--ref',type=Path,default=here/'build/old')
    p.add_argument('--cost',action='store_true')
    a=p.parse_args()
    sys.path.insert(0,str(a.root/'rank8'))
    return a

def costs(a):
    from pilot import run
    # Force every window reaching the chosen depth to stop at that depth.
    configs=[(0,0,0,0),(583,-1,-1,-1),(583,999,-1,-1),(583,999,999,-1),(576,534,497,450)]
    print('round','config','entered','pass32','pass65','selected','screens','seconds',sep='\t')
    for j,indices in enumerate(([0,1,2,3,4],[4,3,2,1,0],[3,1,4,0,2],[2,0,4,1,3]),1):
        for i in indices:
            _,v=run(a,16,8507786,32,('cascade',*configs[i]))
            print(j,i,*v[14:19:2],v[2],v[4],v[8][:-1],sep='\t',flush=True)

def prices():
    with (here/'costs.tsv').open() as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    x=np.array([[524288,*[int(r[k]) for k in ('entered','pass32','pass65','selected')]] for r in rows])
    y=np.array([float(r['seconds'])*1e6 for r in rows])
    coeff=np.linalg.lstsq(x,y,rcond=None)[0]
    assert min(coeff)>0
    return coeff

def fit(a):
    from pilot import model,gates
    coeff=prices()
    print('microseconds',*(f'{p:.4f}' for p in coeff))
    # Shifts to the existing four thresholds, shared across patterns.
    low=np.array([-3,-4,-5,-7])
    high=np.array([9,10,11,5])
    shape=tuple(high-low+1)
    data=[]
    for row,line in enumerate((a.root/'larger7/rows.txt').read_text().splitlines()[1:7],1):
        base=np.array(gates(int(line.split()[4]))[2][1:])
        r=np.array(model(a,row,12582913,16,int(base[0]+high[0])))
        r[:,1:5]-=base
        data.append(r)
    m,c,x,y,z,s=np.vstack(data).T
    def cdf(k,weights=1):
        hist=np.zeros(tuple(n+1 for n in shape[:k]))
        index=tuple(np.clip(v.astype(int)-lo,0,d) for v,lo,d in zip((c,x,y,z)[:k],low,shape))
        np.add.at(hist,index,weights)
        for i in range(k):hist=hist.cumsum(axis=i)
        return hist[(slice(None,-1),)*k].reshape(shape[:k]+(1,)*(4-k))
    counts=[cdf(i) for i in range(1,5)]
    cost=coeff[0]*6*16*16384+sum(c*v for c,v in zip(coeff[1:],counts,strict=True))
    mass=cdf(4,s)
    rate=mass/cost
    print('first second third last selected expected seconds rate')
    def report(idx):
        print(*(int(t) for t in (low+idx)),int(counts[-1][idx]),f'{mass[idx]*1e-13:.10g}',f'{cost[idx]*1e-6:.8f}',f'{rate[idx]*1e-7:.10g}')
    report(tuple(-low))
    for j in range(shape[0]):report((j,*np.unravel_index(np.argmax(rate[j]),shape[1:])))
    report(np.unravel_index(np.argmax(rate),shape))

if __name__=='__main__':
    a=parse()
    if a.cost:costs(a)
    else:fit(a)
