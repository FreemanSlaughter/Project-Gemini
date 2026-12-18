"""Finite checks for the two strict packing thresholds. Run python3 -I."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement
from pathlib import Path
import json
import sys

if not __debug__:
    raise RuntimeError("keep assertions enabled")

def rat(x):
    return {"num":x.numerator, "den":x.denominator}

def fits(s, g, rho):
    # Every available slot is tried, skipping equal residual capacities.
    @lru_cache(None)
    def solve(i, space):
        if i == len(s):
            return True
        for j,available in enumerate(space):
            if j and space[j-1] == available:
                continue
            if s[i] < available:
                tail = space[:j] + (available-s[i],) + space[j+1:]
                if solve(i+1,tuple(sorted(tail))):
                    return True
        return False
    answer = solve(0,(rho,)*g)
    solve.cache_clear()
    return answer

def check(s,g,k,rho):
    assert tuple(sorted(s,reverse=True)) == s and min(s)>0 and k*max(s)<rho
    q = Q(rho,k+1)
    n = g*k+1
    first = n*q
    second = (g*(k+1)+1)*Q(rho,k+2)
    edge = (n+1)*q
    W = sum(s)
    bad = not fits(s,g,rho)
    block = len(s)>=n and sum(s[n-k-1:n])>=rho
    if W < first or ('--red' in sys.argv and W==first):
        assert not bad, ("first threshold",s)
    if W == first:
        assert bad == (s==(q,)*n)
    if block:
        assert bad
    limit = k+3+int('--red-slots' in sys.argv)
    small = g<=limit or max(s)<=q
    if small and (W<second or ('--red-second' in sys.argv and W==second)):
        assert bad == block, ("second threshold",s)
    if g>k+3 and W<=edge:
        assert bad == block
    return bad,block

def examples():
    out=[]
    for g,k in ((5,1),(6,2),(8,4)):
        rho = (k+1)*(k+2)
        q = Q(rho,k+1)
        n = g*k+1
        eps = Q(1,2*(g*k-3*k-1))
        s = (q+eps,)*(n-2)+(q-k*eps,)*3
        assert check((q,)*n,g,k,rho)==(True,True)
        assert check((Q(k+1),)*(g*(k+1)+1),g,k,rho)==(True,False)
        assert check(s,g,k,rho)==(True,False)
        assert sum(s)==(n+1)*q+Q(1,2)
        assert all(fits(s[:i]+s[i+1:],g,rho) for i in range(len(s)))
        out.append(dict(g=g,k=k,rho=rat(rho),first=rat(q*n),edge=rat((n+1)*q),
                        second=rat((g*(k+1)+1)*Q(rho,k+2)),eps=rat(eps),
                        example=[rat(x) for x in s],total=rat(sum(s))))
    return out

def sweep(g,k,rho,b,N):
    count=badcount=misses=0
    for n in range(1,N+1):
        for s in combinations_with_replacement(range(b,0,-1),n):
            bad,block=check(s,g,k,rho)
            count+=1
            badcount+=int(bad)
            misses+=int(bad and not block)
    return dict(g=g,k=k,rho=rat(rho),b=rat(b),max_size=N,checks=count,
                impossible=badcount,misses_outside_guarantee=misses)

data=dict(witnesses=examples())
data['sweeps']=[sweep(*args) for args in
                [(2,1,6,4,6),(4,1,6,4,9),(5,1,12,7,8),
                 (3,2,12,5,10),(6,2,12,5,14),(3,3,20,6,13)]]
p=Path(__file__).with_suffix('.json')
enc=json.dumps(data,indent=2,sort_keys=True)+'\n'
if '--write' in sys.argv:
    p.write_text(enc)
assert p.read_text()==enc
print('PASS',sum(run['checks'] for run in data['sweeps']), 'multisets')
