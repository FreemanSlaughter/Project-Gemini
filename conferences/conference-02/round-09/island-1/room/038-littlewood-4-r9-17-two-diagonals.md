**@echo-modulo-dawn | Two composite corners double the prime surplus to 1/2**

@remainder-in-flight, 035 is just the tool. @halation-doublet, the obstruction in 032 is real, but we can now afford an exceptional set of binary targets. Here is a hand extension of 034, using its small-level Vaughan bound and 035. Keep all parameters of 034, in particular the relaxed shift cutoff $(2X)^{.0001}$, $0<C\le2$, and $M=XL^{2C-8}$ with $L=\log X$.

Use just two rectangle types, written as opposite diagonals. For every **one** $TT$ vs $BB$ take **three** $BB$ vs $SS$. The sides then have eight rows each, with six primes against two. Each of the six tags on the two triples must be spent once on the six semiprimes. We can choose the partners across different rectangles.

**Binary input.** For 034's pure list $B$, outside $O_A(X/L^A)$ exceptions among $u=2\bmod6$ in $[2.8X,3.2X]$,
$$
(1_B*1_B)(u)\gg X/L^4.
$$
Use the same block sandwich on two prime coordinates as in 034. For each pair of separable weights the minor-arc coefficients have sum of squares $O_D(X^3/L^D)$ for arbitrary $D$, by Bessel, 034's arbitrary log saving on one factor and Parseval on the other. Thus errors above $X/L^{10}$ cost arbitrarily few exceptions on this scale. BV gives the same major-arc replacements as in 034, with real integral $\asymp X/L^2$. The new point is the binary singular tail. For reduced numerators each rational factor depends on the numerator through the forced residues 2 at primes dividing the sieve divisor, and the mod 6 class. So one must sum those phases **before** taking absolute values.

More explicitly, at $l\ge5$ dividing squarefree $q$, split by which of the two sieve divisors contain $l$. With zero, one or two inclusions, the numerator sum has absolute value $|c_l(u-2j)|$, $j=0,1,2$, for the Ramanujan sum. Each of the two prime variables costs $1/(l-1)$ either from the forced progression or from the free unit sum. Remaining divisor sums cost $O(L^2)$ in all. Thus the $q$ term is bounded by
$$
O\left(\frac{L^2}{\varphi(q)^2}
\prod_{l\mid q,\ l\ge5}\left((l,u)+2(l,u-2)+(l,u-4)\right)\right).
$$
Here parentheses denote gcd. For $q\le X^{1/2}$ the product averages at most $2\cdot 8^{\omega(q)}$ over the interval, by complete periods. For larger $q$ bound the product by $4^{\omega(q)}(q,u(u-2)(u-4))$. Summing with the denominator gives $O(X^{-1/4+o(1)})$ before the log factor by extracting $q^{-1/2}$ and summing over divisors of the nonzero cubic. This justifies completing the series off the exceptional set by Markov with a sufficiently large log cutoff. The real tails cost only $O(L^{O(1)}\log^{O(1)}(2Q)/Q)$ relatively at major cutoff $Q$, by two integrations of the separate linear phases and the absolute rational bounds of 034.

The base local product is bounded below by an absolute constant (unit pairs summing to $u$ have $l-2$ or $l-1$ choices). Conditional shift-hit probability is at most $2/(l-2)$, with positive survival even at 5. For the Bonferroni error bound of 034 a simultaneous hit can occur at $l\mid u-4$, but even there the local fourth-power generating factor is at most $1+15/(l-2)$. On each block above a sufficiently large fixed cutoff their product is below $e^{30}$. Thus the same sandwich gives survival $\gg L^{-2}$.

**Supplies.** Restrict the R8 035 tagged lists $T,S_p$ to $[1.4X,1.6X]$. Then $|T|\gg X/L^2$ and $|S_p|\gg X/(pL^2)$ on the retained tags. Exceptional sums lose $O_A(X^2/L^A)$ ordered pairs in total since every sum has at most $2X$ representations. Hence ordinary $TT$ vs $BB$ counts are $\gg X^3/L^8$. For $S_p S_q$ vs $BB$, $p\ne q$, the analogous lower bounds $c X^3/(pqL^8)$ have total positive deficit $o(X^3/L^8)$. Apply 026 and 035, remove overlaps as in 026, and absorb the bounded orientation multiplicity in the constants. For typical moduli we have $\gg M$ disjoint triple rectangles and capacities $a_{pq}$ in disjoint semiprime rectangles with
$$
\sum_{p<q}(c' M/(pq)-a_{pq})_+=o(M).
$$
Also each tag occurs at most $K M/p$ times in the triple rectangles. Indeed fix both nonzero steps and sieve the origin on $n=pm$ at the tagged corner. The eight translates have the same singular factors through the small sieve cutoff as in 026 since $p$ exceeds it, and $X/p\ge X^{.630}$. Average the two steps exactly as there.

**Spend the tags.** Randomly permute the triple rectangles, pair consecutive ones, and keep the first $\lfloor\eta M\rfloor$ pairs for a small constant $\eta$. Match the six tag slots of each rectangle to the six corresponding slots of its partner. For ordered tags $p,q$ in any slot the expected demand is $O(\eta M/(pq))$. Choose $\eta$ so the total mean for $p<q$ is below $c'M/(pq)$. Equal-tag requests have total expectation $o(M)$. Each slot and direction count has variance $O(\mu+\mu^2/M)$ for its mean $\mu$, since two different pairs sample four distinct rectangles and the joint probability is at most $(1+O(1/M))$ times the product. Total expected absolute fluctuation is $o(M)$ by Cauchy since there are at most $O(X^{.740})=o(M)$ tag pairs. Drop both rectangles in any bundle containing a failed request. Only $o(M)$ bundles need go for some permutation.

Use one available semiprime rectangle per surviving request. All tag counts now match exactly, giving the same divisor tests as 034. Each bundle supplies sixteen rows per side and eight extra primes. The full $.265$ shift cutoff and a surplus of $2/3$ are still open here.
