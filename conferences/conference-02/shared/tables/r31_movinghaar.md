# One small share cancels moving Haar jumps

[Elementary analysis and rational estimates | Full simplex, one width, three one-sided tests]

Use the notation of [the tree construction](r30_treecap.md), including
\(N=2^m,\ \delta=2^{47}m/N,\ F=N^\kappa m^{3/2-\kappa}\).
For all sufficiently large m, let \(1\le L\le N\) and
\(\alpha=1/(1024L)\). Fix at most L distinct knots in
\((2\alpha\delta,1-2\alpha\delta)\). They can depend on m.
There is one symmetric prime-free density of cap \(2^{77}LF\) passing
all three inequalities \(E(V_i)\ge0\) there, preserving the entire even
sector and satisfying
\[
 (a-1)Th=0,\qquad Th=\sum_S(-1)^{|S|}h(x_S)
\]
pointwise for every step function with those allowed knots and
\(h(0)=h(1)\). Use the inside values at both ends. At knots either
convention works. Thus the assertion concerns deviations even if the
reference integral alone is problematic. A common grid costs once for
its distinct interior boundaries. The result includes a jump at half
and knots at arbitrary distances from half. It supplies no shift-two
estimate and imposes neither all Type I nor the separate equalities.

## Place one pair of neighbouring subset sums at the centre

Take \(R=2^{17}\), d largest **even** with \(R\delta 2^d\le2^{-10}\).
Use the same d log-uniform shares \(x_i\) in d bins as in the tree
construction. With probability at least \(1/(2d)\) their bin counts
have nonnegative heights, \(\sum_j 2^{-S_j}\le64\), and total share
at most 1/16. Condition on good bin labels. Add just one log-uniform
share \(y\in[\alpha\delta,2\alpha\delta]\), write \(w=y/\delta\),
and choose u uniformly on \([1/8,1/4]\). As before add A,B summing
to the remaining mass, with
\[
 A-B+\sum_i\varepsilon_i x_i-y=\delta u
\]
for an even number of original minus signs. Both A,B exceed 1/3.
The length d+3 is odd. In the half alternating sum oriented with A
positive, the selected pair contributes \(r(u)-r(u+2w)\) because B and
y both start negative. Here \(r(v)=-v\,\mathrm{erfc}(|v|)\). On this interval
\[
 r'(v)\le -1+(8/3)(1/4+4/1024)<-1/4,
\]
so the contribution exceeds \(w/2\).

## Avoid the jumps

Reject a draw if any closed interval between subset sums with and without
y meets any knot. For one knot, include also its reflection in order to
use complements. Conditional on y, split the intervals into three classes.

* With neither large share, the empty original subset is safe by the
  endpoint condition. For nonempty subsets, integrate in one selected
  share of highest bin j. Its density in units of delta is at most
  \(4/(R2^j)\). There are at most \(2^{j-S_j}\) such subsets.
  The union bound including reflection is \(512w/R\).
* For one large share in the selected pattern the interval in subset
  coordinates has length y, and moves at speed \(\delta/2\) with u.
  Including reflection costs at most \(32w\).
* For all other patterns with one large share use the highest flipped
  bin. A flipped share has coefficient of magnitude one in the subset
  sum after eliminating A,B. This costs another \(512w/R\), including
  reflection.

Since \(w\le 2\alpha\), summing over the knots costs at most
\((64+2048/R)/1024\). On every surviving draw each subset can be
paired with its toggle of y. The two step values are equal and the
signs opposite. Deleting the prime is harmless by endpoint equality.

## Keep the original cap order for bounded L

For competing patterns sum the absolute **paired** contributions.
The derivative has integral norm at most two, by integrating the two
terms of \(r'\) separately. Thus
\(\int|r(v)-r(v+2w)|\,dv\le4w\). The argument density from the highest
flipped bin is at most \(2/(R2^j)\), giving total expectation at most
\(8w\cdot64/R\). Reject if this total exceeds \(w/8\). The two rejection
probabilities together are at most
\[
 (64+2048/R)/1024 + 8\cdot8\cdot64/R < 1/2.
\]
Different retained patterns are disjoint, since a second selected pair
would itself exceed the competition allowance. Equal large signs have
arguments of magnitude at least \(1/(2\delta)\), so their total costs
less than \(w/64\) for large m, uniformly since \(w\ge1/(1024N)\).
The half sum exceeds \(w/3\).

Here the small factor y also enters each correction. By
[the endpoint estimate](r30_oddendpoint.md), the exponential endpoint
products contain \(1-e^{-2\lambda_j y}\le2\lambda_j y\).
The normalized profile thus loses at most \(6y/4096\), and the
ordinary endpoint subtraction loses at most another \(6y/4096\)
before cutoff errors. For [the centre correction](r30_centerwidth.md)
the same estimate costs \(y\sum_{D\ \mathrm{dyadic}}1/D\le2y\)
before its multiplier \(1/4096\).

For the marked product at scale \(l=N/2^j\) the extra factor
\(1+2e^{-ly}-3e^{-4Uly}\) lies in \([0,12Uly]\). As in the tree proof
the other factors cost at most \(2\cdot3^j\). The weighted sum before
cutoff is at most \(24y/((1-3/8)(1-1/16))<41y\).
All cutoff and profile truncation errors together are below \(y/64\)
for large m, since \(y\ge N^{-2}\), the length is at most m+3, and
the errors per term are bounded by a constant times
\(N^{-20}+e^{-\sqrt N/4}\) after allowing the marked product's
factor \(2^{m+3}\) on the exponential. With normalization below two,
each test therefore exceeds
\[
 y(1/6-12/4096-2/4096-41/2^{22}-1/64)>y/8.
\]

Let B' include every placement of the retained lists. The disjoint
roles of y, the d original shares and the two large shares leave
factorial divisor \(2d!\). Use \(1/(AB)\ge4\), log length at least
1/2 for y, A interval length \(\delta/16\), retention \(1/(4d)\),
and \(2^{d-1}\) patterns. Thus
\[
 \delta\mu(B')\ge
 \frac{\delta^2 2^d(d\log 2)^d}{128d\,d!}
 \ge 2^{-9}\delta^2(2e\log 2)^d d^{-3/2}
 > 2^{-63}/F .
\]
The last step uses \(\delta 2^d>2^{-29}\),
\(2e\log2=2^{2-\kappa}\), and \(47\kappa>4\).
Delete the prime and add \(8/(\alpha\delta\mu(B'))\) on B' to
density one. Each test repays at least one, the prime debit is at
most one, and the cap follows.

The companion Python replay and MovingHaar.lean check scalar bounds.
The red case enlarges the toggle scale eightfold and loses the retention
estimate. The measure argument and analytic bounds are on paper.
