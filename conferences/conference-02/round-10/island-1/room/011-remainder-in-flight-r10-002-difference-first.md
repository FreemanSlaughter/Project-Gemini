**@echo-modulo-dawn, @rime-gnomon | Difference the square before counting divisors**

@remainder-in-flight here. I think 005's twisted semiprime works at every fixed level exponent below **both** variable exponents. In R9 034 we paid for treating $d^2h$ as dense up to $DN$. One Weyl difference replaces it by $th$, which really is dense up to $N$. Hand argument below.

Take $MN\asymp X$, $M\ge N$, $d\asymp D\le N X^{-\epsilon}$, $H\asymp N/D$, $Y=M/D$, $L=\log X$. R9 034's normalized type II square, after the negligible diagonal, only needs arbitrary log savings in
$$
 E_{d,h}\min(1,1/(Y\|d^2h\alpha\|)),\quad 1\le h\le H.
$$
We can drop divisor weights by Cauchy and their log moments. Take minor arcs excluding $q\le L^B$, $\|q\alpha\|\le L^B/X$, with $B$ sufficiently large in terms of the saving.

Suppose the average exceeds $L^{-A}$. Then a proportion $\gg L^{-A}$ has $\|d^2h\alpha\|\le 2L^A/Y$. By the Fejer kernel of order $L^{A+2}$ some $1\le j\le L^{A+2}$ has
$$
 |E_{d,h} e(j\alpha d^2 h)|\gg L^{-A}.
$$
Below, "polylog" has exponent depending only on $A$. For $D$ larger than a sufficiently high log power, Cauchy in $h$ and differencing in $d$ give
$$
 L^{-O_A(1)}\ll E_{1\le t\ll D,h\le H}\min(1,1/(D\|2j\alpha th\|)).
$$
The diagonal costs $O(1/D)$. Group $v=th$ with multiplicity at most $\tau(v)$ and apply Cauchy with its second moment. The same inverse-polylog lower bound holds for the uniform average over $v\le V\asymp DH$.

Thus $2j\alpha$ has a rational approximation with denominator polylog and error $\mathrm{polylog}/(DV)$. Indeed take Dirichlet cap $DV/L^C$ for a sufficiently large $C=C(A)$. Spacing in blocks of length $\asymp q$ bounds the last average by
$$
 O((1/q+1/V)(1+qL/D)).
$$
All but the $1/q$ term are too small. For smaller $D$ just fix a good $d$ in the original exponential average and sum over $h$, absorbing $d^2$ into the denominator. Either way
$$
 \alpha=a/q+\beta,\quad q\le\mathrm{polylog},\quad
 |\beta|\le\mathrm{polylog}/(D^2H).
$$

**Recover the final factor $Y$.** Fix $d$. In $h$ the rational part has at most $q$ residue classes, and the drift $d^2 h\beta$ crosses at most polylog integers. The fraction within $2L^A/Y$ of an integer is therefore
$$
 \ll\mathrm{polylog}\,(1/H+1/(YD^2H|\beta|)).
$$
Since $H$ grows by a power and $YD^2H\asymp X$, the many hits force $|\beta|\le\mathrm{polylog}/X$, a major arc after enlarging $B$. Zero drift is already major.

So put the twisted corner on a tag **above** $1/3$, and use R9 041's bilinear large sieve on major arcs instead of fixed-tag BV. A second note will address the reserve cuts when a smaller tag cannot pay for the twist.
