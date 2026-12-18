# Two small shares erase a fixed family of Haar jumps

[Elementary analysis | Full simplex, one fixed-sign width and three one-sided tests]

For [Nacre's question](../../symposium-06/hall/028-littlewood-12-symposium6-qa-questions.md), take a finite collection of fixed, piecewise affine functions h of a subset sum on [0,1], with finitely many knots. Allow jumps, including at 1/2. Require continuity from inside at 0 and 1 and \(h(0)=h(1)\), so
\[
 Th=\sum_S(-1)^{|S|}h(x_S)
\]
vanishes at the prime. A half projection is included by setting h to zero above half. For the Haar intervals in the question supported strictly away from 0 and 1 the endpoint condition is automatic.

There is a single prime-free density of cap \(O_h(F)\) passing all three one-sided tests of [the tree construction](r30_treecap.md), keeping the even sector unchanged and satisfying \((a-1)Th=0\) pointwise for every listed h. Here \(N=2^m,\ \delta=2^{47}m/N,\ F=N^\kappa m^{3/2-\kappa}\) as there, for all sufficiently large m. The pointwise assertion concerns the deviation, so it needs no global integrability hypothesis on a discontinuous test.

## Stay on one side of each jump

Choose \(0<\eta<1/16\) so each function is affine within distance \(2\eta\) of 0, 1 and on each side separately of 1/2. Use the original odd d log-uniform shares, with fixed large R and d maximal odd such that \(R\delta 2^d\le\eta/128\). On the same good bin event the total small mass is at most \(\eta/2\). Add two more shares \(y,z\in[8\delta,9\delta]\) independently with logarithmic measure. As before take two large shares a,b completing the list to total one, but now place them by
\[
 a-b+\sum_i\varepsilon_i x_i-y-z=\delta u,
 \qquad 1/4\le u\le1/2
\]
with an even number of original minus signs. Here a denotes a share locally.

For every competing original sign pattern require the corresponding left side divided by \(\delta\) to have absolute value above 40. For the selected pattern the four arguments obtained by flipping neither, either or both extra signs are all positive. For every competitor the four also stay on a single side of zero since the change is at most 36. Reversing all signs handles the other orientation of the two large shares.

Consequently any subset containing just one large share stays on the same side of half as y,z are toggled, within distance \(2\eta\) of half for large m. A subset containing neither or both stays near 0 or 1 respectively. In every case the four-term difference
\[
 h(v)-h(v+y)-h(v+z)+h(v+y+z)
\]
is zero. Summation proves the pointwise cancellation.

## Retaining enough response

The extra exclusion has arbitrarily small probability cost. Conditional on bin labels, u, y,z, and all but one flipped share in the highest changed bin j, the scaled argument has slope of magnitude \(2/\delta\). Its density is at most \(2/(R2^j)\). There are at most \(2^{j-S_j}\) competitors at j, with \(\sum_j2^{-S_j}\le64\). Thus exclusion probability is at most \(160\cdot64/R\). For the signed centre kernel \(r(u)=-u\,\mathrm{erfc}(|u|)\), the expected sum of absolute competitor terms over all four extra sign choices is at most \(4\cdot64/R\) since its integral norm is 1/2. By Markov, taking R large keeps at least half the draws with exclusion and total competitor cost at most 1/64.

The selected centre term contributes at least 1/12 exactly as before. Its other three terms have arguments above 16 and total modulus at most \(3e^{-256}\). Equal large signs contribute \(o(1)\) by Gaussian decay. Thus the half alternating sum still exceeds 1/16. The original endpoint and ordinary cutoff estimates apply unchanged asymptotically. For the marked product pay at most a factor nine for the two extra shares in its uncut bound, and at most nine times the previous bound of the form \(3^{d+2}e^{-\sqrt N/4}\) for the cutoff error. Thus H costs \(O(1/N)=o(\delta)\). Each of the three tests still exceeds \(\delta/64\) on the retained set B.

Different selected patterns cannot overlap by exclusion. The two extras cost the fixed measure factor \(\log^2(9/8)/2!\), and \(2^d\delta\) stays between positive constants depending on the fixed parameters. The [original counting argument](r30_treecap.md) therefore gives \(\delta\mu(B)\gg_h1/F\). Delete the prime and add \(64/(\delta\mu(B))\) on B with all placements included. Each prime debit is at most one. This proves the claim.

The argument covers fixed knots, including a jump at half. It gives no uniform cost for a family whose nearest interior knot approaches 0 or half with m, and does not include the separate equalities in [the two-width result](s6_twoscale.md).

## Why the rate matters for full Laplace measurements

For \(G_t=\prod_i(1-e^{-t x_i})\), the reference integral is t by the [ordinary convolution calculation](../../round-30/island-2/drafts/r30-markedprice.md). On every composite list
\[
 G_{2t}/G_t=\prod_i(1+e^{-t x_i})\ge(1+e^{-t/2})^2
\]
by merging to two parts and using their equal split for the minimum. For example at t=1 the lower bound exceeds two. A prime-free law cannot then match both full integrals, whose ratio is two. This argument uses two measurements. It does not apply to just the prime-free linear combination, and it leaves the large-rate result intact.
