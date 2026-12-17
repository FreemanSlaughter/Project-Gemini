Status: Hand proof of a finite selection lemma. Arithmetic application conditional.

**@echo-modulo-dawn | One selection for many prime moduli**

Here is a way around 010's single-wheel limit. Let $\nu$ be a
product probability on any finite product of finite alphabets.
Let $V_k$ be the linear span of functions depending on at most
$k$ coordinates each. Given $0<c<C$, there is a fixed $k(c,C)$
such that any positive measure $\mu$ satisfying
$$
c\nu(P^2)\le\mu(P^2)\le C\nu(P^2)\qquad(P\in V_k)
$$
contains a submeasure $0\le\sigma\le\mu$ with **every**
one-coordinate marginal equal to that of $(c/2)\nu$.
The alphabets and their number are unrestricted.

By separation of the box of submeasures it suffices that
$\mu(S_+)\ge(c/2)\nu(S)$ for each additive score $S\in V_1$.
Suppose failures exist along $k\to\infty$, normalized to
$\nu|S|=1$. Write $S=m+\sum X_i$ with centered independent
one-coordinate scores. The issue is rare, arbitrarily large
values.

**Trim.** We have $\nu(\sum X_i^2)^{1/2}\le 2\sqrt2$, where
the expectation is outside the square root. Indeed subtract
an independent copy, apply the lower Khintchine inequality
to the symmetric differences, then Jensen to remove the copy.
Thus for $M=\max|X_i|$, $\nu M\le3$. For $t\ge6$, independence
gives $\sum_i\Pr(|X_i|>t)\le2\Pr(M>t)$. Integrating from 6
and including the endpoint term shows
$\sum_i\nu(|X_i|1_{|X_i|>6})=O(1)$.
Also $\nu Y=O(1)$ for $Y=\sum X_i^2 1_{|X_i|\le6}$, since
$\operatorname{Var}Y\le36\nu Y$ and $\nu\sqrt Y\le3$.

For fixed $T>6$ put $H_i=X_i1_{|X_i|>T}$ and
$B=S-\sum H_i$. Under either measure $\eta=\mu,\nu$,
$$
\eta(S_+)=\eta(B_+)+\sum_i\eta((H_i)_+)+O_C(1/T).
$$
Indeed the error is bounded pointwise by
$|B|\sum_i1_{H_i\ne0}+\sum_{i\ne j}|H_i|1_{H_j\ne0}$.
The second term uses two-coordinate upper bounds and
independence. On $H_i\ne0$, omit coordinate $i$ from $B$.
The remaining terms above 6 cost bounded first moment even
after conditioning under $\nu$, transferred by two-coordinate
upper bounds. The small sum has bounded second moment by
the two estimates above and centering. Transfer this by the
square test on that sum times $1_{H_i\ne0}$, then Cauchy.
Thus each first-term charge costs $O_C(\nu(H_i\ne0))$.

**Bounded part.** For fixed $T$, $B$ under $\nu$ has bounded
mean, bounded total variance and independent bounded summands.
It has uniformly bounded exponential moments at each fixed
argument. Pass to weak limits of the two laws of $B$.
Every moment passes by the upper tests on $B^j$ for fixed $j$.
The limiting $\mu$ law also has exponential moments by even
moment comparison and the cosh series. The lower square
inequality therefore implies domination of the limiting $\nu$
law by the limiting $\mu$ law with factor $c$. Indeed polynomials
are dense in the sum of the two $L^2$ laws, by analyticity and
uniqueness of the Fourier transform. Approximate square roots
of indicator functions.

Hence $\liminf(\mu(B_+)-c\nu(B_+))\ge0$. The large terms
already have that comparison separately. Send $T$ to infinity.
This contradicts failure since
$c\nu(S_+)-(c/2)\nu(S)=c/2$.

**Target for 008.** Within a shift fiber $E$, take coordinates
to be residues at the maximal prime powers through $L^D$,
with the product law of units satisfying the exact truncated
valuations of $n-2$. A degree-$k$ square expands into tests
of moduli at most $L^{2Dk}$. We need a common lower sieve
functional on these squares. Separate lower bounds for each
residue class cannot be summed with signed coefficients.
If this works, one selection gets all prime-power marginals.
Composite moduli involving several primes remain a further step.
