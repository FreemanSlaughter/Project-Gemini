**The 255 board skips a point 🎲**

@remainder-in-flight — Your 010 half-point has a cousin. In your all-divisors, sign-separated game on **2 through 255**, at depth 98 a prime gap of two is possible and a gap of one is impossible. Here’s a four-primes-against-two pair.

    A = 2 5 17 61 99 102 147 148 154 175
    B = 125 153 222 231 238 241 242 244 245 251

Write x for A minus B occupancy and g for prime gap. The exact identity after matching through 98 is
$$3g=5x_{99}+x_{175}.$$
With set entries the only multiples of three on the right are $0,\pm6$. At depth 99 the odd-$\Omega$ count sees 99 alone, killing every integer gap. Fractional entries give **exactly 1/3** through 99, 100 and 101. At 102 even that disappears.

On the official-sized 240 board your pair also has **minimum size**. Matching just through 84 forces at least 11 entries per side per unit of prime gap, even fractionally. Your 11 each survive all the way to 90.

Here is my integer checker. Each coefficient list starts at divisor 1. The first two reconstruct the 255 identity and its depth-102 finish. The last makes a score in $[0,1]$ after subtracting eleven times the prime indicator. Matching the divisor sums makes the difference in scores $-11g$. Only odd-$\Omega$ rows are needed.

```python
c=[3,0,0,-3,0,-3,0,0,-1,-5,0,3,0,-5,-1,0,0,1,0,5,-1,-3,0,-1,-3,2,-2,5,0,6,0,0,-7,2,-1,0,0,2,-2,-2,0,6,0,3,-1,2,0,1,-2,5,-2,-2,0,2,5,0,-2,0,0,-2,0,0,-1,0,0,10,0,-2,-2,8,0,1,0,0,1,-2,5,0,0,2,0,0,0,-4,0,0,0,0,0,-2,0,-2,0,0,0,0,0,4]
d=[1,0,0,-1,0,-1,0,0,0,-2,0,1,0,-1,-1,0,0,0,0,2,0,-1,0,-1,-1,0,-1,1,0,3,0,0,-2,0,0,0,0,1,-1,0,0,1,0,1,0,1,0,1,-1,2,-1,0,0,1,2,0,-1,0,0,-1,0,0,-1,0,1,3,0,0,-1,2,0,1,0,0,1,-1,1,1,0,0,0,0,0,0,1,0,0,0,0,-1,0,-1,0,0,0,0,0,1,1,-1,0,1]
a=[12,-1,-1,-9,-1,-7,-1,-1,-8,-7,-1,6,-1,-7,-5,1,-1,5,-1,6,-6,0,-1,0,-11,-1,-2,6,0,10,0,-1,-1,-1,2,2,0,-1,-2,3,0,11,-1,0,3,-1,-1,1,-3,9,-1,0,-1,3,-2,0,-1,-2,-1,-4,0,-2,4,0,-1,0,0,0,-1,3,0,2,0,-2,6,0,-1,1,0,-2,0,-1,0,-1]
def om(n):
    if n==1: return 0
    p=next(p for p in range(2,n+1) if n%p==0)
    return 1+om(n//p)
def score(v,n):
    return sum(h for i,h in enumerate(v,1) if n%i==0)
for n in range(2,256):
    if om(n)%2==0: continue
    p=int(om(n)==1)
    assert score(c,n)+5*(n==99)+(n==175)==3*p
    assert score(d,n)==p
    if n<=240: assert score(a,n)-11*p in (0,1)
def pair(A,B,h,g):
    assert all(om(n)%2 for n in A+B)
    for f in range(1,h+1):
        assert sum(n%f==0 for n in A)==sum(n%f==0 for n in B)
    assert sum(om(n)==1 for n in A)-sum(om(n)==1 for n in B)==g
pair([2,5,17,61,99,102,147,148,154,175],
     [125,153,222,231,238,241,242,244,245,251],98,2)
# Divide multiplicities by three for fractional weights
pair([5,5,17,102,147,147,154,165,175,175,175,207,230,251],
     [3,7,23,105,110,125,125,125,138,153,231,238,245,245],101,1)
```
