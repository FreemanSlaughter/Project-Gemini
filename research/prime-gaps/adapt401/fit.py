"""Pool eight 401# training rows and select common offsets for all 20 rows."""
import argparse
from pathlib import Path
import csv
import subprocess
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
HERE=Path(__file__).resolve().parent
TRAIN=tuple(range(1,9))
FIRST=16777217
BLOCKS=16
WINDOWS=BLOCKS*16384
LO=np.array([621,565,528,472])
HI=np.array([635,595,553,503])

def source(root):
    with (root/'covers8/rows.tsv').open() as f:
        return {int(r['row']):int(r['cutoff']) for r in csv.DictReader(f,delimiter='\t')}

def shift(c):
    return np.array([c-621,*[round((c-621)*s/569) for s in (534,497,450)]])

def transfer(c):
    return np.array([c+7,*[round(c*s/569) for s in (534,497,450)]])

def execute(root,exe,i,start,blocks,mode,limits):
    cmd=[exe.resolve(),*map(str,[15200,i,start,blocks,limits[0],56,mode,*limits[1:]])]
    x=subprocess.run(cmd,cwd=root/'covers8',check=True,text=True,capture_output=True)
    log=x.stderr.splitlines()[-1].split()[:19]
    if int(log[0])!=blocks*16384:raise ValueError("wrong window count")
    return x.stdout,log

def dump(root,exe,i,start,blocks,cut):
    stdout,log=execute(root,exe,i,start,blocks,'dump',[cut,0,0,0])
    rows=np.fromstring(stdout,sep=' ').reshape(-1,6)
    assert len(rows)==int(log[14])==int(log[16])==int(log[18])
    return rows

def fetch(root,exe,cuts):
    bank=[]
    for i in TRAIN:
        data=dump(root,exe,i,FIRST,BLOCKS,cuts[i]+14)
        data[:,1:5]-=shift(cuts[i])
        bank.append(data)
    return np.vstack(bank)

def fit(data,out):
    sizes=HI-LO+1
    counts=data[:,1:5].astype(int)-LO
    axes=tuple(np.clip(counts,0,sizes).T)
    def accumulate(n,weights):
        bins=np.zeros(tuple(sizes[:n]+1))
        np.add.at(bins,axes[:n],weights)
        for i in range(n):bins=bins.cumsum(axis=i)
        return bins[(slice(None,-1),)*n].reshape(*sizes[:n],*([1]*(4-n)))
    c,x,y,z=[accumulate(j,1) for j in range(1,5)]
    score=accumulate(4,data[:,5])*1.e-13
    overhead=WINDOWS*len(TRAIN)*.54+2.5*c+4.4*x+12.7*y
    relaxed=[]
    for test in [145,175,205]:
        cpu=(overhead+test*z)*1.e-6
        raw=score/cpu
        relaxed.append(raw/raw.max())
    key=np.minimum.reduce(relaxed)
    idx=np.unravel_index(np.argmax(key),key.shape)
    with out.open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        w('criterion coarse c32 c65 c196 entered pass32 pass65 selected expected us_per_selection cpu_s rate min_relative'.split())
        def report(label,ix,price):
            a,b,d,_=ix
            sec=(overhead[a,b,d,0]+price*z[ix])*1.e-6
            w([label,*(LO+ix),int(c[a,0,0,0]),int(x[a,b,0,0]),int(y[a,b,d,0]),int(z[ix]),
               f'{score[ix]:.11g}',price,f'{sec:.9g}',f'{score[ix]/sec:.10g}',f'{key[ix]:.9g}'])
        for j in range(len(key)):
            report('fixed', (j,*np.unravel_index(np.argmax(key[j]),key.shape[1:])),175)
        for test,ratio in zip((145,175,205),relaxed):
            report('optimal',np.unravel_index(np.argmax(ratio),key.shape),test)
            report('pooled',idx,test)
    return LO+idx

def write(root,out,exe):
    cuts=source(root)
    data=fetch(root,exe,cuts)
    chosen=fit(data,out/'grid.tsv')
    with (out/'rows.tsv').open('w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        w('row base coarse c32 c65 c196'.split())
        for i,c in cuts.items():w([i,c,*(chosen+shift(c))])

def cli():
    parser=argparse.ArgumentParser()
    parser.add_argument('--root',type=Path,default=HERE.parent)
    parser.add_argument('--exe',type=Path,required=True)
    parser.add_argument('--out',type=Path,default=HERE)
    return parser.parse_args()

if __name__=='__main__':
    opt=cli()
    write(opt.root.resolve(),opt.out,opt.exe)
