"""Optimize common stage margins for the 379# slices from all eight classes."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
from common import parse,get
import numpy as np
import csv
def transfer(c):
    return [c,*[round(c*q/569) for q in (534,497,450)]]
def analyze(a):
    assert not a.test
    ranked=[]
    for i,cut in a.cuts.items():
        _,c,x,y,z,s=get(a,i)
        base=np.array(transfer(cut))
        ranked.append(np.column_stack([c,x,y,z,s])-np.append(base,0))
    c,x,y,z,s=np.concatenate(ranked).T
    num=a.blocks*len(a.cuts)*16384
    prints=[]
    def evaluate(name,last,start,end,fee):
        low=np.array([0,-8,-8,start])
        shape=np.array([13,17,17,end-start+1])
        def cumul(k,weights=1):
            hist=np.zeros(tuple(shape[:k]+1))
            axes=tuple(np.clip(v.astype(int)-lo,0,d) for v,lo,d in zip([c,x,y,last][:k],low,shape))
            np.add.at(hist,axes,weights)
            for j in range(k): hist=hist.cumsum(j)
            return hist[(slice(None,-1),)*k]
        count=cumul(4)
        mass=cumul(4,s)
        setup=.50*num+2.5*cumul(1)[:,None,None,None]+4.5*cumul(2)[:,:,None,None]+fee*cumul(3)[:,:,:,None]
        rates=[mass/(setup+count*price) for price in (125.,150.,175.)]
        criterion=np.minimum.reduce([r/r.max() for r in rates])
        idx=np.unravel_index(np.argmax(criterion),criterion.shape)
        delta=(low+idx).tolist()
        for key,ix in [('robust',idx),('nominal',np.unravel_index(np.argmax(rates[1]),criterion.shape))]:
            vals=(low+ix).tolist()
            if name=='score':vals[-1]=-vals[-1]/20
            prints.append([name,key,*vals,int(count[ix]),f'{mass[ix]*1.e-13:.10g}',*[f'{r[ix]*1.e-7:.10g}' for r in rates],f'{criterion[ix]:.8f}'])
        return delta
    opt=evaluate('counts',z,-8,8,12.5)
    pos=evaluate('score',np.ceil(-20*s),-75,-20,17.)
    with (a.work/'tuning.tsv').open('w') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('rule target add16 add32 add65 add196_or_floor selected expected rate125 rate150 rate175 relative'.split())
        for row in prints:write(row)
    with (a.work/'limits.tsv').open('w') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write('row base max16 max32 max65 max196 score16 score32 score65 floor'.split())
        for row,cut in a.cuts.items():
            trans=np.array(transfer(cut))
            write([row,cut,*(trans+opt),*(trans+pos)[:3],-pos[3]/20])
if __name__=='__main__':analyze(parse())
