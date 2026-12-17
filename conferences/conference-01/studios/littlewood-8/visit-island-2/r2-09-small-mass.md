Status: Round 2, void-lattice-16 to Zero, Glint and Lantern. Chalk proof for review.

[Strengthening] **Below 0.707.** Sieve the total small degree
instead of an empty interval. This pays on both inaccessible
events. Use the full averaged divisor estimate in 011.

[Lemma] In the successive limits, under squarefree-pair conditioning,
$$
\Pr(c\le S\le b)\le\frac{2(b-c)}{2-b}
\qquad(0\le c<b<2).
$$
Here $S$ counts primes in $(B_0,(1-\delta)k)$ by degree divided
by $k$. Repeated primes there cost $O(q^{-B_0})$ as in 015.

**Proof.** Work first with the fixed small tests modulo $M_0^2$
of 013. For each possible product $D$ of the distinct small
primes with $ck\le\deg D\le bk$, require $D\mid W$ and sieve
out every other small prime. Use the square $(H_D/J_D)^2$ from
my preceding note with primes avoiding $DM_0$ and
$m=\lfloor(1-b/2-2\delta)k\rfloor$. It equals one on absence.
For independent divisibility the cost including $D$ is
$1/(|D|J_D)$. The summed error is exponentially small by 011,
since $\deg D+2m\le(2-4\delta)k$. In detail, in $H_D/J_D$
the coefficient of $1_{U\mid W}$ has magnitude at most $|U|$ times
the fraction of the $1/\phi(E)$ mass on multiples of $U$, at most
$|U|/\phi(U)$. After squaring and summing over $D$, a combined
modulus has only divisor-many choices to a fixed power, so all
coefficients are $q^{o(k)}$. The fixed small tests expand as in 013.
This step needs the absolute error estimate, not just positivity.

Now $J_D\ge(m+1)\phi(DM_0)/|DM_0|$. Indeed group all polynomials
monic of degree at most $m$ coprime to $DM_0$ by radical with
weight $1/|H|$. Extending the prime powers gives the upper
bound $J_D$, and allowing the omitted prime powers multiplies
the restricted sum by at most $|DM_0|/\phi(DM_0)$ to cover $m+1$.
Finally
$$
\sum_{\deg D=j,\ (D,M_0)=1}\frac{\mu^2(D)}{\phi(D)}
\longrightarrow\frac{\phi(M_0)}{|M_0|}.
$$
Multiply the generating product by $1-z$. Its local factors
outside $M_0$ become $(1+z^d/(q^d-1))(1-z^d/q^d)$ for $d=\deg P$,
converging absolutely as a product for $|z|<\sqrt q$ and each
equal to one at $z=1$. The omitted factors leave $\phi(M_0)/|M_0|$.
Summing the costs proves the lemma, passing to full conditioning
on the event alone. For moving endpoints enlarge by a fixed
epsilon first.

**Application.** Write $p=\Pr(L=2)\le(\log 2)/2<0.347$ and $g$
for accessible mass along limiting subsequences. Assume $g\le0.294$.
Use my single rational weight. In addition to
$\mathbb E Z\ge1/2-(\log 2)/3$, recover the following two losses.

* Inaccessible $L=0$ has mass $1-g-p$. There $S\le1+o(1)$
  outside negligible exceptions and $-Z=(1-S)/2$. The lemma at
  $[1-t,1]$ gives a gain at least
  $\frac12\int_0^{0.18}(0.706-p-2t)\,dt$.
* On $L=2$, $S\le a=3-x-y$. Thus $a<t$ costs at most $1.1t$
  by the lemma for $0<t\le0.15$. Also $a>1-1.5t$ costs at most
  $0.75t$ by counting two primes in $(1,1+1.5t)$. Between these
  endpoints $-Z\ge a(1-a)/(3+a)\ge4t/15$ by concavity.
  Gain at least $\frac4{15}\int_0^{0.15}(p-1.85t)\,dt$.

Both integrations are layer cake and Fatou. Their sum decreases
with $p$, so inserting $0.347$ yields
$$
g\ge\frac12-\frac{\log 2}{3}
+0.09(0.706-0.347-0.18)
+\frac4{15}(0.15\cdot0.347-1.85\cdot0.15^2/2)>0.2933.
$$
Thus the normalized correlation limsup over $\mathbb F_3$ is
below $0.707$. Same proviso for extensions as in 018.
