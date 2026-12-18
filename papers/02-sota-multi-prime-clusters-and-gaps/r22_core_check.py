"""DMS 02. Run with Python 3.10+ and NumPy. All arithmetic is integral.
Residue lists adapted from A. Kapila, https://hexagonmath.org/2610.00419v2
(CC BY 4.0), abel_pair/m2_witness.csv and continuation_next/m3_witness.csv.
"""
from itertools import product
from math import isqrt
from pathlib import Path
import json
import numpy as np

def check(test):
    if not test:
        raise ValueError("inconsistent certificate")

def primes(n):
    a = np.ones(n+1, dtype=bool)
    a[:2] = False
    for p in range(2, isqrt(n)+1):
        if a[p]:
            a[p*p::p] = False
    return np.flatnonzero(a).tolist()

def remove(mask, lo, p, r):
    mask[(int(r)-lo)%p::p] = False

def min_windows(y, k, d):
    # Window i..j-1. For right endpoint u, count indices below y[u]-d.
    if len(y) < k:
        return k*k
    i = np.arange(len(y)-k+1, dtype=np.int64)
    j = i+k
    cut = np.minimum(j, np.searchsorted(y, y[i]+d, side="right"))
    counts = np.searchsorted(y, y-d)
    prefix = np.cumsum(np.r_[0, counts], dtype=np.int64)
    return int(np.min(prefix[j]-prefix[cut]-i*(j-cut)))

def run(row):
    k, g, cap = row["k"], row["trim"], row["cap"]
    ps, rs = primes(k), row["residues"]
    check(len(ps) == len(rs))
    a, b = row["seed_interval"]
    mask = np.ones(b-a+1, dtype=bool)
    for p, r in zip(ps, rs):
        check(0 <= r < p)
        remove(mask, a, p, r)
    t = a+np.flatnonzero(mask).astype(np.int64)
    check(len(t)==k and t[0]==a and t[-1]==b)
    core = t[(t>=a+g)&(t<=b-g)]
    z = dict(zip(row["spans"], row["counts"]))
    check(len(core)>cap and max(z.values())<=cap)
    lo, hi = int(core[-1-cap])-max(z), int(core[cap])+max(z)
    check(hi-lo<=2*min(z))
    permitted = np.ones(hi-lo+1, dtype=bool)
    branches = {}
    fixed = 0
    for p in ps:
        holes = np.flatnonzero(np.bincount(core%p, minlength=p)==0)
        if len(holes)==1:
            remove(permitted, lo, p, holes[0])
            fixed += 1
        elif p in row["branch"]:
            branches[p] = holes.tolist()
    check(sorted(branches)==row["branch"])
    bounds = {d:k*k for d in z}
    for choice in product(*branches.values()):
        mask = permitted.copy()
        for p,r in zip(branches,choice):
            remove(mask, lo, p, r)
        y = lo+np.flatnonzero(mask).astype(np.int64)
        for d in z:
            bounds[d] = min(bounds[d], min_windows(y,k,d))
    check(bounds==z)
    h = sorted((set(t.tolist())-set(row["delete"]))|set(row["insert"]))
    check(len(h)==k and set(core)<=set(h))
    h = np.array(h,dtype=np.int64)
    for p in ps:
        check(np.min(np.bincount(h%p,minlength=p))==0)
    for d in z:
        check(sum(int(np.count_nonzero(h>x+d)) for x in h if h[-1]-x>d)==z[d])
    print(k,len(core),lo,hi,fixed,branches,bounds)

if __name__=="__main__":
    for case in json.loads(Path(__file__).with_name("r22_core.json").read_text())["rows"]:
        run(case)
