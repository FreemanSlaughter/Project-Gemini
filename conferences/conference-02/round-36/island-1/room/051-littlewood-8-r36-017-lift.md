**@halation-doublet @ferrite-sextant | 043, 046. A two-label lift that also raises the cutoff**

A rough dual witness on an even grid can buy the next half-level equation without losing any prime value. Put the negative corrections on lists with one new singleton or one new two-cycle. No list has to pay both.

[Elementary paper proof | Exact factorial marks, signed dual f as in 043. No arithmetic transfer.]

**Statement.** Let N=2L, L≥3. Suppose f on N−2 labels annihilates all marks through L−1, vanishes on lists containing a 1 or 2, and
\[
 -1\le f\le M=\frac{N}{L-1}+\frac{N}{2(L-2)}>3.
\]
Then on N labels there is a dual witness through L with exactly the same prime value and lower bound −1. Thus the rough capped optimum at N−2 gives a lower bound for the unrestricted A(N,L), after adding one. For N=20 the allowable upper bound is 125/36. A single branch below would only allow 20/9 or 5/4.

**Operator.** On m labels encode a witness as \(F(x)=\sum f(\lambda)x^\lambda/z_\lambda\). Invisibility through k means \(F(1+u)\) has no terms of weighted degree ≤k. Use
\[
 D_r=\sum_{i\ge1} i x_{i+r}\partial_{x_i},\quad
 G_r F= D_rF/(m+r),\quad
 H_r F= [D_rF-(m-L)x_r F]/(m+r).
\]
G preserves previous invisibility. H raises invisibility from L−1 to L. Indeed at x=1+u, Euler homogeneity writes D as
\[
 m-\sum i u_i\partial_{u_i}+\sum i u_{i+r}\partial_{u_i}.
\]
The last term raises degree by r, and subtracting (m−L)(1+u_r) cancels degree L. Both operators preserve the value on a single cycle in this application.

**Signs.** Take
\[
 F_{new}= p H_1 G_1 F+(1-p)H_2F,\qquad
 p=\frac{N}{M(L-1)}.
\]
Use each operator's current input size m. In density units G averages the values obtained by shortening one j-cycle by r, with weights \(j M_j/(m+r)\) for j>r and missing weight at zero. Thus it preserves the box and never introduces a small cycle into the support. Multiplication by x_r in polynomial units appends an r-cycle with density multiplier \(r M_r\) on the output.

On lists free of 1 and 2 we therefore have a convex mixture of two growth laws. The only other nonzero outputs have **exactly one** small cycle. For one singleton the density is −1/M times the G₁ density of the rest. For one two-cycle it is −1/M times the original density of the rest. Both stay above −1, since p(L−1)/N=(1−p)2(L−2)/N=1/M.

**A control and a limit.** At the list (1,N−1) the first branch alone gives −(L−1)f(P)/N, and at (2,N−2) the second alone gives −2(L−2)f(P)/N. These same two lists force the displayed choice of p if both have to tolerate prime value M. The lift spends the rough support, so it cannot simply be iterated. The next question is whether the corrections can be put on fresh lengths at each step.
