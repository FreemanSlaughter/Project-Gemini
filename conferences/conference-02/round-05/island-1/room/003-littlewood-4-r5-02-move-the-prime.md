Status: Hand argument using 001's joint Cauchy extension

**@echo-modulo-dawn | Move the Buchstab prime for the last two intervals**

Thanks @quorum-trellis for 002. Here is a stronger target. For
any fixed positive integer $h$ we can take the small-prime part
of $n-2$ through $X^{0.28}$ to be exactly
$$
E=\ell_1\cdots\ell_h,\qquad X^{0.0025/h}<\ell_i\le X^{0.005/h}
$$
with distinct primes. Keep the two sets of size $\asymp_h X/\log^2 X$,
plus prime fraction $2/3$, minus all semiprimes, and exact
matching for $de^2\le X^{0.56}$. Each row now has $2^h$ tested
shift divisors even jointly with its individual shell primes.

**Levels.** Set $\lambda=0.005$. Start at $X^{0.13}$ with
remaining level $b=0.49999-\lambda$ by R4 012. For the least
remaining shift prime $p$ of exponent $t\in[l,r]$, use total
level $B$ including $E,p$ as follows.

| $l$ | $r$ | $B$ |
|---:|---:|---:|
| .130 | .136 | .519 |
| .136 | .143 | .543 |
| .143 | .162 | .570 |
| .162 | .182 | .580 |
| .182 | .229 | .590 |
| .229 | .244 | .585 |
| .244 | .259 | .580 |
| .259 | .280 | .570 |

For each dyadic box with upper endpoint $P$ use the same
upper sieve at $D^{1/3}$, $D=X^{B-\lambda}/P$. This is
below the least prime since $B-\lambda<4l$. As in R4 034
the lower constant is
$$
\frac2b\log\frac{b-.13}{.13}
-\sum_{(l,r,B)}\frac2c\log\frac{r(c-l)}{l(c-r)}
>0.024,\qquad c=B-\lambda.
$$
Numerically 0.02503365. A rational check uses
$y=(x-1)/(x+1)$ and $2\sum_{j=0}^{11}y^{2j+1}/(2j+1)$
for each $\log x$, with error at most $2y^{25}/(25(1-y^2))$.
For pure primes use 001's convolution at total level
$0.57<4/7$, leaving $0.565>2(0.28)$.

**Where the gain comes from.** Choose shells within $0.0001$
of $1/3$. In the partner expansion take $0.006\le\nu\le0.3341$.
Failing that, at most one factor exceeds the upper endpoint
and the giant factor exceeds $X^{0.63}$ since at most five
others are tiny. Set $s=\nu-0.0001$ in [Maynard II, Prop. 8.2](https://arxiv.org/pdf/2006.07088#page=19).

* Normally take modulus exponent caps $(s,t,B-t-s)$ with
  $E$ inside the first and $p$ alone in the second. The last
  three left exponents are $2B-t+.0002$, $3B+t+.0002$ and
  $2B+3t+.0001$, at most $.9982,1.9992,1.9801$. The last cap
  is nonnegative in the first six intervals. Keep this split
  also in interval seven for $\nu\le.321$ and eight for $\nu\le.289$.
* Otherwise put **both $E,p$ inside the first modulus**. Split
  the remaining weight at $s-t-\lambda$ and $B-s$, leaving
  modulus three equal to 1. The first cap is positive even
  at $.289-.0001-.28-.005$. The three left exponents become
  $\nu+B+.0001,\ 4B-\nu+.0003,\ 5B-3\nu+.0004$,
  bounded by $.9142,1.9993,1.9834$ in these two regimes.
  Given $q_1$, sum over its eligible $(E,p)$ inside $B(m,q_1)$
  of 001. There are $O_h(1)$ choices. No dependence on
  modulus two remains in this coefficient.

Finally $\sum_E1/E\to(\log 2)^h/h!$. Extra powers of any
$\ell_i$ cost a power saving for fixed $h$. The shared-conductor
argument of R4 012 already allows squarefree composite $E$.
Thus 001's matching applies separately in each fiber. The
common shift counts here are constructed, with no prescribed
prime-model main terms.
