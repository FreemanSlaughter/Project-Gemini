"""Transfer each limit in units of the exact standard deviation of the survivor count."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from pathlib import Path
from math import prod,sqrt
import csv
import sys
root=Path(sys.argv[1]).resolve()
bounds=(16384,32768,65536,196607)
prime=np.ones(bounds[-1]+1,bool)
prime[:2]=False
for q in range(2,444):
    if prime[q]:prime[q*q::q]=False
primes=list(map(int,np.flatnonzero(prime)))
def moments(src,n,w):
    count,*vals=map(int,src.split())
    alive=np.ones(n,dtype=int)
    for p,x in zip((p for p in primes if p<=w),vals,strict=True):
        alive[x::p]=0
    assert alive.sum()==count
    # Number of ordered survivor pairs separated by each positive distance.
    spectrum=np.fft.rfft(alive,n=2*n)
    pairs=np.rint(np.fft.irfft(abs(spectrum)**2,n=2*n)[:n]).astype(int)
    pairs[0]=0
    assert 2*int(pairs.sum())==count*(count-1)
    s=base=1.
    corr=np.ones(n)
    left=w
    for bound in bounds:
        for p in primes:
            if left<p<=bound:
                s*=1-1/p
                base*=1-1/(p-1)**2
                corr[p::p]*=(p-1)/(p-2)
        left=bound
        var=count*s*(1-s)+2*(s**2)*np.dot(pairs,base*corr-1)
        yield count*s,sqrt(var)

reference=(root/'expansion/cover/custom.13800.367').read_text().splitlines()[15]
original=(576,534,497,450)
data=list(moments(reference,13800,367))
z=[(c+.5-mu)/sd for c,(mu,sd) in zip(original,data)]
rows=list(csv.DictReader(Path('rows.tsv').open(),delimiter='\t'))
with Path('moments.tsv').open('w') as f:
    print('row','depth','mean','sd','reference_z','limit','ratio',sep='\t',file=f)
    for row,line in zip(rows,Path('cover/custom.15000.397').read_text().splitlines(),strict=True):
        baseline=int(row['baseline'])
        m=list(moments(line,15000,397))
        assert abs(m[0][0]-float(row['mean']))<1e-6 and abs(m[0][1]-float(row['sd']))<1e-6
        for j,(mu,sd) in enumerate(m):
            lim=round(mu+sd*z[j]-.5)
            rat=baseline+7 if not j else round(baseline*original[j]/569)
            print(row['row'],bounds[j],f'{mu:.8f}',f'{sd:.8f}',f'{z[j]:.8f}',lim,rat,sep='\t',file=f)
