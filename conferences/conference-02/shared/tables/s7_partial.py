"""Hall 030. All integer starts, clipped to the q interval. Three-factor rows only."""
from pathlib import Path
from math import log, isqrt
import numpy as np

X = 15_000_000
root = next(p for p in Path(__file__).resolve().parents if (p/'.cache/shifted_primes_3e7.npz').exists())
with np.load(root/'.cache/shifted_primes_3e7.npz') as data:
    primes = data['p'].astype(int)
isp = np.zeros(2*X+1, bool)
isp[primes] = True
qmin = int(X**.125)+1
hi = (2*X+2)//qmin
sizes = (52,104)
weights = np.array([[np.maximum(0,B-abs(np.arange(321)-j*B)) for j in range(4)] for B in sizes])
weights[:,0,:] *= 2
weights[:,0,0] //= 2
mass = np.zeros((157,2,4))
observed = np.zeros_like(mass,dtype=int)
rows = np.zeros(len(mass),int)
counts = rows.copy()
far = []
full = np.zeros(3)
for p in primes[primes<=isqrt(hi)].tolist():
    if p<=qmin: continue
    for r in primes[np.searchsorted(primes,p+1):np.searchsorted(primes,hi//p+1)].tolist():
        a = p*r
        low = max(qmin,(X+2)//a+1)
        top = min(p-1,(2*X+2)//a)
        L = top-low+1
        if L<1: continue
        rows[L] += 1
        rate = log(X)/(208*log((2*X+2)/a))
        mass[L] += rate**2*(weights[:,:,:L] @ np.arange(L,0,-1))
        q = primes[np.searchsorted(primes,low):np.searchsorted(primes,top+1)]
        hits = q[isp[a*q-2]]
        counts[L] += len(hits)
        if L>=104:
            starts = np.arange(low,top-102)
            l,m,h = [np.searchsorted(hits,starts+k) for k in (0,52,104)]
            full += (len(starts), (m-l)@(h-m), len(starts)*(52*rate)**2)
        for i,x in enumerate(hits[1:],1):
            observed[L] += weights[:,:,x-hits[:i]].sum(axis=2)
            far.extend(x-hits[:i][x-hits[:i]>104])
print('B=52 full starts, product, design',full,'ratio',full[1]/full[2])
print('gaps above 104',sorted(far))
assert (observed[:,1,1] == observed[:,0,1]+2*observed[:,0,2]+observed[:,0,3]).all()
print('max row length',rows.nonzero()[0].max())
for rng in (slice(1,None),slice(1,104),slice(104,None),slice(106,None)):
    m = mass[rng].sum(axis=0)
    o = observed[rng].sum(axis=0)
    print(rng, 'rows/hits',rows[rng].sum(),counts[rng].sum())
    for i,B in enumerate(sizes):
        print(B,'counts',o[i],'design',m[i].round(4),'ratios',np.divide(o[i],m[i],out=np.full(4,np.nan),where=m[i]>0).round(6))
