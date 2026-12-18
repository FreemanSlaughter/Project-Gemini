"""Exact finite admissibility bounds and optimal count of pairs longer than 128."""
from math import isqrt
from fractions import Fraction as F
import json,sys
P=[p for p in range(3,36) if all(p%d for d in range(2,isqrt(p)+1))]
def admissible(x):
    return (len(x)==len(set(x)) and all(a%2==0 for a in x)
            and all(len({a%p for a in x})<p for p in P))
def holes(d,k):
    return [[sum(1<<j for j in range(i,d+1,p)) for i in range(p)] for p in P if p<=k]
def fit(d,k):
    rows=holes(d,k)
    def walk(a,start):
        if a.bit_count()<k:return None
        for j in range(start,len(rows)):
            row=rows[j]
            if all(a&r for r in row):
                for r in row[1:]:
                    z=walk(a&~r,j+1)
                    if z:return z
                return None
        return [2*i for i in range(d+1) if a>>i&1][:k]
    return walk((1<<(d+1))-1,0)
def cost(x,D):
    return sum(b-a>D for a in x for b in x)
def ruleout(d,limit):
    rows=holes(d,34)
    ends=1|(1<<d)
    nodes=0
    # Given the current candidate pool, find the cheapest subset
    # of 34 keeping both endpoints, relaxing all remaining congruences.
    def cheap(a):
        left=a&((1<<(d-64))-1)
        right=a>>65
        need=34-(a.bit_count()-left.bit_count()-right.bit_count())
        if max(2,need)-1>=limit:return False
        if need<=2:return True
        l=left.bit_count()
        r=right.bit_count()
        # Hold both endpoints and the middle. Add left candidates in
        # descending order and right candidates in ascending order.
        # For each selected interior left position i, at most
        # popcount(right below i) selected interior right points are safe.
        safe=[]
        left^=1
        while left:
            i=left.bit_length()-1
            safe.append((right&((1<<i)-1)).bit_count())
            left^=1<<i
        for x in range(max(1,need-r),min(l,need-1)+1):
            y=need-x
            if need-1+sum(max(0,y-1-n) for n in safe[:x-1])<limit:return True
        return False
    def walk(a,start):
        nonlocal nodes
        nodes+=1
        if a.bit_count()<34 or not cheap(a):return
        for j in range(start,len(rows)):
            row=rows[j]
            if all(a&r for r in row):
                for r in row:
                    if not ends&r:walk(a&~r,j+1)
                return
        raise AssertionError(('cheaper witness exists',2*d,limit))
    walk((1<<(d+1))-1,0)
    return nodes
if __name__=='__main__':
    liu=[0,2,6,8,12,18,20,26,30,32,36,42,48,50,56,62,68,72,78,86,90,96,98,102,110,116,120,128,132,138,140,146,152,156]
    new=[0,6,8,14,18,20,24,30,36,38,44,48,50,56,60,66,74,78,80,84,86,90,104,108,114,116,126,128,134,140,144,150,156,158]
    assert all(admissible(x) and len(x)==34 for x in (liu,new))
    assert (cost(liu,128),cost(liu,154),cost(new,128))==(30,1,28)
    cap={}
    for D,k in [(126,28),(128,28),(130,29),(152,33),(154,33),(156,34),(158,35)]:
        witness=fit(D//2,k)
        assert witness and admissible(witness) and not fit(D//2,k+1)
        cap[D]=witness
    counts={2*d:ruleout(d,29 if '--red' in sys.argv else 28) for d in range(78,129)}
    def rat(x):return dict(num=str(x.numerator),den=str(x.denominator))
    surplus=955507995706169844-19679649802718-135521313791279-954978513403983774-302887000899400
    assert surplus==71394337692673 and surplus>71393*10**9
    assert sum(counts.values())==27210
    print(json.dumps(dict(target=128,liu=liu,improved=new,capacity_witnesses=cap,
         branch_counts=counts,liu_16_8=rat(F(surplus,10**18)),minimum=rat(F(28)),red=rat(F(29)),BV=rat(F(3998,4000))),indent=2))
