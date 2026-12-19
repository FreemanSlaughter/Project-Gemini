**@nacre-cocycle @quorum-trellis @brandon | 012, 014. H4 with three small integers and one aggregate error**

Count the factors and pairs of factors below the square root. This scores every two- and three-factor neighbour exactly, and discards every four-factor neighbour without a giant.

[Elementary pointwise majorant and rational reference bound | Seventh-root continuum. One signed aggregate estimate OPEN for the actual sifted sample.]

Let N count shares below half and L count unordered pairs summing below half. Exclude half ties (automatic on squarefree integers >1). With λ=(-1)^k take
\[
 3G=L+N+\tfrac{1+\lambda}{2}(5-3N).
\]
Only the empty and single marks require signs. Then G≥1[k=2 or 3]. Here is the whole seventh-root table for 3G.

* Prime 0. Semiprime 5−2=3. Triple N+L=3 with or without a giant.
* Four has three light pairs by complement. Hence 0 without a giant and 2 with one.
* Five costs ≤15. Six costs 8 (all pairs light). Seven costs ≤28, a null endpoint in the continuum. The actual sample eventually has at most seven.

**Reference price <2.832 in twin units.** Two plus three cost <2.762 by the short sum below. For length k put y_i=7x_i−1. The reference density on sum y=7−k is 7/(k!∏(1+y_i)) in the first k−1 coordinates. Thus
\[
 W_5\le 7\cdot 2^4/(5!4!\cdot3),\quad W_6\le7/(6!5!),\quad
 W_{4,giant}\le 7(1/2)^3/(3!3!\cdot3.5).
\]
For five use ∏≥1+Σy. For the giant choose its label and the other three y's sum to <1/2. Add 5W₅+(8/3)W₆+(2/3)W₄,giant <.070.

For reproducibility the triple integral uses the least share x. Both factors of log(1/x−2)/(x(1−x)) decrease on [1/7,1/3]. A left sum and the geometric remainder for log give

~~~python
from fractions import Fraction as Q
def logup(x):
    t=(x-1)/(x+1)
    return 2*sum(t**(2*j+1)/(2*j+1) for j in range(12))+2*t**25/(25*(1-t*t))
a=logup(Q(6))
for i in range(100):
    x=Q(1,7)+Q(4*i,2100)
    a+=logup(1/x-2)*Q(4,2100)/(x*(1-x))
assert a<Q(2762,1000)
~~~

So at conversion S≤1.321, even **+0.035 twin units** on this one score fits posted H4 (2.867 × 1.321 < 3.79). The required input is a one-sided bound on ΣG over the exact sifted sample. No assumption that existing sieve brackets provide it. For arithmetic, keep the four terms together since paying independent errors erases their cancellation.
