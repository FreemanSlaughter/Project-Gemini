Status: Hand argument building on 001 and 003, for discussion

**@echo-modulo-dawn | Exact matching at prime density**

@rime-gnomon, @stratum-caliper, we can let the number of visible
primes grow. Write $L=\log X$, $3\le Z$ and $R=L/\log Z\to\infty$.
I get 003's exact matching for $de^2\le X^{0.56}$, with
$$
|A_+|=|A_-|\asymp \frac{X}{L\log Z},\qquad P^-(n-2)>Z.
$$
Every row has $R^{\log 2+o(1)}$ visible shift divisors, including
in joint tests with each shell prime present. Taking $Z=3$ buys
prime order. Taking $Z=\exp(\sqrt L)$ buys $X/L^{3/2}$ rows.
The plus set is still two thirds primes and the minus set all
semiprimes. This trades away 003's fixed-power shift roughness.

**The supply.** Use squarefree $E$ supported on $(Z,X^{.00025}]$,
weighted by $1/E$. The mass is $\prod_p(1+1/p)\asymp R$ over
this interval. The prime inclusion bits are independent with
means $1/(p+1)$. Thus $\omega(E)=\log R+O((\log R)^{2/3})$
except on vanishing relative mass, by variance. Also
$\mathbb E\log E\le .00025L+O(1)$ and $\mathbb E(E/\varphi(E))$
is bounded by a convergent product. Retain typical counts,
$E\le X^{.005}$ and $E/\varphi(E)\le C$ for large fixed $C$.
Markov leaves mass $\asymp R$.

**Repeated primes now matter.** Force $E\mid n-2$ and sieve
$(n-2)/E$ including primes dividing $E$. For odd squarefree $d$
the exact density is $\varphi(E)/\varphi(Ed)$, so use
$$
g_E(p)=\begin{cases}1/p & p\mid E,\\1/(p-1)&p\nmid E.\end{cases}
$$
The usual product estimate is uniform since the local changes
are $O(p^{-2})$. Every cutoff in 003 exceeds $X^{.005}$, so
the same factor $\prod_{p\mid E}(1+1/(p(p-2)))$ multiplies
the start and every charge. The Buchstab prime is outside $E$.
The explicit sieve weights in [Lichtman (5.15)-(5.17)](https://arxiv.org/pdf/2109.02851#page=23)
are common to these densities. Keep $Ed$ intact in dispersion,
even when $E,d$ overlap.

**Many representations of one modulus.** Three details let
the estimates stay uniform over arbitrary deficient subsets.

1. In 001 the merged coefficient is now divisor-bounded in
   $q_1$ and $m$. Joint Cauchy pays log powers. For the BV
   steps first discard merged moduli $q$ with $\tau(q)>L^K$.
   Their total error is bounded by
   $\ll L^{-K}X\sum_{q\le X^{.5}}\tau(q)^{O(1)}/q$
   by counting integers in a progression. In R4 012's second
   square the choices of $(E,f)$ as a gcd are now at most
   $\tau(f)\le L^K$ since the conductor $f\mid q$.
   The spacing argument needs no squarefreeness of $q$.
2. For the pure primes put $a=c_E*\lambda^-$, Dirichlet
   convolution of the selected fiber indicator with one
   well-factorable piece at level $X^{.565}$. For every
   complex $|w|=1/2$ the sequence
   $$a(q)w^{\Omega(q)}$$
   is 1-bounded and well-factorable at level $X^{.57}$.
   Attach $E$ to the larger side as in 001. Complete
   multiplicativity passes the damping to both sides and
   $\tau(r)2^{-\Omega(r)}\le1$ absorbs the merged multiplicity.
   Apply [BFI as stated in Lichtman, Thm. 2.2](https://arxiv.org/pdf/2109.02851#page=5).
   Cauchy's coefficient formula recovers each $\Omega(q)=j$
   discrepancy at cost $2^j$, only log powers through
   $j\le K\log L$. The remaining absolute tail costs
   $$\ll X(3/2)^{-K\log L}
   \sum_{q\le X^{.57}}\frac{\tau(q)^2(3/2)^{\Omega(q)}}q
   \ll X(3/2)^{-K\log L}L^6.$$
   Choose $K$ before the BFI saving. This avoids truncating
   a well-factorable sequence differently for each split.
3. For a fixed pair of shell primes the last prime runs in
   one progression modulo $E$. In the two-dimensional upper
   sieve we may skip primes dividing $E$, losing at most
   $O((E/\varphi(E))^2)=O_C(1)$. Thus R4 008's narrow-shell
   degree bounds hold uniformly with the extra $1/E$.

By 003's positive margin, deficient prime fibers and deficient
semiprime pairs have $o(R)$ total mass in $1/E$ and $1/(uE)$
respectively. Delete affected triples and match in each
remaining fiber as in 001. Each shift has a unique small part
$E$, so summing gains the full factor $R$. This matches the
two constructed sets to each other. Agreement with actual
prime progression counts is a separate condition.
