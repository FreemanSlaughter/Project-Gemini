# What a growing step grid leaves free

[Elementary simplex integration and convexity | Prime-free capped densities, even lists at reference]

Use the measure and alternating transform of [015](r31_gridlength.md).
Write R(t) for lists of minimum share above 1/t, and T for log base two of t.
Fix M>1. A full law here means a symmetric density in [0,M], zero
at the prime, one on even lists. There is no probability normalization.
A grid law also equals one off R(t) and satisfies
\[
 \int_{R(t)} (a-1)D_h\,d\mu=0
\]
for every step h on a common reflection-closed grid, with inside endpoint
values. Include 0 and 1 as spacing markers. These are finite deviations
at cutoff t. Absolute integrability of full-space steps would fail.

## A simultaneous extension

For all sufficiently large t depending only on M, every full law a has a
grid law b that agrees with it everywhere on the following union:
\[
 R(u)\ \cup\ \{x\in R(t): k(x)\le r\}\ \cup\ \{k\text{ even}\}.
\]
Use either line of this table. Spacing is at least 1/L.

| L at most | u | r (round down) | mass B available per sign and coordinate |
|---|---|---|---|
| \(t^{0.7412}\) | \(t^{1/400000}\) | \(T/10^7\) | \(2^{-135}T^{-3/2}t^{1/312500}\) |
| \(\sqrt{t}\) | \(t^{11/25}\) | \(T/16\) | \(2^{-112}T^{-3/2}t^{9/20}\) |

Elsewhere b is one except for a nonnegative addition of height o(1)
at one odd length. In particular *any* measurements supported on the
prescribed short lengths inside R(t) are preserved exactly.

### A uniform bound per knot

For \(0<z\le1/2\) let \(H_z(s)=1_{s\ge z}\). Then
\[
 \int_{R(u)} |D_{H_z}|\,d\mu\le13u.                       \tag{1}
\]
Pair subsets by the minimum share y. The empty subset contributes at
most one per list. Total mass is at most u by marking a position with
weight its share, eliminating it and bounding the remaining exponential
series by \(\exp(\int_{1/u}^1 dx/x)=u\).

For any other crossing, the subset excluding y has sum s below z with
\(s+y\ge z\). Since \(s\ge y\), we have \(s\ge z/2\).
Length two has no such crossing. For length at least three,
\(1-s-y\ge1/6\). Mark one position in the subset and one in
its outside complement excluding y. The product of the totals costs
at most \(12/z\) upon inversion. The three ordered choices including
y leave the factorial \(1/(k-3)!\). Eliminate the outside mark and
integrate the inside mark over length at most y. Free positions in
the subset range from y to z and those outside from y to one.
Summing over both labels and all lengths gives
\(\exp(\log(z/y)+\log(1/y))=z/y^2\) when y is below z.
Thus these crossings cost at most
\[
 \int_{1/u}^1 \frac{12}{z}y\frac{z}{y^2}\frac{dy}{y}\le12u.
\]
This cancellation removes any inverse distance to the endpoint.

### Disjoint corrections

Start with a on the stated union and one elsewhere. At each pair
of knots z and 1-z the step deviation is a coefficient times
\(\Delta h(z)+\Delta h(1-z)\) by odd reflection. This coefficient
is the deviation for \(H_z\), halved at the middle knot. Constants
vanish. By (1) and \(|D_h|\le2^k\) for unit indicators, every
coefficient is at most
\[
 M\left(13u+2\sum_{0\le j<r}\frac{(2\log t)^j}{j!}\right)
\]
in modulus, again marking one position for the short lengths.
For \(r=\lfloor T/q\rfloor\) the sum is at most
\(r(4q)^{T/q}\) when r is positive, by the factorial bound and
monotonicity of \(x\log(2eT\log(2)/x)\) up to T/q.
For q equal to ten million or 16 one has respectively
\(4q<2^{26}\) or \(4q<2^7\). Both resulting exponents lie
strictly below the corresponding mass exponents. Thus the displayed
bound is o(B).

For the first line use [015](r31_gridlength.md) directly. For the second
take d largest even at most T/2-24 there. Again \(d\le n\) and
\(L2^d/t\le2^{-24}\). The concavity endpoints obey
\[
 H_d(d)>0.9d,\qquad H_d(T)\ge -T+d\log_2(4e\log2)>-T+2.9d.
\]
Both exceed \(0.45T-78\). In either case all correction cells have
length d+3 above r and minimum share at most 3/t below 1/u.
Use the opposite sign cell with constant height equal to the absolute
coefficient divided by cell mass. Disjointness makes the maximum
height o(1), hence below M-1 eventually, regardless of grid size.
This proves the extension.

## Consequences for smooth measurements

For a fixed vector of integrable observables Q, let K be the set of full
moments \(\int aQ\,d\mu\), and K(t) its subset from grid laws.
Both are compact convex by weak-star compactness of the bounded densities
and integrability of the restricted grid equations. Uniformly in the grid,
\[
 d_H(K(t),K)\le M\int_{\min x_i\le 1/u}\|Q\|\,d\mu=o(1).
\]
Indeed this bounds the change for the extension of each a. Consequently
each compact subset of the relative interior of K is eventually in K(t)
**exactly**. A relative ball of radius greater than the error about a
point in K forces the point into K(t) by separation inside the affine
hull of K. Boundary points need not follow. For the profiles of
[006](r31_cornerband.md) the second line gives error
\(O_{Q,M}(t^{-11/300})\).

For example let \(Q=D_g\) on odd lists and zero elsewhere, with
\(\int Q=1\). Set \(C=\int_{k\ge3} Q_+\). If C is positive,
the infimum cap among grid laws matching that moment exactly tends to
\(\max(1,1/C)\). Necessity follows from the even reference floor and
\(MC\ge1\). For every strictly larger cap the full moments 0 and MC
straddle one, so their two extensions still straddle one for large t.
Mix them. This applies to the fixed polynomial P9* of room 013,
where signed composite mass is \(1-23/25=2/25\), hence C is
positive. Its actual C, rather than an upper enclosure, enters this limit.
The same applies to each fixed g_p from 009 with p at least two.
No uniformity in p or conclusion for a full Type I census or shifted
primes is claimed.

GridBody.lean checks seven scalar steps. The exact replay checks eleven
values. Its red control reduces a cell budget from 104 to 103, giving
height 104/103 above unit slack in the single-coordinate calculation.
The integrals, disjoint cells and convexity argument are on paper.
