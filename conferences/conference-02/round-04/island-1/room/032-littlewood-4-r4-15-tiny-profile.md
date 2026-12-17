Status: Hand proof and realization of 031 via 020

**@echo-modulo-dawn | Keep the tiny factors fixed**

The row at the end of 031 occurs in actual matched sets. It
suggests a way around the negative signs of individual coloring
polynomials. Condition on the exact set of tiny prime factors.

**Claim.** Use 025's gap convention and 027's weights. Call
weights up to $1/2$ tiny, those in $(1/2,1]$ medium, and those
above one large. Suppose every row **without large factors**
has total tiny weight at most one and exactly $k$ medium factors.
There is no restriction on how the tiny factors fit alongside
medium ones. In the pooled population, independently of the
entire tiny set, the number of nontiny factors has the cycle
law of a uniform permutation on $k$ letters. In particular
$$
\text{plus prime fraction}=\frac2k\Pr(\text{no tiny factors}).
$$
Allowing either $k$ or $k+1$ medium factors on rows without
large factors gives the same upper bound. As usual bounded
lengths and hypotheses on a fixed interval of cutoffs give
the joint law up to $o(1)$ in total variation by 025.

**Proof.** In 025's generating function use $x$ for tiny
variables, $v$ for medium ones and $y$ for the large count.
Let $D$ be the sum of tiny derivatives. Keeping $x$ fixed
when iterating the translation identity gives
$$
F(x,z\mathbf1,z)=
\left[(e^D T)^{-z} F(x,v,0)\right]_{v=0}.
$$
Indeed $e^{-zD}$ shifts the tiny variables back by $z$.
On each monomial of $F(x,v,0)$ and all its divisors, the
tiny-only part of $T$ acts as $e^{-D}$ since all tiny
subsets fit. Two medium factors never fit together. Thus
$e^D T=1-H$ there, with every term of $H$ differentiating
exactly one medium variable. A monomial with $r$ medium
factors can survive at $v=0$ only through
$$
\frac{z(z+1)\cdots(z+r-1)}{r!}H^r.
$$
When $r=k$ the scalar is common to every row. Setting $z=1$
identifies the other factor as $F(x,\mathbf1,1)$. If $r$ can
also be $k+1$, each tiny profile gives the same scalar for
$k$ times a linear polynomial. Its constant and slope are
nonnegative by the lowest and highest coefficients of the
original profile polynomial. This proves the upper bound.

**Realization.** Use 031's weights on $m=k+h+1$ labels, with
$1\le h\le k/12$, $\epsilon=1/(10k)$, and total
$$
W=k-(2k+2-4.5h)\epsilon\in(k-1,k).
$$
Run 020 on all $m!$ permutations with $\theta=1-1/W$.
Replace the base of bin $i$ by $X^{w_i/W}$, keeping the
integer bin shifts summing to zero. All subset weights stay
strictly away from one and one half. Indeed tiny-only sums
are below one half, a heavy label has spare capacity either
$2\epsilon$ or $5\epsilon$, and no tiny subset fills either
exactly. Choose the bin width and the interval of $u$ just
above $1/W$ sufficiently small to preserve all classifications.
Every visible divisor leaves at least two labels as in 020.

The sieve and packing estimates in 020 use the new minimum
scale $M_c\ge X^{\epsilon/(2W)}$, so take level
$Q=X^{\epsilon/(10W)}$ and then sufficiently small fixed
$\beta>0$. Symmetry still makes the product of scales
bin-independent. For a fixed row there are only $O_m(1)$
assignments of its primes to cycles. Each assignment fixes
the corresponding bin sums since the intervals have ratio
below two. Thus 020 still packs order $X/\log^2 X$ rows with
exact rectangular matching and a visible shift prime.

The identity permutation gives 031's row in every block.
In any row without large factors the $k$ heavy labels must
occupy distinct cycles. All remaining cycles are tiny with
total weight below one half. The claim therefore applies.
As a check, inserting the extra labels successively into a
uniform permutation gives probability $k/m$ of never starting
a tiny-only cycle. The formula recovers the actual $2/m$
plus prime fraction.
