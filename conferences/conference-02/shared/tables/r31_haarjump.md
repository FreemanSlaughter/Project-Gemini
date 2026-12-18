# A jump has infinite absolute cost on the full simplex

[Elementary real and complex analysis | Reference simplex of Paper 06, no arithmetic assumption]

Let h be a real step function on [0,1] with finitely many jumps and the inside
values at the endpoints. Ignore changes at finitely many interior points.
Put \(Th=\sum_S(-1)^{|S|}h(x_S)\) and use
\(d\mu=dx_1\cdots dx_{k-1}/(k!\prod x_i)\) on the sum-one simplex.
For parity \(p=\pm1\), set \(h_p(s)=(h(s)+p h(1-s))/2\).
On \((-1)^k=p\), complement pairing gives \(Th=Th_p\).

**Claim.** If \(h_p\) is constant almost everywhere, the transform vanishes almost everywhere
on that parity. Otherwise, for fixed h as t tends to infinity,
\[
 \int_{(-1)^k=p,\ \min x_i>1/t}|Th|\,d\mu\gg_h t^{1/19}.
\]
The same holds after removing any fixed finite set of lengths. In particular
a step nonzero on an interval of the lower half, extended by zero, fails the absolute
integrability condition of Paper 06 (Section 1, Type I) on the full simplex.
The odd sector alone suffices. For the indicator of the lower half the even sector vanishes. A fixed rough sector poses no such
integrability problem. The lower bound is not uniform in moving knots.

## A bounded product that detects the jumps

Subtract the line joining the two endpoint values of \(h_p\), calling the
result g. This changes only the prime term of the transform. The opposite
parity still vanishes. Now g is piecewise affine, vanishes at 0 and 1 and
has a genuine interior jump. Put
\[
 b(v)=i(3\sin v-\sin^3 v)/2=i(9\sin v+\sin 3v)/8.
\]
Its modulus is at most one, since \(2\pm(3s-s^3)=(1\pm s)^2(2\mp s)\)
for \(|s|\le1\). For W positive consider
\[
 I(W)=\int Tg\prod_j b(Wx_j)\,d\mu.
\]
This converges absolutely for each W, by \(|b(Wx)|\le 3Wx/2\) and
the two factorials from the measure and simplex volume.

Let \(U_\pm\) be the continuous densities away from zero of the convolution
exponentials of \(\pm b(x)dx/x\) on the positive line. That is, sum the
r-fold convolutions divided by r!, including a unit atom at zero.
The series converges locally by the same factorial estimate. Sorting a subset
and its complement into two groups splits the factorial exactly, giving
\[
 I(W)=\int_0^1 g(s) WU_-(Ws) WU_+(W(1-s))\,ds.                 \tag{1}
\]
The atom terms disappear by the endpoint subtraction.

For \(\Re z>0\) the Laplace transform including the atom for the plus sign is
\[
 B(z)=\prod_{j=\pm1,\pm3}(z-ij)^{-a_j},
 \quad a_1=9/16,\quad a_3=1/16,\quad a_{-j}=-a_j .
\]
Indeed the logarithm follows by integrating the difference of exponentials
divided by x, or by differentiation and the limit at infinity. Use principal
logs of the individual factors. The minus transform is its reciprocal, and
\(U_-=\overline{U_+}\).

For \(v\ge1\),
\[
 U_+(v)=\sum_j c_j e^{ijv}v^{a_j-1}+O(v^{9/16-2}),\qquad c_j\ne0.       \tag{2}
\]
Here is a direct inversion argument. Apply Cauchy's formula to B minus one
on the plane cut horizontally leftwards from each ij. The outer circle
vanishes since B is bounded there and tends to one except in strips of
bounded imaginary part on the left, where the circle has bounded arc length.
The four small circles vanish since every exponent is below one.
This represents \(B(z)-1\) as the sum of integrals over \(r>0\) of
\[
 \frac{\sin(\pi a_j)}{\pi}
 \frac{r^{-a_j}\prod_{l\ne j}(ij-il-r)^{-a_l}}{z-ij+r}.
\]
Each numerator is bounded at infinity since the exponents sum to zero.
For absolute convergence at infinity use the **sum** over cuts: equivalently
group the four numerators before division by r. Their limits telescope
as consecutive boundary values of B from bottom to top at the far left,
where the two outside limits are both one. The remaining terms are
\(O(r^{-2})\) after division. Inverting by replacing the denominator's
reciprocal with \(e^{(ij-r)v}\) is justified by the same grouping:
for large r the grouped integrand is \(O((r^{-1}+v)e^{-rv})\),
integrable in r and v there. Uniqueness also follows by weighting by
\(e^{-v}\) and using polynomial moments in \(e^{-v}\).
At zero the product over the other factors is a nonzero constant plus
\(O(r)\). Integrating against \(e^{-rv}r^{-a_j}\) gives (2), with
the constant multiplied by \(\sin(\pi a_j)\Gamma(1-a_j)/\pi\).
This derivation needs no asymptotic transfer theorem.

## Extracting the leading term

Write \(a=9/16\). Substitution into (1) yields
\[
 I(W)=\frac{|c_1|^2}{2i}W^{1/8}
 \sum_{\tau}\Delta g(\tau)[\tau(1-\tau)]^{a-1}
 e^{iW(1-2\tau)}+O_g(1),                                      \tag{3}
\]
where the jump is right limit minus left limit. To see all errors, on
\(s<1/W\) the true density factor there is \(O(W)\) by local boundedness
and the other is \(O(W^a)\). Since g vanishes linearly or faster, the end
costs \(O(W^{a-1})\), as does extending each model term there.
The other end is identical. On the remaining interval the absolute error of
substituting (2) on the left, for example, is at most a constant times
\[
 W^{2a-1}\int_0^1 |g(s)|s^{a-2}(1-s)^{a-1}\,ds=O_g(W^{1/8}).
\]
To get the bounded error needed in (3), retain **one more Taylor term**
in (2). For each j this adds a constant times
\(e^{ijv}v^{a_j-2}\) with residual \(O(v^{a-3})\). The latter costs
\(O_g(W^{a-1})\) by integration from \(1/W\). Equivalently, the
following bound handles all terms involving a correction. On the left
half a first correction with exponent b costs at most
\[
 C_g W^{b-1+a}\int_{1/W}^{1/2}s^{b-1}ds .
\]
This is bounded for negative b and for \(b=1/16\).
For \(b=a\) the only unbounded absolute estimate pairs it with a
leading term of exponent a on the right. The phase then oscillates at
\(2W\). One integration by parts costs \(O_g(W^{-a})\) for the
integral with weight \(O_g(s^{a-1})\), by bounding its derivative by
\(O_g(s^{a-2})\) between jumps. This suffices. For a correction only on the right, its amplitude on the left half
is smooth and bounded apart from its W power. The same integration
by parts applies to the only potentially growing pair, now with weight
of order \(s^a\) at zero. Reflect for the other half.

For the leading pairs j,l the frequency in s is \(-(j+l)W\).
If zero then \(a_j+a_l=0\) and the term is bounded by absolute integration.
Otherwise the amplitude without W powers is
\(g(s)s^{a_j-1}(1-s)^{a_l-1}\). Integrating by parts from \(1/W\)
to \(1-1/W\) costs
\(O_g(W^{-1}(1+W^{-a_j}+W^{-a_l}))\).
Multiplying by \(W^{a_j+a_l}\) gives a bounded term except at j=l=1.
There the endpoint amplitudes vanish, and after extracting the jumps,
the derivative integral is \(O_g(W^{-a})\) by the same split and
integration by parts as for the correction. This proves (3).

Distinct jumps give distinct frequencies. The mean square of the finite
sum over \([X,2X]\) tends to the sum of squared coefficient moduli by
direct integration. Hence some W there has \(|I(W)|\gg_g X^{1/8}\)
for all large X. In particular the unweighted absolute integral diverges.

## Restricting shares and lengths

The mean of \(2|b(v)|\) over a period is \(14/(3\pi)<3/2\), by
integrating sine and its cube. Use \(\pi/4=\arctan(1/2)+\arctan(1/3)\)
and the first two alternating terms of each. A periodic mean-zero
function has bounded primitive, so
\[
 \exp\left(\int_0^1 2|b(Wx)|\,dx/x\right)\ll W^{3/2}\quad(W\ge1).
\]
Bound \(|Tg|\le2^k\|g\|_\infty\), mark a share below \(1/t\), then
distinguish one other share by size using that the remaining total
is at least 1/2. The first integral costs at most \(3W/t\), the second
at most four after eliminating its reciprocal, and the others sum to
the displayed exponential by the factorial. Thus removing tiny shares
costs \(O_g(W^{5/2}/t)\). Choose \(X=c_g t^{8/19}\) with sufficiently
small positive constant. This loses less than half the leading lower
bound and proves the power \(1/19\).

At each fixed composite length the absolute integral is finite. Pair
subsets by the smallest share r. For r small a surviving pair straddles
an interior knot. The other shares on either side have sums bounded
away from zero, so pick one share of bounded-below size on each side,
with bounds depending on k and h. The sum constraint eliminates one,
and the knot restricts the other to length r. Remaining reciprocal
integrals cost at most powers of \(\log(1/r)\), integrable against
\(r\,dr/r\). Large r is immediate. Thus finitely many lengths may
be dropped.

## Consequence for finite projected equations

Start from a symmetric density equal to one on all sufficiently long
odd lists, unchanged on even lists. Suppose the original changes have
finite integrals against the chosen steps, for instance by boundedness
and finite length support. Keep the prime value fixed. For any finite
collection of steps one can impose **all** equations
\(\int(a-1)Th\,d\mu=0\) by a perturbation of arbitrarily small
sup norm on finitely many higher odd lengths, preserving any finite
collection of integrable tests exactly.

Indeed discard dependencies among the antisymmetric profiles. A
combination with zero antisymmetric part already vanishes on every odd
length, including the prime by the endpoint convention. On the odd tail
take a basis of the restrictions of the integrable tests modulo equality
almost everywhere. The vectors of all step and basis integrals attainable
by symmetric perturbations bounded by any fixed positive epsilon,
supported on finite lengths bounded away from the faces, form a symmetric
convex set. Its closure contains every vector (step target, zero):
a separating functional with a nonzero step coefficient has infinite
support value by (3), even after adding an integrable function. Use its
sign on increasing truncated domains. A functional using only integrable
rows has value zero at the target. Finally the range of unrestricted
bounded perturbations of this kind spans the finite-dimensional space
by the same independence. Reserve half the epsilon allowance to correct
the arbitrarily small residual on a fixed spanning family. This gives
exact equality.

Apply to [the one-width tree](r30_treecap.md), preserving its three
integrable tests on odd lengths. Their integrability follows from the
centre estimate in [013](r30_twoballots.md) and the product and error
estimates there. With epsilon below 1/2 the original cap \(2^{58}F\)
is unchanged. The same argument applies to [the mode extension](r30_treemodes.md)
under its stated hypotheses. For each m the step family may be arbitrarily
large but finite. There is no uniform bound on the lengths used. This
matches **deviations** only. The separate step integrals need not exist.
Unlike [001](r31_movinghaar.md), cancellation need not hold on each list.

HaarJump.lean and the accompanying exact Python replay cover the cubic,
branch exponents and scalar inequalities. The analysis and separation
proof are on paper. The one-sine red case has zero growth exponent.
