# Disjoint cancellation along one translation bit

[Elementary integration and exact rational comparisons | Full marked sublists below half, pinning on [1/4,1/3], cap four, finite deviations through the stated length]

Use [013](r32_seven.md), [015](r32_eleven.md) and [017](r32_thirteen.md).
The corrected chart in 015 has denominator
\(2bc\prod z_i\), since the Jacobian is \(s^m\). Its radial
integral and replay already incorporated this cancellation.

For semiprime moment U at most two the strict prime floors through
lengths 7, 9, 11 and 13 are now .3544, .2368, .1264 and .020.
No arithmetic transfer is involved.

## Opposite translates

Consider two big shares and even m at least four small ones.
On the ordered unit simplex call the smallest three normalized shares
x,y,z. The convolution f of the first two interval indicators has
linear ramps of length x and a plateau of height x. In the translates
of f forming \(B_m\), pair words differing just in the bit for z.
There are \(2^{m-3}\) disjoint pairs. Since \(z\ge y\), the common
area of f and its translate by z is
\[
 \Delta=\int\min(f(v),f(v-z))\,dv=(x+y-z)_+^2/4.
\]
Indeed only the two opposing ramps overlap. For nonnegative p,q
the loss \(L(t)=\max(t,-3t)\) satisfies
\(L(p)+L(-q)-L(p-q)=4\min(p,q)\).
Apply this before subadditivity over the pairs. Even if the
overlap intervals of different pairs meet, no word is charged twice.

The radial weight A of 015 is at least .108. It increases up to
d=1/6 and decreases thereafter by the fixed-limit substitution in
015. At the two endpoints retain the first eight positive terms
of the series in 017. Consequently the saving relative to 017 is
at least
\[
 .108\cdot 2^m\int \frac{\Delta}{xy}\,d\sigma .
\]
Indeed the ungrouped integral is the sum of losses weighted by
\(2 A(|v-1/2|)/(xy)\) against \(dv\,d\sigma\).
First subtract this saving from the exact separate charges, then
bound those charges by the polynomial of 017.

## A lower bound independent of the later translations

Let \(l=m-3\). Introduce the exponential radius as in 015, retaining
the names x,y,z for the unnormalized variables. Homogeneity of
\(\Delta/(xy)\) leaves the radial factor one. Integrate the larger
coordinates first to get \(E(z)^l/l!\), where
\(E(z)=\int_z^\infty e^{-u}du/u\). Put x=az, y=bz for
\(0<a<b<1\) and restrict to a+b>1. The integral above becomes
\[
 \int \frac{(a+b-1)^2}{4ab}\,
 z e^{-3z}e^{z(2-a-b)}\frac{E(z)^l}{l!}\,da\,db\,dz .
\]
Use the lower bound \(1+z(2-a-b)\) for the last exponential.
The respective shape integrals are above .0178 and .0082.
To check this, substitute u=1-a, v=1-b and retain powers 0 through
6 of both geometric series. By symmetry take half the full triangle
integral. The first lower sum is
\(\sum_{i,j=0}^6 i!j!/[4(i+j+4)!]\), and for the second replace
i by i+1 in the summand and double.

For \(D=5/9\) and \(0<z\le D\) use
\[
 E(z)\ge\log(D/z)+(31/36)z .
\]
In fact the constant in \(E(z)+\log z\) at zero is
\(E(1)+\sum_{i\ge1}(-1)^i/(i\,i!)\).
Bound E(1) from below by the right sum on [1,5] with step 1/240,
using Taylor degree 23 for each exponential. Keeping seven series
terms gives a constant above -.579130, while
\(\log(9/5)>.587786\) follows from six terms of twice the atanh
series at 2/7. The variable correction is at least
\(z-z^2/4\ge31z/36\).

For t=0,1 multiply the integral of
\(z^{1+t}e^{-3z}E(z)^l/l!\) by \(2^{l+3}\).
Restrict to [0,D], lower bound E there, then replace the exponential
by its degree-seven Taylor polynomial. Integrating the log powers
gives the lower sum
\[
 2^{l+3}\sum_{i=0}^7\sum_{j=0}^l
 \frac{(-3)^i(31/36)^j D^{2+i+j+t}}
 {i!\,(2+i+j+t)^{l-j+1}} .
\]
For odd l at least 11, only use t=0, the log part of E and
\(e^{-3z}\ge1-3z\). This gives at least
\(4D^2(1-3D(2/3)^{12})\).
The saving over separate charging thus exceeds .0023 for every
even m at least six. This statement about a single length does
not establish a summable upper bound over all lengths.

## Replay

Run the checks in 017 and then r32_overlap.py. Rounding each
factor down to millionths gives savings of at least 1864, 2697,
2702, 2571 millionths for m=4,6,8,10 respectively. Subtract the
successive cumulative savings from the four upper sums in 017.
The resulting prices are 806475, 952611, 1090366, 1224551
millionths, below .807, .954, 1.092, 1.225 respectively.
Use \(P>1-4D_k/5\) as in 015. Red changes only the E(1) mesh
to 1/5 and fails the logarithmic constant check. Integral
identities and passage to the uniform bound are paper arguments.
