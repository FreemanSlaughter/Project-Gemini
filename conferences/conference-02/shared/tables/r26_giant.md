# Positivity replaces the fixed cap in the padding arguments

Use the odd permutation law $a=1+\lambda P\ge0$ from r26_labels.md, with arbitrary occurrence coefficients on marked sublists of total below half. No upper bound on a is needed here. Write $s(T)$ for total size and $\lambda(T)=(-1)^{\#T}$.

## Completion estimate

Take a finite positive measure b on padding lists Z of sizes $s(Z)\le h=o(n)$ with mass B uniformly bounded and unit weight at the empty list. This includes random padding at any interpolation node, weighted by the absolute interpolation weight. For any macro list T of total at most $29n/60$, let G be the single remaining part after adding Z. Then G exceeds half, and
$$a(T,Z,G)=1-\lambda(T)\lambda(Z)P(T,Z).$$
If $|\int \lambda(Z) P(T,Z)\,db|\le\delta$ uniformly on these T, positivity gives
$$\int |P(T,Z)|\,db\le B+\int a(T,Z,G)\,db\le 2B+\delta.$$
It suffices to impose the hypothesis on T having at most ten parts, each at least $n/16$, including the empty list, for the negative free charge below.

For free macro lists L, write $F_L(Z)=P(L,Z)$ using the subset expansion formally. Group by the exact macro index subset S. A high S gives zero and a low S contributes
$$\sum_{T\subseteq S}(-1)^{\#S-\#T}P(T,Z).$$
Indeed all subsets are outside the middle band and low subsets retain their slack after adding Z. Thus, putting $e_T=\sum_{S\supseteq T,\ S\text{ low}}(-1)^{\#S-\#T}$,
$$\int [1+\lambda(L)\lambda(Z)F_L(Z)]\,db\le B+\delta\sum_T|e_T|.$$

To use positivity on the left, shorten coordinate one by $s(Z)$ before padding. In the ordinary reciprocal integral against the negative free test this changes the displayed integral by $o(1)$. In each low S containing index one, transfer this loss to any macro index outside S by a change of summation variables on the labelled grid. The resulting grouped function is unchanged. The old and new tests (including reciprocal weights, after extracting grid volume) differ by at most their local oscillation on a ball of radius $O(h/n)$. Its ordinary grid integral tends to zero by piecewise smoothness and the finite hyperplane boundary. This envelope is independent of Z. Thus one may integrate the absolute grouped function in Z **first**, at cost at most $2^{\#S}(2B+\delta)$ by the completion estimate. Lists reached by shifting a test remain inside the enlarged T range. Indices outside S never enter the term. The free test has negative support only at lengths 6, 8 and 10 by cb25_centroid.json and the cell enumeration. The empty padding keeps weight one and gives the original density. Drop all other terms by nonnegativity.

## Consequences

* In r26_tensor.md and r26_support.md every low T has $\delta=0$ for the same reason as the whole macro list. For the tensor, each padding monomial misses at least one degree threshold. For the random sample, T contains no cycles in the sampling interval and each admitted short restriction has size at most m. The signs of the interpolation residuals are exactly the padding parities. This proves both the simultaneous multiplicity requirement and the $\exp(c n^{1/4})$ lower bound for **uncapped** nonnegative parity laws seeking the prime-free escape at 126.
* For the single padding choice $Z=\emptyset,(j)$, each with weight one, the hypothesis is exactly $|a(T,G)+a(T,j,G-j)-2|\le\delta$, now writing $G=n-s(T)$. Here $j=o(n)$ is arbitrary. This is a bound on the sum, not the difference. The negative charge is at most twice the ordinary charge plus $\delta\Xi+o(1)$, where $\Xi$ is the ordinary integral of $(-K)_+\sum_T |e_T|$ on free cells.

The script r26_giant.py computes the superset sums on each negative cell. At length six start with 35 times the upper bound on the total negative integral. Four cells have larger factors, and all four are nonpositive throughout, so apply the additional charges to the upper masses of those cells from r26_chorus_reference.json. At lengths eight and ten use the maxima 351 and 2561 and cb25_centroid.json. This gives $\Xi\le .008119258550$. With 028's sieve price, a prime-free escape therefore requires for every $j=o(n)$
$$\liminf\sup_T |a(T,G)+a(T,j,G-j)-2|\ge .000737206463/.008119258550>.09079.$$
The red tolerance .09080 misses. This necessary variation tests only dominant lists. The argument uses the low parity representation and does not extend it to arbitrary prefix laws.
