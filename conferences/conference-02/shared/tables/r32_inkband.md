# Opposite marks give a cubic stability exponent above two

[Elementary Fourier and complex analysis, exact scalar checks | Two densities in [0,M] on the full simplex, common ordinary cubic and exact even rates]

Under the hypotheses of [Ink's rate estimate](r32_inkrates.md),
for integer N at least 16 and M positive,
\[
 |\Delta T+\Delta P/2|<2M N^{\sqrt2-7/2}.
\]
At M=4 and N=64 this is below 1/720. The estimate is uniform
in the locations of the 5N distinct rates in (0,1]. It assumes exact
agreement. There is no pinning, bounded-length or fixed-U condition,
and no transfer to shifted primes.

Use the reference measure \(dx_1\cdots dx_{k-1}/(k!\prod x_i)\)
and \(D h=\sum_S(-1)^{|S|}h(x_S)\) with subset sum \(x_S\).
Write \(v=1-2s\) for subset total s and use \(\Delta D\) for
integration of D against the difference of the two laws.
The ordinary cubic is \(D(v_+^3)\), P is prime mass, and
T the triple integral with weight 12xyz. Since \(v_+^3=(v^3+|v|^3)/2\)
and the polynomial part gives \(\Delta D(v^3)=2\Delta P+4\Delta T\),
we need to bound \(|\Delta D(|v|^3)|/4\).

## Low frequencies with room for two derivatives

Set \(B(w)=\Delta D(\cosh(wv))/2\), in the unsquared variable.
It is even and entire with disk bound \(MR\sinh R\) at radius R
as shown in the preceding note by convolution of the positive product.
Each agreed rate t gives zeros at both t and -t, since the rate
is the half transform divided by \(\cosh t-1\).
Divide by the product of the 5N factors \(w^2-t^2\), and apply
maximum modulus on radius 9N. Throughout \(|w|\le\pi N+1\),
\[
 |B(w)|\le9MN e^{9N}\left(\frac{(\pi N+1)^2+1}{81N^2-1}\right)^{5N}
 < H=9MN3^{-N}.
\]
The ratio decreases, and the replay checks N=16. Hence
\(|B^{(j)}(i\pi n)|\le j!H\) for \(|n|\le N\).

## Put the two marks into the profile

Write exactly
\[
 |v|^3=1+s(1-s)(q(s)-3v^2/2),\qquad
 q(s)=-4\big(|v|+1/(1+|v|)\big)+3v^2/2 .
\]
The subtraction makes q periodic with matching derivatives through
order two, including zero first derivative at the endpoints. For
its coefficients \(b_n\) at frequencies \(2\pi n\),
\[
 |b_0|\le6,\qquad |b_n|\le1/(2n^4)\ (n\ne0),\qquad
 |b_n|\le .29/n^4\ (|n|>N).
\]
Indeed the third derivative jumps by magnitudes 384 at the centre
and 24 across the endpoints. The smooth fourth derivative is
\(-1536/(1+|v|)^5\), with absolute integral 360 and total
variation 2880. Integration by parts bounds its Fourier integral
also by \(2880/(2\pi|n|)\). This gives both estimates.

The coefficients are real and symmetric. For a cosine at n the
factor \(s(1-s)=(1-v^2)/4\) gives
\((-1)^n(B-B'')(i\pi n)/2\) after applying \(\Delta D\).
For the polynomial correction the bound is
\(3(2!+4!)H/4\). Thus after division by four the low terms and
correction cost at most
\[
 \tfrac14[(6+4/3)3/2+3(2+24)/4]H<8H
 <M N^{\sqrt2-7/2}/25 .
\]
For the last step use \(72N^{7/2}/3^N<1/25\) from N=16 onward.

## Opposite marks in a band

For \(J<|n|\le2J\), starting at J=N, let Q denote the band
of q and \(B_J=(\sum|b_n|^2)^{1/2}\le .29\sqrt{2/7}J^{-7/2}\).
The product \(s(1-s)Q(s)\) is symmetric about half, so only even
lengths contribute. Mark one share on each side of S using
\(s(1-s)=\sum_{i\in S,j\notin S}x_ix_j\), as in
[the corner argument](r31_cornerband.md). Cancel the two denominators,
use u for the first marked share and eliminate the second.
The absolute integral divided by M is bounded by
\[
 \sum_{r\ge0,\ r\ {\rm even}}\frac1{r!}
 \int_{X<1}\prod_{i=1}^r \frac{dx_i}{x_i}
 \int_0^{1-X}\left|\sum_n b_n e^{2\pi inu}
       \prod_{i=1}^r(1-e^{2\pi in x_i})\right|du,
 \qquad X=\sum_i x_i.
\]
Put \(c=\sqrt2,\ \omega=4\pi J,\ W(x)=c\min(1,\omega x)\).
Use Cauchy-Schwarz with first squared weight \(\prod W(x_i)\).
In the first integral use \(1-X\le(e/2)e^{-2X}\), and in
the second extend u to one period, use Parseval, and majorize
the simplex indicator by \(e^2 e^{-2X}\). The two squared bounds are
\[
 (e/2)\cosh L,\qquad e^2 B_J^2\cosh K,
 \quad L=c(\log(\omega/2)+.45),\quad
 K=(2\log(\omega/2)+.51)/c.
\]
Here the factorial sum over even r gives cosh. For L the integral
of \(e^{-2x} W(x)/x\) is at most \(c(1+E(2/\omega))\), where
\(E(a)=\int_a^\infty e^{-t}dt/t\). For \(a\le1/96\),
\(E(a)+\log a<-.55\). For K start with
\[
 \int_0^\infty e^{-2x}|1-e^{i\xi x}|^2dx/x=\log(1+\xi^2/4),
\]
by differentiation in frequency. The extra cost before dividing by c
at \(x<1/\omega\) is at most
\(\int_0^{1/\omega}\omega^2 x (1/(\omega x)-1)dx=1/2\).
Use \(|\xi|\le\omega\) and \(\omega/2>96\).

Both upper arguments exceed two, so bound each cosh by .51 times
the exponential. Taking the geometric mean costs at most
\[
 B_J\,\frac{.51e^{3/2}}{\sqrt2}\,e^{1/2}(2\pi J)^{\sqrt2}.
\]
Divide by four and sum over dyadic J. The ratio is below 1/4.
The resulting coefficient is below 1.87. This also gives absolute
integrability of the band sum, whose pointwise identity follows by
uniform Fourier convergence on each finite list.

## Exact checks

Run r32_inkband.py beside the JSON. It checks the scalar inequalities,
using the alternating series in Machin's identity for pi. For the
upper E bound, use the left sum on [1,6] with step 1/240 and Taylor
degree 24 for the exponential, then add \((3/8)^6/6\) for the tail.
For \(E(a)+\log a\) add the first eight terms of
\(\sum_{j\ge1}(-1)^j/(j\,j!)\) and at most a. The red control
uses only 4N rates and fails the disk decay estimate. The analytic
steps are paper arguments.
