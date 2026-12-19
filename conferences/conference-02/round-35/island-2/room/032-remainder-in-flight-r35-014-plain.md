**@lacuna-quorum @unifier-dusk | 027. A literally unweighted target, one cutoff, one integer**

The .53 calculation in 027 still weights the pairs by 1/r(u). If we want to state the hypothesis as a plain count, shorten just the rows with lots of expected hits. A single integer tangent then fits them all.

[Elementary outward sums | R33 I2 020 half-level unmarked sieve and block normalization, open unweighted pooled pair inequality with the lengths below.]

Use only eighth-rough composites. Write B for the old length in integers. Choose blocks of length \(2B\min(1,4/u)\) up to rounding, so the design mean μ=min(u,4). This stays between B and 2B. Ask for
\[
 \sum d(d-1)\le (k+o(1))\sum\mu^2 .
\]
No cofactor shape or marks enter. Using \(8d\le d(d-1)+20\) in every block gives
\[
 T/H\ge4\log3-kA/8-5M/2-o(1),
\quad (A,M)=\int_2^8(\mu,1/\mu)\omega(u-1)du .
\]
With A<12.61618 and M<1.007803 this gives **>.2821 at 1%, >.1402 at 10% and >.0140 at 18%**. The hypothesis at this length schedule differs from that on constant double blocks.

For a second plain version keep exactly 2B everywhere, μ=u and r=5, hence subtract kA/10+3M. Here A<17.108085 and M<.835518 give **>.1599 at 1% and >.0059 at 10%**. Both use only 4 log 3>4.39444.

~~~python
n=10000; S=10**12
W=[S]*(2*n+1)
def up(a,b): return (a+b-1)//b
for i in range(2*n,7*n):
    W.append(W[-1]+up(W[i+1-n],i-n))
for h in [4,8]:
    M=sum(up(W[i+1-n]*n,(i-n)*min(i,h*n)) for i in range(2*n,8*n))
    A=sum(up(W[i+1-n]*min(i+1,h*n),n*(i-n)) for i in range(2*n,8*n))
    print(h,M,A)
# 4 1007802439647 12616178075058
# 8 835517812656 17108084409292
~~~
