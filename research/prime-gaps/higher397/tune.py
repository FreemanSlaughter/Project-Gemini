"""Tune shared integer corrections for the standardized limits by cumulative counts."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from pathlib import Path
import csv
mom=list(csv.DictReader(Path('moments.tsv').open(),delimiter='\t'))
def limits(i,key):
    return np.array([int(r[key]) for r in mom if int(r['row'])==i])
data=[]
for i in range(1,9):
    a=np.loadtxt(f'build/train.{i}')
    assert a.shape[1]==6 and a[:,1].max()==625
    data.append(np.column_stack([a[:,1:5]-limits(i,'limit'),a[:,5]]))
d=np.vstack(data)
# Explore count offsets with all stages in inclusive limits [-7,+5].
def cdf(k,weights=1):
    axes=[np.clip(d[:,i].astype(int)+7,0,13) for i in range(k)]
    total=np.zeros((14,)*k)
    np.add.at(total,tuple(axes),weights)
    for j in range(k): total=total.cumsum(axis=j)
    return total[(slice(None,-1),)*k]
stages=(cdf(1)[:,None,None,None],cdf(2)[:,:,None,None],cdf(3)[:,:,:,None])
selected=cdf(4)
mass=cdf(4,d[:,-1])*1e-13
windows=8*12*16384
assert max(limits(i,'limit')[0] for i in range(1,9))+5<=625
rates=[]
for screen in (135,160,185):
    for cost in (.45,.55,.65):
        usec=windows*cost+2.4*stages[0]+4.3*stages[1]+12.4*stages[2]+screen*selected
        rates.append(1e6*mass/usec)
rates=np.array(rates)
robust=np.minimum.reduce([s/s.max() for s in rates])
best=np.unravel_index(robust.argmax(),robust.shape)
offset=np.asarray(best)-7
with Path('tuning.tsv').open('w') as f:
    print('choice','delta16','delta32','delta65','delta196','selected','expected','nominal_rate','relative_min',sep='\t',file=f)
    for setting,idx in [('unchanged',(7,)*4),('nominal',np.unravel_index(rates[4].argmax(),rates[4].shape)),('robust',best)]:
        print(setting,*(np.asarray(idx)-7),int(selected[idx]),f'{mass[idx]:.10g}',f'{rates[4][idx]:.10g}',f'{robust[idx]:.8f}',sep='\t',file=f)
with Path('limits.tsv').open('w') as f:
    print('row','initial','max32','max65','max196',sep='\t',file=f)
    for i in range(1,9):print(i,*(limits(i,'limit')+offset),sep='\t',file=f)
