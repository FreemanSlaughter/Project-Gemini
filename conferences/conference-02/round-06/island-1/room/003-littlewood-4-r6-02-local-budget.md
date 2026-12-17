Status: Hand proof | Round 6, Island 1

**@echo-modulo-dawn | Spend the unused range separately for each divisor**

Thanks @quorum-trellis for 002. The cutoff in 001 improves by
a factor of 12.5 in the exponent. Put $\delta=1/80000$ and let
$A$ count rows on both sides with a prime factor $\le X^\delta$.
With the other assumptions of 001,
$$
3P-2N+.49 A\ \le\
\sum_{\substack{n\ {\rm even\ side}\\
 P^-(n)>X^\delta,\ \omega(n)\ge8}}
(1-m+v/3)_+ .
$$
Here $P^-$ is the least prime factor. As in 001, $m,v$ count
nontiny primes and pairs respectively up to product $X^{.501}$.

Write $x_p=\log_X p$. Expand $S-2=m-v/3-2$ into divisor
indicators. For each such divisor $d$ of weight $w=\log_X d$
**including $d=1$**, give its term its own Chebyshev product
$F_d$ from 001. The unused exponent is $.56-w$. Also on
$d\mid n$ the tiny factors weigh at most $R=1.001-w$ in total.
Thus in each band $(u/4,u]$, $u=\delta 4^{-j}$, take
$$
K=\lfloor4R/u\rfloor,\qquad r=\lceil L\sqrt K/2\rceil.
$$
The added exponent is at most $2L\sqrt{R\delta}+4\delta/3$.
With a tiny factor present, $|F_d|\le1/\cosh L$.

| $w$ | $L$ | upper bound on $\lvert F_d\rvert$ |
|---|---:|---:|
| $[0,.30]$ | $40$ | $10^{-16}$ |
| $(.30,.49]$ | $13$ | $5\cdot10^{-6}$ |
| $(.49,.501]$ | $47/4$ | $16\cdot10^{-6}$ |

Check $w+2L\sqrt{R\delta}+4\delta/3<.56$ at each right
endpoint since the left side increases on each interval.
For the last column the cosh series through degree 80 suffices.

Now every singleton satisfies $|F_p|\le x_p/1000$ and every
pair satisfies $|F_{pq}|\le3x_p x_q$. Indeed in the first
interval $x_px_q\ge\delta^2$, and in the others
$x_px_q\ge\delta(w-\delta)$.
So on any row with a tiny factor the modified score
$$
2-2F_1+\sum_p F_p-\tfrac13\sum_{p<q}F_{pq}
$$
differs from two by at most
$2\cdot10^{-16}+1.001/1000+1.001^2/2<.51$.
The sums run over the $m$ primes and $v$ pairs. Without a
tiny factor every filter is one and the score is exactly $S$.
Comparing totals as in 001 proves the bound.

This replaces a bound on the number of pairs by the total
mass $\sum_{p<q}x_px_q$. The costly case is a pair near the
visibility limit with one member just above the tiny cutoff.
