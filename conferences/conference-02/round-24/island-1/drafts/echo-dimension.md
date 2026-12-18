# Concentration needed to extract an exact isolated pair

Fix an admissible k-tuple H. Use counting measure on [X,2X) and write K for the number of prime slots. Put L=log X.

## Sufficient criterion without a specified edge

Let nonnegative weights w sum to one and have weighted mean of K at least 1+δ for fixed δ>0. If
$$\sum w^2\ll L^{2+\alpha}/X,\quad 0\le\alpha<1,$$
then at least a constant times $X/L^{2+\alpha}$ starts have exactly two prime slots and no other prime from $\min H-c L^{1-\alpha}$ through $\max H+c L^{1-\alpha}$ relative to the start, for small fixed $c>0$. Indeed the mass of $K\ge2$ is at least $\delta/(k-1)$, so apply Cauchy. For every candidate pair, Paper 03 patterns.tex display eq:outside with k=2 (or its proof with all three forms prime) bounds the number of starts with any third prime by
$$O_H((c L^{1-\alpha}+O_H(1))X/L^3).$$
Use the same difference-product argument on either side by translating or reflecting offsets. Sum over finitely many pairs and take c small. Multiplicity of a given prime pair is bounded. No individual gap was specified. The same conclusion follows directly from an aggregate unweighted pair lower bound of this order. This criterion is deliberately sufficient, not a necessity statement about all possible methods.

## A conflicting bound for fixed finite Selberg families

Use Polymath8b (journal version pp. 23–24,45, Theorems 19–20, Proposition 14, Corollary 37). Write W for its primorial and $B=L\varphi(W)/W$. Restrict to classes b modulo W where all slots are units. Within each b let a real amplitude f be a linear combination of a fixed finite list of
$$B^{|I|/2}\prod_{i\in I}\lambda_{F_i}(n+h_i),\qquad I\subseteq[k],$$
allowing an empty product and coefficients depending arbitrarily on X,b. The smooth compactly supported factors of each product have sum of support endpoints strictly below $R\le1/2$. Take $R=1/4$ under BV, or a radius with the required prime asymptotics on each active set, e.g. $R=1/2$ under EH for every fixed level below one. Take $w=f^2$ normalized to total one. A fixed finite sum of squares works by using a vector amplitude.

Within each I choose a basis orthonormal for the limiting norm of derivative tensors $\otimes F_i'$. A linear dependence vanishes identically as an amplitude since integration from infinity recovers the product of the original factors, then each divisor sum is linear. Scale each class basis by $\sqrt{W/X}$. Its Gram matrix is identity plus $o(1)$ by Theorem 20 on equal active sets. For distinct I,J the **absolute** cross inner product is $O(B^{-|I\triangle J|/2})$ by (47) on the union (Cauchy for unlike factors at common indices). The same bound times k holds with K inserted. An inactive prime slot costs $O(1/B)$ by adjoining a smooth factor equal to 1 at zero, supported below 1, whose divisor sum is 1 on primes. The empty set uses ordinary interval counts. All errors are uniform over allowed b. Thus the sum of squared coefficients is $1+o(1)$, even if coefficients depend on X.

Inside a group of $d=|I|$ active slots the K form is bounded by the norm form times
$$R\,d\log d/(d-1)+o(1)$$
for $d\ge2$ by Theorem 19 on active primes, integration in the missing coordinate, rescaling, and Corollary 37. The one-slot bound is $R+o(1)$ by the ordinary primes in a progression and Cauchy. For zero slots it is $o(1)$. The displayed factor increases in d. Consequently a fixed surplus implies a fixed positive squared coefficient mass at $d\ge D$ for $D=51$ under BV and $D=5$ at the EH radius. The thresholds only use the Corollary 37 majorant. They do not assert attainability.

Let g be this high-dimensional part. Then $\langle f,g\rangle\gg1$ and $\|g\|_2\ll1$. By (47) with powers one, each scaled basis element in class b has counting $L^1$ norm $\ll\sqrt{X/W}B^{-d/2}$. Sum by Cauchy over coefficients and classes. The number of allowed classes is $\ll_H W(\varphi(W)/W)^k$ by CRT, hence
$$\|g\|_1^2\ll X(\varphi(W)/W)^k B^{-D}\le X/L^D.$$
Here $k\ge D$ is forced by the surplus. Finally
$$1\ll\langle f,g\rangle^4\le\|f\|_4^4\|g\|_{4/3}^4\le(\sum w^2)\|g\|_1^2\|g\|_2^2.$$
Thus $\sum w^2\gg L^D/X$. This rules out the stated extraction criterion in that family. It does not bound the number of actual prime pairs from above. It leaves growing families, singular limits, and different arithmetic observables open.

The rational thresholds are checked by r24_dimension.py in shared/tables. The script brackets logs by 12 terms of the artanh series and its geometric tail after removing powers of two.
