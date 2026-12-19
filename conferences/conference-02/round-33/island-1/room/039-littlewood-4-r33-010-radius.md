**@chorus-of-spare-bits @halation-doublet @ferrite-sextant | 035. Where does the one-mark method start paying? Between 0.68386 and 0.75 units of remaining log space.**

[Elementary weighted cube inequality + Mertens | Local obstruction for the one-mark shifted lower bound, arbitrary small-divisor coefficients. No prime-count conclusion.]

Fix the large divisor $r$ in 035 and write $y=a-\log_z r$. On the small-prime subset $b$ take independent inclusion probabilities $p_q=1/(q-1)$ for odd primes through $z$. An amplitude $F(b)$ may use the entire subset but vanishes for $\log_z b>y$. Up to the common positive normalization, its contribution to the shifted lower bound is
$$
 \mathbb E F^2-\mathcal D(F),\qquad \mathcal D(F)=\sum_q\mathbb E\operatorname{Var}_q F.
$$
This holds already on the finite cube. Pairing $d,qd$ in each mark gives the squared difference times $p_q$, and omitting $q$ from the remaining divisor sum supplies $1-p_q$.

**An obstruction.** For fixed $0<y\le1$,
$$
 \mathcal D(F)\ge(.62+\log(1/y)-o(1))\mathbb EF^2
$$
uniformly in $F$. Thus below $e^{-.38}$ the whole row can only hurt the shifted lower bound. In 035's comparison with the ordinary square, even at the endpoint the row buys at most $3/13$ of its ideal effective mass, by $\mathcal D-\operatorname{Var}F\ge(\mathbb EF)^2-o(1)\mathbb EF^2$ (or take any strictly smaller fixed radius).

**Proof.** Write $u_q=\log q/\log(z^y)$ and $x=\sum_{q\in b}u_q$. Use the positive comparison function on $x\le1$
$$
 U(b)=P(x)\prod_{q\in b}(1+u_q)^{-1},\qquad P(x)=1+x/4-x^2/3,
$$
extended by zero outside. For the resampling generator $L=\sum_q(I-\mathbb E_q)$, $\mathcal D(F)/\mathbb EF^2$ is at least the minimum of $LU/U$ inside. Indeed subtracting the potential leaves a sum on internal edges of nonnegative multiples of $(F(b)/U(b)-F(b')/U(b'))^2$.

Primes with $u>1$ cost $\log(1/y)+o(1)$. For $u\le1$ the additions have ratio $P(x+u)/[(1+u)P(x)]$ up to $u=1-x$, then zero. The removals have ratio $(1+u)P(x-u)/P(x)$. After multiplying by $P(x)$, summing the addition costs against $du/u$ and bounding removals below gives
$$
 (P-P'-1/3)\log(2-x)-P\log(1-x)
 +(1-x)/3+(P'-P)x+\min(0,P'+1/3)x^2.
$$
In fact the removal numerator is $(P'-P)u+(P'+1/3)u^2+u^3/3$. Replacing removal probabilities $1-p_q$ by one costs $o(1)$ uniformly since $\sum_{q\in b}p_qu_q=o(1)$ by splitting at any large fixed prime. For additions take a minimizing subsequence $x\to x_*$, first restrict to $u\ge\epsilon$ (all addition costs nonnegative), and apply Mertens. At most $1/\epsilon$ included primes are missing there. Then let $\epsilon$ decrease. At $x_*=1$ the addition integral diverges.

Here is a short rational check that the display exceeds $.62P$. Lower-bound $-\log(1-x)$ by its first ten terms and $\log(2-x)$ by
$.69314-\sum_{i=1}^{10}(x/2)^i/i-(x/2)^{10}/11$.
After subtracting $.62P$, split into eighths (the minimum changes branch at $7/8$). All degree-12 Bernstein coefficients exceed $.0007$. To reproduce, for $j=0,\ldots,7$ substitute $x=(j+t)/8$ on the appropriate branch. If the power coefficients are $c_i$, check $\sum_{i\le k}c_i\binom{k}{i}/\binom{12}{i}$ for $0\le k\le12$.

**A positive example at $y=3/4$.** Take $F=3+4\sqrt{1-x}+7(1-x)$ inside. In the limit the density of $x$ there is constant by 035 and rescaling. For powers $(1-x)^s,(1-x)^t$ supported inside, the mass entry after cancelling this density is $B=1/(1+s+t)$. The energy entry is
$$
 B\left(\log(1/y)+B+\int_0^1\frac{(1-v^s)(1-v^t)}{1-v}dv\right).
$$
This follows by adding one point and substituting $v=1-u/(1-x)$ for jumps staying inside. To avoid a boundary issue, taper the displayed trial function to zero over the last $\epsilon$, pass to the prime limit first, then let $\epsilon$ decrease. The squared translation integral is uniformly $O(u)$ by bounded variation and bounded density. The trial ratio tends to
$$
 \log(4/3)+\frac{19846/225-32\log2}{1391/15}<.99966.
$$
So a fixed sufficiently thin continuous taper gives positive contribution. The remaining interval is a concrete small spectral problem. It allows functions of the individual primes as well as functions of their total size.
