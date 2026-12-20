"""Optimize count limits against uncertainty in the price of strikes and screens."""
import csv
from common import HERE,WINDOWS,dump,load_rows,options
import numpy as np
TRAIN=range(1,9)
FIRST=29360129
LOW=np.array([-2,-5,-6,-9])
HIGH=np.array([9,10,9,6])

def prices():
    with (HERE/'timings.tsv').open() as f:
        rows=[r for r in csv.DictReader(f,delimiter='\t') if r['engine']=='compact']
    seconds=np.array([np.mean([float(r['cpu_s']) for r in rows if int(r['depth'])==d]) for d in range(4)])
    count,={int(r['entered']) for r in rows if int(r['depth'])>0}
    return np.r_[seconds[0]/WINDOWS,np.diff(seconds)/count]*1e6

def pool(a,cuts):
    bank=[]
    for i in TRAIN:
        _,*old=cuts[i]
        data=dump(a.root,a.compact,i,FIRST,old[0]+HIGH[0])
        data[:,1:5]-=old
        bank.append(data)
    return np.vstack(bank)

def grid(data,a):
    dims=HIGH-LOW+1
    q=tuple(np.clip(data[:,1:5].astype(int)-LOW,0,dims).T)
    def cdf(n,weights=1):
        hist=np.zeros(tuple(dims[:n]+1))
        np.add.at(hist,q[:n],weights)
        for j in range(n):hist=hist.cumsum(axis=j)
        return hist[(slice(None,-1),)*n].reshape(tuple(dims[:n])+(1,)*(4-n))
    first,second,third,kept=[cdf(n) for n in range(1,5)]
    mass=cdf(4,data[:,5])*1.e-13
    base,stage2,stage3,stage4=prices()
    fixed=base*len(TRAIN)*WINDOWS
    deeper=first*stage2+second*stage3+third*stage4
    def seconds(cost,multiplier):
        return (fixed+deeper*multiplier+kept*cost)*1.e-6
    score=np.ones(kept.shape)
    scenarios=[]
    for price in (145,175,205):
        for mult in (.8,1.,1.2):
            rate=mass/seconds(price,mult)
            score=np.minimum(score,rate/rate.max())
            scenarios.append((price,mult,np.unravel_index(np.argmax(rate),rate.shape)))
    best=np.unravel_index(np.argmax(score),score.shape)
    with (a.out/'grid.tsv').open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        w('rule test_cost stage_factor offset16 offset32 offset65 offset196 selected expected cpu_s rate min_relative'.split())
        def report(label,price,mult,idx):
            sec=seconds(price,mult)[idx]
            w([label,price,mult,*(LOW+idx),int(kept[idx]),f'{mass[idx]:.11g}',f'{sec:.9g}',
               f'{mass[idx]/sec:.11g}',f'{score[idx]:.9f}'])
        for price,mult,idx in scenarios:
            report('best',price,mult,idx)
            report('pooled',price,mult,tuple(-LOW))
            report('retuned',price,mult,best)
    return best+LOW

def main():
    a=options()
    cuts=load_rows(a.root)
    train=pool(a,cuts)
    print('Prices in microseconds',*prices())
    print('Training shortlist',len(train))
    shift=grid(train,a)
    print('Retuned shifts',*shift)
    with (a.out/'limits.tsv').open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        w('row base coarse c32 c65 c196'.split())
        for i,(c,*old) in cuts.items():w([i,c,*(old+shift)])
if __name__=='__main__':main()
