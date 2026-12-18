# Exact matching of arbitrary real rates with a polynomial cubic gap

[Elementary integration, path counts and rational comparisons | Cap four, full half-level sublist marks and subset pinning on [1/4,1/3]]

Let \(n\ge3,\ q\ge0\) be integers. Start from the [prime-free law of
cap 81/25](r31_halftriangle.md). For **any q prescribed positive real
rates**, there is a second prime-free law satisfying the same full marks
and pinning, with exactly the same entire semiprime density, the same
balanced triples and the same responses at every prescribed rate.
It has strictly smaller T. With \(m_p=2p+1\), put
\[
 g_p=\frac{27}{2^{28}(m_p^2-4)(m_p^2-16)}.
\]
For the change from the first law to the second,
\[
 g_{n+q}\le -\Delta T\le g_n,\qquad
 \sup_{0<t\le1}|\Delta E_t|<\frac{8^{-2n}}{(2n+1)!}.
\]
Taking q=n gives order \(n^{-4}\) even for exact matching. Taking q=0
shows that no uniform positive power of the error on the entire interval
can control the cubic gap. One may instead start at the reference law,
so that U is exactly two and the rates match reference at the chosen
nodes. This latter pair has P=1. The prime-free pair has common U with
no prescribed value.

The [model](r31_halfmarks.md) uses symmetric densities relative to
\(dx_1\cdots dx_{k-1}/(k!\prod_i x_i)\), with finite total deviation
from reference. The marks count sublists of total strictly below half,
including the empty mark. A subset in the pinned band forces density
one. T integrates \(12xyz\) on triples and \(E_t\) integrates
\(1_{2\mid k}2^{k-1}\prod_i\sinh(t x_i)/(\cosh t-1)\).
The laws differ only at lengths three and four. In particular the
ordinary tent and cubic agree by the marked equations, removing the
small-share cutoff by finite variation at bounded length. This is a
model construction with no shifted-prime input.

## A family of shrinking rectangles

Use the orbit of mass one at a list. Write S(z) for its completion to a
pair and G(z,w) for completion to a triple by adding one share. Set
\(a=1/16,\ \sigma=1/32,\ 0<d<a,\ 2<\lambda<3,\ 1/4<r<1/2\).
For \(i,j=0,1\) put
\[
 s=\lambda d,\quad D_i=1+(1-2i)/8,\quad F_j=r+(1-2j)/8,\quad
 b_i,c_i=(1-s\mp D_i d)/2,\quad x_j,y_j=(s\mp F_j d)/2 .
\]
Here b and x take the minus signs. At each corner omit indices and use
\[
 (b,c,x,y)-G(b,x)-G(b,y)-G(x,y)+S(b)-S(c)+S(x)+S(y).
\]
Indeed \(0<F_j<D_i<\lambda,\ b>1/3,\ c<1/2,\ x+y<1/4\).
The only visible pairs are bx, by, xy, and the singleton and empty
marks balance as in [the four-share unit](r32_touch.md). Every orbit
avoids the pinned band. Sum the corners with signs \((-1)^{i+j}\).
All S and G(x,y) terms cancel. By the [mixed difference](r32_cross.md)
and [four-sinh identity](r32_inkcross.md), this signed rectangle has
\[
 T=-24r d^3/64,\qquad
 E_t=\frac{8}{\cosh t-1}\sinh(td)\sinh(trd)\sinh^2(td/8).
\]
The two steps are both d/8. In particular the rate is even in d and T
is cubic on the positive half-axis.

Integrate the signed rectangle against
\(\sigma w(d/a)\,dd\,d\lambda\,dr\), where \(|w|\le1\).
Total variation is finite. The following pointwise estimates allow
either sign, even with the accumulation at d=0.

* On the ordered quadruple chart the absolute Jacobian to (b,s,x) is
  \(D_i d^2/4\). Thus the Lebesgue price per corner is at most
  \(\sigma(32/7)d^{-2}\). Since \(d/2<x<y<2d\) and \(bc<1/4\),
  multiplication by bcxy and summation over four corners costs at most
  \(4/7\) in reference density.
* For G(b,z) with z=x or y, hold b,z fixed and integrate in s. Replacing
  x by y has unit absolute Jacobian. Here \(s=1-2b-D_i d\), and
  \(z/2<d<2z\). Thus the fiber integral of \(d^{-2}ds\) is at most
  \((9/8)(3/2)/z\). Multiplication by \(bz(1-b-z)\le z/4\) and addition
  of all eight terms give a density cost at most \(27/56\).

Both starting laws have density one on these quadruples and giant
triples. The new densities there stay inside [0,2], so the global cap
81/25 itself suffices.

## Even moments and the missing cubic

For \(p\ge n\) write \(w_p(u)=\sin(m_p\arccos u)\) on [0,1]. Then
\[
 \int_0^1 u^{2k}w_p(u)\,du
 =\frac{\pi}{4^{k+1}}C_{kp},\qquad
 C_{kp}=\binom{2k}{k-p}-\binom{2k}{k-p-1},
\]
where out-of-range binomials vanish. Substitute \(u=\cos\theta\)
and expand \(\sin\theta\cos^{2k}\theta\) in odd sine harmonics,
orthogonal on \([0,\pi/2]\). In particular all k below p vanish.
In contrast,
\[
 \int_0^1 u^3 w_p(u)\,du
 =\frac{6(-1)^p}{(m_p^2-4)(m_p^2-16)}.
\]
This uses \(\sin\theta\cos^3\theta=(2\sin2\theta+\sin4\theta)/8\).
Integrating T with \(w=(-1)^p w_p\) therefore decreases it by exactly
\(g_p\), since \(\int_{1/4}^{1/2}r\,dr=3/32\).

Every convex combination of these signed profiles has the same
cancellation below degree 2n. The Taylor coefficients of the four-sinh
product at degree l in td are bounded by \((7/4)^l/l!\), by replacing
each factor with its positive exponential majorant. For \(0<t\le1\)
the tail from degree 2n costs at most twice its first majorant term.
Use \(8/(\cosh t-1)\le16/t^2\), integrate \(d^{2n}\) and use
\(7a/4<1/8,\ 16\sigma(1/4)2a<1\). This gives the stated uniform error.

## Positive minors select the signs

Order the distinct prescribed positive rates increasingly, discarding
repeats. Write q for their resulting count. Form the q by q+1 matrix
of rate changes from the **unsigned basis** \(w_p\) (before multiplying
by \((-1)^p\)), \(n\le p\le n+q\). Up to positive row factors it is
\[
 A_{jp}=\sum_{k\ge n} t_j^{2k} c_k C_{kp},\qquad c_k>0 .
\]
The factors \(c_k\) collect the scale, the even moment prefactor and
the integral over r of the degree 2k coefficient of the four-sinh
product. That coefficient is strictly positive for \(k\ge2\).
The series converge absolutely at each prescribed rate.

All ordered maximal minors are strictly positive. To see this,
\(C_{kp}\) counts nonnegative walks with steps (1,1) and (1,-1)
from \((-2k,0)\) to \((0,2p)\) by reflection at the first visit to
height -1. Every ordered minor is nonnegative. In its determinant
expansion cancel intersecting families by swapping tails at the
first common vertex in a fixed left-to-right order, using the first
pair of source labels there. The remaining families have ordered
endpoints, since a walk starting farther left is above the later
source when it reaches that abscissa and equal parity precludes
passing without meeting. The matching minor at row indices equal to
column indices is triangular with diagonal ones.

For increasing exponents the power matrix \(t_j^{2k}\) has strictly
positive ordered minors. A nonzero combination of l increasing powers
has at most l-1 distinct positive zeros by dividing by the lowest
power and applying Rolle inductively. The determinant has constant
sign, positive by sending the smallest node to zero after factoring
out its lowest power and proceeding inductively. Now apply Cauchy-Binet
to finite truncations of A. Every term is nonnegative and the term
with k indices equal to the chosen p indices is positive. This fixed
term survives in the limit.

Let \(M_p\) be the minor omitting p, with the empty minor equal to one.
The cofactor identity gives
\[
 w=\frac{\sum_{p=n}^{n+q} M_p(-1)^p w_p}{\sum_{p=n}^{n+q}M_p}.
\]
It annihilates every selected rate. The signs of the cubic integrals
agree after this weighting. This proves the lower and upper bounds
including q=0, and fewer distinct rates only increase the lower bound.

## Verification scope

Run r32_quiet.py with its JSON file. It checks the geometry, density
budgets, constants, sample cancellations and all 329 nonempty minors
of the ballot block \(3\le k\le9,\ 3\le p\le6\). The sample cofactor
vector uses \(t=1/3,2/3,1\) and a Taylor truncation through k=9.
Exact matching of the untruncated rates follows from the analytic
argument. The --red control reduces harmonic 7 to 5 at n=3 and
exposes a degree-four coefficient of 1/16.
