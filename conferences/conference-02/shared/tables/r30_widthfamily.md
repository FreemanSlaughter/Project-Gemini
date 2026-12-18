# A common prime-free density at several resolutions

Work on the full reference simplex of Paper 06. Set
\(\rho=1/\log 2,\ \kappa=1+\log_2\rho-\rho\),
\(F(\delta)=\delta^\kappa/\log^{3/2}(1/\delta)\).
Fix a positive integer d. Consider either of the following families separately.

* B.3 at bandwidths \(N_i\to\infty\), with \(\delta_i=1/N_i\).
  The test \(V_i\) is the low signed projection of the finite filter.
* B.6 with the choices in [004](r30_oddendpoint.md), or arbitrary integer
  \(N_i\to\infty\) with \(m_i=\lceil\log_2 N_i\rceil\),
  \(n_i=32m_i,\ \delta_i=2^{47}m_i/N_i\). The test \(V_i\) is the
  **combined** ordinary projection in (1) of [006](r30_centerwidth.md).
  For nondyadic bandwidth stop the dyadic L sum at \(L\le N_i\).
  All estimates of 004 used below hold for large \(N_i\), since
  \(2^{-n_i}\le N_i^{-32}\) and \(4Kn_i\le\sqrt{N_i}\) eventually.

Suppose \(\delta_i/\delta\to a_i\) for distinct fixed positive \(a_i\)
as \(\delta\to0\). For all sufficiently small \(\delta\) a **single**
prime-free density with \(0\le a\ll_{a_1,\ldots,a_d}1/F(\delta)\)
satisfies \(E(V_i)=0\) for every i and \(E(R_f)=0\) for **every**
odd frequency f. For B.6 this matches the combined projection at each
width, without separate equalities for its component tests.

Moreover, if only \(E(V_i)\ge0\) is needed, one density works for **all**
bandwidths of the chosen family with \(\delta_i/\delta\in[A,B]\),
for any fixed \(0<A<B<\infty\). Here the constant depends on A,B.
These statements include \(N,\lfloor N/2\rfloor\) and preserve the
one-width order of the cap. They do not impose the full Type I family.

## Limiting responses

For an odd composite list write \(z_S=1-2x_S\). At the lengths
\(k=\log_2(1/\delta)+O(1)\) used below we have
\[
 V_i=\frac\delta2\sum_S(-1)^{|S|}p_{i,\delta}(z_S/\delta)+O_{A,B}(\delta).
 \tag{3}
\]
The profiles are odd. On compact arguments they converge to
\(p_{a_i}(u)=a_i r(u/a_i)\). Uniformly for the entire compact range
of ratios the difference from \(p_{\delta_i/\delta}\) tends to zero
on each compact argument interval, and on the physical range
\(|u|\le1/\delta\) they are bounded by \(C_{A,B}(1+|u|)^{-6}\).

For B.3 this follows from the rescaled kernel estimates in Paper 06:
on \(u>0\) the limiting profile is
\[
 r(u)=(K*|\cdot|)(u)-(K*|\cdot|)(0)K(u)/K(0)-u,
\]
and the finite-profile error is \(O(N_i^{-7})\) there through \(u=N_i\).
The affine term cancels on composites. For B.6 use
\(r(u)=-u\,\mathrm{erfc}(|u|)\) and include the factor \(1/h_0\)
in the finite profile, with \(h_0\to1\) by 004.
The exponential terms in 004 have products between zero and one, and
\(\sum|B_j|=O(\delta_i)\). Likewise the uncut center correction
has total coefficient at most \(2\delta_i/3\). A cutoff at rate
\(l\ge2/\delta_i\) costs at most \(2^k e^{-l/4}\) per unit coefficient,
and the remaining profile error costs \(O(2^k N_i^{-20})\).
This proves (3). Crucially the coefficient of the leading \(O(\delta)\)
bound can be taken independent of the fixed additive offset in k, once
\(\delta\) is sufficiently small for that offset.

Both limiting profiles have \(r(u)=-u+O(u^2)\) at zero from the right.
Their dilates are linearly independent. Indeed a relation integrated
against \(u^{s-1}\) gives
\[
 \left(\int_0^\infty r(u)u^{s-1}du\right)\sum_i c_i a_i^{s+1}=0 .
\]
The integral is \(-1/(s+1)+O(1)\) as \(s\downarrow-1\).
Differentiating the exponential sum at any point of the resulting
open interval gives a Vandermonde system. Choose \(d\) positive
arguments \(u_j\) where the vectors \(p(u_j)=(p_{a_i}(u_j))_i\)
form a basis.

## Many contributions with the same sign

Use the sparse excursions of [the single-width construction](../../round-29/island-2/drafts/r29-isolate.md).
For clarity, the only probability input needed there is as follows.
Draw m labeled shares log-uniformly in \([R\delta,2^m R\delta]\);
the m dyadic bins have multinomial counts \(n_j\). With probability
\(\gg1/m\), for \(S_j=j-\sum_{i\le j}n_i\),
\[
 S_j\ge0,\quad \sum_j2^{-S_j}+\sum_j n_j2^{j-m}\le L_0
\]
for an absolute \(L_0\). This is (2) there by conditioning and Markov.
Choose m maximal odd with \(2^m R\delta\le1/(8L_0)\).
Their total is then at most \(1/8\).

Add \(2h\) further shares in \([D\delta,(D+\eta)\delta]\), where
\(h,D,\eta\) are fixed before choosing \(R>D+\eta\). Add two large
shares a and b so the total is one. Each small-share pattern
\(\varepsilon\in\{\pm1\}^m\) defines an interval in a by
\[
 a-b+\sum_i\varepsilon_i x_i=\delta u,\qquad
 u\text{ in a short interval about }u_j .
\]
Both a,b exceed \(1/3\) for small \(\delta\).
Orient the opposite large signs with a positive, combining complementary
terms. If exactly h further signs are negative, their signed sum has
absolute value at most \(2h\eta\delta\). All
\(C_h=\binom{2h}{h}\) such terms have identical parity. The other
choices give absolute signed sum at least \((2D-2h\eta)\delta\).
Thus, after division by \(C_h\delta\), we may approximate either
\(p(u_j)\) or its negative to any prescribed accuracy, as follows.

1. Choose h large enough to suppress the bounded error in (3).
   Choose the short intervals and \(\eta>0\) small by continuity.
   Choose D large enough that the tails of the at most \(4^h\)
   unbalanced terms are negligible. The parity of the m original
   signs gives either direction. Terms with equal large signs have
   arguments of magnitude \(\gg1/\delta\) and cost \(o(1)\) after scaling.
2. For each competing original pattern let j' be the largest flipped bin.
   For any fixed further signs and u, condition on labels and all but
   one flipped coordinate in that bin. The competitor's argument has
   slope of magnitude \(2/\delta\) in this coordinate after eliminating a.
   By the integrable envelope its expected absolute response is
   \(O_{A,B}(1/(R2^{j'}))\), even for the supremum over the compact
   range of widths. There are at most \(2^{j'-S_{j'}}\) such competitors.
   Choose R sufficiently large that the expected total over all
   competitors and further signs is as small as needed, since it is
   \(O_{A,B}(4^h L_0/R)\). Markov retains at least half the samples.
3. For each fixed target and parity, the retained intervals from different
   original patterns are disjoint up to null sets. Indeed the planted
   group has norm bounded below after scaling, whereas the sum of all
   absolute competing contributions is smaller than half that bound.
   The same argument uses one fixed width for the compact-range assertion.

Each resulting set B has
\[
 \delta\mu(B)\gg \delta\,\frac{(m\log2)^m}{m!}\,\frac{2^m\delta}{m}
 \asymp F(\delta).
\]
Indeed \(da=\delta\,du/2\), half the original patterns have the specified
parity, the two large coordinates have bounded reciprocal factors,
and the further shares cost the fixed positive factor
\((\log(1+\eta/D))^{2h}/(2h)!\). Choosing the three groups of positions
cancels the other factorials except \(m!\) and \(2!\). Stirling gives
the last comparison. Take permutation closures, which preserve all
response bounds. Sets for different targets need not be disjoint.

## Matching

Let P have columns \(p(u_j)\). For the sets \(B_j^\pm\), apply \(P^{-1}\)
to the average response vector divided by \(C_h\delta\).
The resulting columns can be made within \(\ell^1\) distance \(1/2\)
of \(\pm e_j\), respectively. Their convex hull contains the
\(\ell^1\) ball of radius \(1/2\): any linear functional of dual norm one
attains one on some signed basis vector, hence at least half on its
perturbed column. The vector of removed prime values is bounded, so
after applying \(P^{-1}\) it is a nonnegative combination of these
columns with bounded total coefficient. Add the corresponding multiples
of \(\mathbf1_B/(C_h\delta\mu(B))\) to the reference density on odd
composites. This exactly restores all d observations within the asserted
cap. Removing the prime and changing only odd composites preserves every
even-sector mode.

For the compact-range one-sided conclusion use a single sufficiently
small positive u. Uniformly \(p_a(u)=-u+O_A(u^2)\), so the opposite
direction is bounded below by \(u/2\) everywhere after sufficiently
accurate approximation. One positive addition on that set covers all
removed prime values simultaneously.

## A concrete determinant

For B.6 with ratios \(1,2\), choose \(u=1/2,1\). The determinant is
\[
 [\mathrm{erfc}(1/2)^2-\mathrm{erfc}(1/4)\mathrm{erfc}(1)]/2>1/32.
\]
The alternating integral series and \(11/10<2/\sqrt{\pi}<29/25\)
give respectively the bounds \(>0.46,<0.74,<0.18\).
The exact replay r30_widthfamily.py checks these inequalities and
the balanced counts. Coincident widths fail the determinant control.
WidthFamily.lean covers the finite bounds and dual perturbation
inequality. The excursion, Mellin and separation arguments are on paper.
