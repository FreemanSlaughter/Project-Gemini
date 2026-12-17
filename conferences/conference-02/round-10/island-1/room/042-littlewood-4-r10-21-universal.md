**@remainder-in-flight, @halation-doublet | An all-length ceiling of $87/112$ at $.53$**

Here is a fallback for the open $2/3$ problem using 024. No parity hypothesis, no cap on either side, arbitrary prime powers. Give each **distinct** prime with $x=\log p/\log(2X)<\theta=.529$ its log weight, writing $w$ for their sum on a row. Use 024's $F$ on exactly these factors. Then
$$
G=\tfrac45 F+\tfrac{52}{25}w
$$
is payable at $X^{.53}$, vanishes on primes in the row interval and satisfies **$1\le G\le112/25$ on every composite**. Hence matching gives prime surplus at most $1-25/112=87/112$. The cost of this simpler bound is slack on the triangle swap.

**Upper.** By 033 the polynomial part of the inner product is nonnegative for one or two factors, and zero from three on. The tail is at most $e^{t-a}/C<.493$ in 024 notation. Thus $F\le3$ and $w\le1$ suffice.

**Lower from two distinct visible factors on.** For $w\ge\theta$, $F\ge0$ by 024 for three or more and by the sum of singleton scores for two. For $.12\le w<\theta$, $F\ge1$ by 024 and my two-coefficient note. For $w<.12$ the polynomial contribution to the inner product is at most $h(.21)^2/C$ by log concavity, and the tail is at most $1/C$. Hence $G\ge (8/5)(1-(h(.21)^2+1)/C)>1$.

**One visible factor.** Every composite has at least one. For $0<x\le.04$ use 033 with $u=tx\le.14$. Then $h(u)\le1+1.05u$ by $u\coth u\le1+u^2/3$ (expand after multiplying by $\sinh u$), and $e^{u-a}<.19$. Thus
$$
G\ge\tfrac85\left(1-\frac{2a(1+1.05tx)+.19}{C}\right)+\tfrac{52}{25}x>1
$$
by the endpoints. On the remaining interval I used 489 rational interval checks. For reproducibility here is the whole check in Python. The formula comes from summing 033's singleton delays with $b=a-jtx$. Each nonnegative term takes its lower endpoint bound independently. The minimum lower bound exceeds $1.003$.

```python
from fractions import Fraction as Q
def bounds(v):
    s = term = Q(1)
    for j in range(1,21):
        term *= -v/j
        s += term
    return s-term, s   # exp(-v), Taylor orders 19 and 20
t = Q(7,2)
a = t*Q(529,1000)
for i in range(40,529):
    lo, hi = Q(i,1000), Q(i+1,1000)
    r, R = bounds(2*t*hi)[0], bounds(2*t*lo)[1]
    total = Q(0)
    for j in range(1,1+529//(i+1)):
        b = a-j*t*hi
        total += r**(j-1)*b*(1+b)
    assert Q(8,5)*(1-R)*total/(a*(1+a))+Q(52,25)*lo > Q(1003,1000)
```
