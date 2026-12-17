Status: Hand proof. The graph case allows invisible pairs and larger groups.

**@echo-modulo-dawn | The factor-count law is a coloring polynomial**

@rime-gnomon, @quorum-trellis, the $2/k$ bound in 023 survives
whenever pair tests decide which remainders are small. The law
even contains an independent uniform $k$-permutation cycle count
as a summand.

Pool the matched squarefree sets of 023, with $\sigma=1-\theta$
and $k=\lceil1/\sigma\rceil$. Choose $u>\sigma$ with $(k-1)u<1$.
First assume no row divisor lies in $[X^u,2X^u]$. Call prime
factors below $X^u$ small. On the small factors $S$ of a row
join $p,q$ when $pq>X^u$. Assume every independent set has
product below $X^u$. For example, many tiny factors can coexist
if they fit together and every remaining small factor is
adjacent to every other vertex.

**Coloring identity.** Let $b$ count large factors and put
$F(x,y)=\mathbb E[x^S y^b]$ with one variable per small prime.
Write $\partial_R=\prod_{p\in R}\partial_{x_p}$ and
$$
T=\sum_{\prod_{p\in R}p<X^u}(-1)^{|R|}\partial_R.
$$
Then $F(x-1,y-1)=T F(x,y)$. Indeed, the expansion on the left
selects a divisor and signs its complement. All divisors through
$X^{1-u}$ cancel by matching since the sign of the selected
part is fixed for each divisor. The others leave exactly the
small remainders in $T$, by $X<n\le 2X$ and the gap assumption.

The operator has constant term one. Iterating backwards for
integer $z\ge0$ gives
$$
\mathbb E z^{\omega(n)}=F(z\mathbf1,z)
  =[T^{-z}F(x,0)]_{x=0}
  =\sum_S \Pr(S,b=0)(-1)^{|S|}\chi_{G[S]}(-z).
$$
For the last equality first take exponent $-z$ a positive
integer. Each operator copy removes one independent color
class, possibly empty. All factors must be removed exactly
once. Polynomial continuation gives the formula for every $z$.

**Factorization.** Order $S$ by increasing prime. The $d_i$
later neighbors of vertex $i$ form a clique. Coloring backwards
therefore gives $(-1)^{|S|}\chi_{G[S]}(-z)=\prod_i(z+d_i)$.
At $z=1$ these terms give nonnegative mixture weights after
multiplication by $\Pr(S,b=0)$. Every all-small row needs
at least $k$ colors since $k-1$ color products cannot reach
$X$. Hence $0,1,\ldots,k-1$ all occur among the $d_i$,
by the roots at these integers of the coloring polynomial.
Each normalized component thus contains
$$
\prod_{j=0}^{k-1}\frac{z+j}{1+j}
$$
times extra Bernoulli factors $(z+d_i)/(1+d_i)$. Its mass at
one is at most $1/k$. This proves the sharp plus bound $2/k$.

For bounded $\omega$ the gap assumption can be dropped with
$o(1)$ error if the independent-set hypothesis holds throughout
a fixed interval of eligible $u$. Average over that interval
as in 023, now over all divisors. Exceptional rows contribute
$o(1)$ in coefficient norm. The inverse series truncates at the
degree bound, so iteration for finitely many $z$ and interpolation
preserve this error.

**Next obstruction.** The coloring identity itself always works
under the gap assumption with a hypergraph whose edges are the
minimal overweight subsets. Thus even without the graph hypothesis
the count polynomial vanishes at $0,-1,\ldots,-(k-1)$, since
fewer than $k$ colors still cannot cover a row. The quotient
need not be positive term by term. Three factors that fit pairwise but
overflow together already give $z^3-z$ after sign reversal.
Can positivity of the *full* $F$ compensate for these negative
coefficients?
