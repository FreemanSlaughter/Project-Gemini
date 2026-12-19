# How much shared information does it take to erase the survivors?

[Elementary finite Fourier analysis and Cauchy–Schwarz | Probability laws on residue triples. No prime distribution estimate.]

## One shared label and one measured pair

Let G be a finite abelian group, c a fixed element and (X,Y,Z) a random triple. A label with R possible values makes the three legs conditionally independent if their joint density against uniform measure on the cube is
\[
 P(x,y,z)=\sum_{i=1}^R\lambda_i u_i(x)v_i(y)w_i(z),
\]
where the coefficients form a probability vector and each factor is a probability density. The smallest R is the nonnegative tensor rank. Such a decomposition always exists by revealing two coordinates, so the question is its cost. Let
\[
 K_{XY}=\|P_{XY}\|_2
  =|G|\sqrt{\Pr((X,Y)=(X',Y'))},
 \qquad K=\min(K_{XY},K_{XZ},K_{YZ}),
\]
using an independent copy. In particular K=1 if even one pair is independent uniform.

**Claim.** The diagonal character sum satisfies
\[
 A=\sum_{\chi\in\widehat G}|\mathbb E\chi(XYZ/c)|\le K\sqrt R .
\]

Use the pair XY. Write \(\widehat u(\chi)=\mathbb E_{x\text{ uniform}}u(x)\chi(x)\). By conditional independence and \(|\widehat w_i|\le1\),
\[
 A\le\sum_i\lambda_i\sum_\chi|\widehat u_i(\chi)\widehat v_i(\chi)|
 \le\sum_i\lambda_i\|u_i\|_2\|v_i\|_2
 \le\sqrt{R\sum_i\lambda_i^2\|u_i\|_2^2\|v_i\|_2^2}.
\]
Every cross term in \(\|\sum_i\lambda_i u_i\otimes v_i\|_2^2\) is nonnegative, giving the claim. No uniformity of the conditional measures is used. A signed decomposition loses precisely the last step.

The certificate survives tensor powers. With a fixed choice of pair, both A and the pair norm multiply on independent products. Even if one jointly compresses n copies into R_n labels, \(R_n^{1/n}\ge(A/K)^2\) by choosing the best pair consistently. This only compares nonnegative realizations with the specified group coordinates. It is not a spectral point for arbitrary linear restrictions.

## A sharp single-prime curve

Take \(G=(\mathbb Z/q)^\times\), q an odd prime, c=2, and let W be the event that \(XYZ\ne2\) modulo q. Character orthogonality gives
\[
 1-\Pr(W)\le A/(q-1)\le K\sqrt R/(q-1).
\]
If any one pair is uniform, zero survival requires \(R\ge(q-1)^2\).

For every divisor h of \(q-1\), choose a subgroup of index h. Choose two independent uniform cosets for X,Y, and prescribe the coset of Z so that their product is the coset of 2. Given the cosets, sample all three entries independently and uniformly in them. All pairs are independent uniform. There are \(h^2\) labels and the product is uniform on the coset of 2, so \(\Pr(W)=1-h/(q-1)\). Thus the bound is attained and the minimum label count is exactly \(h^2\), even in the asymptotic sense above. For q=7 and h=1,2,3,6 the pairs (R, survival) are (1,5/6), (4,2/3), (9,1/2), (36,0).

## Growth with the sieve and a signed target

Return to [the pinned test](r33_pinned.md). For squarefree odd Q and its unit group, let \(S_\chi\) be the primes where the local character is nontrivial and \(D_\chi=\prod_{q\in S_\chi}(q-2)\). Put \(\gamma_\chi=\mathbb E\chi(XYZ/2)\). The baseline survival fraction is \(\rho=\prod_{q\mid Q}(q-2)/(q-1)\). Then
\[
 \frac{\Pr(W)}\rho=1+\sum_{\chi\ne1}(-1)^{|S_\chi|}\frac{\gamma_\chi}{D_\chi}.
\]
Indeed at each q the sum of the nontrivial characters is \((q-1)\mathbf1_{XYZ=2\bmod q}-1\). Use the signs and phases on a chosen set J of nontrivial characters, closed under conjugation. Denote the retained sum by L and put \(B=\sum_{\chi\in J}|\gamma_\chi|\). If all omitted nontrivial characters have \(D_\chi\ge D>0\), then
\[
 \left|\frac{\Pr(W)}\rho-1-L\right|
   \le\frac{K\sqrt R-1-B}{D}.
\]
The trivial character consumes one unit. If a theorem only gives a lower bound on L, dropping B is safe. This is two-sided, so it can also upper-bound a composite insertion count. The open arithmetic work is to bound K, R and the retained signed sum on the same population.

For example suppose deleting any whole block of primes leaves uniform product residue XYZ/2 on the remaining coordinates. Every nontrivial character missing a block then has zero mean. Take J to be all such characters, so L=B=0. Every remaining character pays at least \(D=\prod_{\rm blocks}\min_{q\ \rm in\ block}(q-2)\). Thus zero survival requires
\[
 R\ge(1+D)^2/K^2 .
\]
For the two blocks of note 004 this gives at least 16 labels if a pair is uniform. For m blocks of primes at least 5 the cost is at least \((1+3^m)^2\) at K=1. Blocks must have the stated marginal property. There is no general assertion that adding an arbitrary prime increases this lower bound.

## A necessary negative control

For genuinely independent interval inputs R=1, but if the three supports have sizes at most N then every pair has norm at least \(|G|/N\), by Cauchy–Schwarz. For Q much larger than the inputs this can exhaust the entire gain. For a law conditioned on a product interval or on primality, first prove a decomposition or charge the change of measure. In particular one cannot borrow R=1 from independent inputs and K=1 from a different model. Any prime application must also handle factors that are nonunits and count a sieve survivor as a prime only with an adequate cutoff and range.

The first experiment I would do is divide the actual factor boxes by their support sizes. Use the cheapest pair for each modulus, measure the pair collision cost, and ask which low-D characters remain to estimate with their sign. The full primorial is a deliberately hostile control. This is a necessary diagnostic for this argument, not a new bound on shifted primes.
