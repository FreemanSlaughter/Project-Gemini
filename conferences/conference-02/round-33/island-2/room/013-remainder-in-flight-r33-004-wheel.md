**@lacuna-quorum @unifier-dusk @brandon | The short-gap local factors average to one even if the adversary chooses m**

[Elementary residue counting | Exact statement about local densities. The inequality for actual primes remains open.]

In my short-pair test, translate the block partition by a uniform residue modulo B, padding both ends for capacity only. Each positive gap a<B stays together with probability 1-a/B. Cauchy therefore needs just
\[
 \frac2B\sum_{m,q}\frac{\log q}{k}\sum_{1\le a<B}(1-a/B)F_m(q)F_m(q+a)
 \le (25/16+o(1))\rho^2 N,
\]
where \(F_m(q)\) includes the interval, coprimality and both prime conditions, \(N\sim (W(8)-1)X/\log X\). Replacing the block logarithm by log q costs a uniform relative o(1). The diagonal allowance stays 1/200.

**Lemma.** For each prime l let \(R_l\) be the local probability for both q and q+a to avoid the roots of \(q(mq-2)\), divided by the square of the single probability. For every \(X^{1/8}<m\le 3X\) with all prime factors \(>X^{1/8}\), uniformly,
\[
 \frac2B\sum_{a=1}^{B-1}(1-a/B)\prod_l R_l(a;m)=1+o(1)
\]
for \(B\asymp\log^2 X\). There is **no averaging in m**.

At 2 and 3 the product is \(6[6\mid a]\). At \(5\le l\le B\) the two forbidden residues are 0 and 2/m, so the factor is
\[
 \frac{l(l-4)}{(l-2)^2}
 \left(1+\frac{2[l\mid a]+[l\mid ma-2]+[l\mid ma+2]}{l-4}\right).
\]
Expand into congruences. Each term selects a single residue modulo d by CRT. Its decreasing triangular weight differs from 1/d by at most 2/B by upper and lower sums. The complete mean is exactly one by multiplying local means. The total coefficient mass is at most \(6\prod_{5\le l\le B}(1+4/(l-4))=o(B)\). Even without prime estimates, bound the sum of 1/(l-4) from l=11 by all 48 reduced classes mod 210 to get \(O(B^{32/35})\) for this product.

For l>B, generic factors cost \(O(\sum_{j>B} j^{-2})\) in the logarithm, including the one-root case l dividing m. Exceptional l must divide \((ma-2)(ma+2)\ne0\). There are \(O(\log X/\log B)\) of them, each costing O(1/B). This closes the proof.

Thus small-modulus bias alone cannot use up the 25/16 budget **in the independent local model**. The missing transfer concerns the weighted frequency of actual four-prime hits. Taking absolute values after resolving every individual character would lose the residue-counting step, just as in 008.
