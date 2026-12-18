# Through four shares exactly one logarithm survives

[Elementary analysis, interpolation and rational comparisons | Bounded densities, finite signed deviation through four shares, full marks below half]

Assume two densities in [0,M] agree above length four and their
difference has finite variation and annihilates the
[half-level sublist marks](r31_halfmarks.md). Write P for prime mass,
T for the triple integral of 12xyz and use the normalized even rates
of [028](r32_quiet.md). At fixed cap four, the supremum of
\(|\Delta T+\Delta P/2|\) has the following orders.

| Observation | Order |
|---|---|
| Exact at any n distinct rates in (0,1] | \(n^{-4}\log n\) |
| Uniform error \(\delta\) on (0,1] | \(L^{-4}(\log L)^5\) |
| Uniform error \(\delta\) on the entire positive axis | \(L^{-4}\log L\) |

Here \(L=\log(1/\delta)\to\infty\) in the last two lines. The first
comparison is uniform over the nodes as n tends to infinity. The
orders hold even restricting to prime-free pairs with identical
semiprime densities, identical balanced triples and subset pinning
on [1/4,1/3]. The lower examples have cap 81/25. Alternatively both
laws may have P=1 and U=2 by starting at reference. No arithmetic
transfer is claimed.

## Use the marks to switch parity on the residual

Write \(v=1-2s\) and D for the alternating subset sum as in
[026](r32_noisyrates.md). The ordinary cubic agrees by the marks.
Thus the target is \(|\Delta D(|v|^3)|/4\). Apply the smooth low-pass
approximation of 026 at scale N as in [034](r32_sharpcube.md).
Its low part costs \(O(MN3^{-N}+A)\), with A zero for 5N exact nodes,
\(A=\delta(41.2 N^2)^{5N-1}\) for the nodes of 026 or
\(A=2^{24N}\delta\) for the [expanding nodes](r32_inkaxis.md).
In the last case use the same rotated disk bound before Fourier
integration. Subtract the common endpoint value of the residual
and write the remainder \(h=s(1-s)q(s)\). As in 034,
\(\|q\|_1\ll N^{-4}\), with variation \(O(N^{-3})\) and
\(\|q\|_\infty\ll N^{-3}\).

The marks give
\[
 \Delta D h=-\Delta D(\operatorname{sgn}(v) h)
\]
since the sum of the two profiles is supported below half up to
null ties. Bounded length and finite variation allow removal of the
mark cutoff. The new antisymmetric profile sees **only odd lengths**,
and its endpoints vanish, leaving only triples. Its quotient by
\(s(1-s)\) still has L1 norm \(O(N^{-4})\) and variation \(O(N^{-3})\)
including the jump and extension by zero. The opposite-mark argument
of 034 now leaves just one unmarked share. The free coordinate integral
of the difference of translates is at most \(O(N^{-4}\min(1,Nx))\).
Integrate in dx/x to obtain \(O(MN^{-4}(1+\log N))\).
Take respectively \(N=\lfloor n/5\rfloor,\lfloor L/(20\log L)\rfloor,
\lfloor L/48\rfloor\). This proves the upper bounds.

## Two rectangles with the same outer scale

Use the orbit unit of 028 with singleton completions S and triple
completions G. For \(a=1/256,\ 0<v<a,\ 8v<B<1/8,\ 2<\lambda<3\),
now using v as the small scale, set
\[
 s=B/2+\lambda v,\qquad d_j=(B+jv)/2,\quad e_j=(B-jv)/2,\quad j=1,2 .
\]
At each j take the mixed rectangle of 028 with both steps \(v/8\).
More explicitly its four corners have gaps
\(D=d_j\pm v/8,\ F=e_j\pm v/8\), signed by the product of the two signs.
Set
\[
 b,c=(1-s\mp D)/2,\qquad x,y=(s\mp F)/2.
\]
At each corner use
\((b,c,x,y)-G(b,x)-G(b,y)-G(x,y)+S(b)-S(c)+S(x)+S(y)\).
We have \(0<F<D<s<1/4,\ b>1/3,\ c<1/2,\ v<x<3v,\ B/2<y<B\)
and \(g=1/2-b-y=(D-F)/2\in[3v/8,9v/8]\).
Thus precisely bx, by and xy are visible pairs. Each corner preserves
all marks and pinning. Within each rectangle all S and G(x,y) cancel.

Subtract rectangle 2 from rectangle 1. By the
[mixed differences](r32_inkcross.md) the resulting prices are
\[
 T=-3v^3/16,\qquad
 E_t=\frac{8}{\cosh t-1} f(tv),\qquad
 f(z)=\sinh(3z/2)\sinh(z/2)\sinh^2(z/8).
\]
Indeed \(\sinh(td_j)\sinh(te_j)=(\cosh(tB)-\cosh(tjv))/2\).
Both prices are independent of B. Integrate against
\(W(v/a)\,dv\,dB\,d\lambda/(512 B)\) with \(|W|\le1\).
This has finite total variation. The B integral supplies
\(\log(4/u)\) at \(u=v/a\), so any effective weight
\(w(u)=W(u)\log(4/u)\) with \(|w(u)|\le\log(4/u)\) is available.

**Density checks.** On the ordered chart to (b,s,x) the absolute
Jacobian is \(v(D-F)/(8v)=(D-F)/8\ge3v/32\), by differentiating
(s,D,F) first. Omitting the common 1/512, each Lebesgue density costs
at most \(32/(3vB)\). Multiplication by \(bcxy\le3vB/4\)
costs at most 8 per corner. For G(b,x), integrate over y at fixed b,x.
The fiber length is at most \(9x/8\) by the gap g. The integrand is
at most \(32/(xy)\) and the triple product at most \(x/4\).
Since \(y>x\), the cost is at most 9. For G(b,y) hold g fixed and
integrate over \(x<8g\) with \(v\ge8g/9\) and \(B\ge y\). Multiplying
by the triple product at most \(y/4\) costs at most 24. Across eight
corners the quadruple and triple density costs are at most \(1/8\)
and \(33/64\) respectively. As in 028 start with the
[triangle law](r31_halftriangle.md) or reference. All changed regions
start at density one.

## Localizing the cubic gain

For integer \(n\ge64\) write \(w_p(u)=\sin((2p+1)\arccos u)\).
Take
\[
 w_*(u)=\frac{\log n}{2n}\sum_{p=3n}^{4n-1}(-1)^p w_p(u).
\]
The signed harmonics are cosines at \((2p+1)\arcsin u\).
The geometric series bounds their sum by \(\min(n,1/u)\), giving
\(|w_*|\le\frac12\log(4/u)\) since \(u\log(4/u)\) increases on (0,1].
By 028, for \(m=2p+1\),
\[
 \int_0^1 u^3 w_p(u)\,du=\frac{6(-1)^p}{(m^2-4)(m^2-16)},\qquad
 \int_0^1 u^{2k}w_p(u)\,du=\frac{\pi C_{kp}}{4^{k+1}},
\]
where \(C_{kp}=\binom{2k}{k-p}-\binom{2k}{k-p-1}\) is zero for k<p.
Thus the cubic integral of the packet is at least
\(3\log n/(8n)^4\). Multiply by \(3a^4/(16\cdot512)\) for the T drop.

This already gives both noisy lower bounds. Indeed all even terms
below degree 2n vanish, and \(\int|w_*|\le1+\log4\). The degree l
coefficient of f is at most \((9/4)^l/l!\). Hence the normalized error
is \(O((9a/4)^{2n})\) on the whole positive axis by summing against
\(\cosh t-1\), and \(O((9a/4)^{2n}/(2n)!)\) on (0,1] by using
\(\cosh t-1\ge t^2/2\) and a geometric tail. Take \(n=\lceil L\rceil\)
or \(n=\lceil L/\log L\rceil\) respectively.

## Exact node correction with a negligible loss

Correct each unsigned packet harmonic p separately by a linear
combination of harmonics indexed \(i=n,\ldots,2n-1\). Write
\(z_j=t_j^2\) in increasing order. Removing common positive row
factors, the equation matrix has columns
\[
 H_p(z)=\sum_{k\ge n} c_k C_{kp} z^{k-n},\qquad
 c_k=[z^{2k}]f(z)\,(a/2)^{2k}.
\]
For \(k\ge n,\ c_{k+1}/c_k\le1/(1000n^2)\).
Indeed \(f(z)\) is a positive constant times \(z^4\mathbb E e^{zX}\)
where X sums four independent uniform variables on symmetric intervals
of radii \(3/2,1/2,1/8,1/8\). Use \(|X|\le9/4\) and the factorial
ratio \(1/((2k-2)(2k-3))\).

Replace rows by successive divided differences at the first
\(i-n+1\) nodes, for \(n\le i<2n\). Divide row i by \(c_i(2n)^i\)
and multiply column p by \((2n)^p\). The determinant of the first
n scaled columns (indices n through \(2n-1\)) is at least one.
Indeed by the positive-minor proof of 028 the Cauchy-Binet term
\(k=n,\ldots,2n-1\) gives exactly the node Vandermonde times
\(\prod c_i\) before these operations. All other terms are nonnegative.
Divided differences divide out that Vandermonde, and the scalings
cancel the remaining product.

Every scaled entry, including any packet column, is bounded by 9.
In fact even the sum over all columns \(p\ge n\) in row i is bounded
by 9. The divided difference of \(z^{k-n}\) vanishes for \(k<i\)
and otherwise is bounded by \(\binom{k-n}{k-i}\le k^{k-i}/(k-i)!\)
by iterated Rolle. Use \(C_{kp}\le(2k)^{k-p}/(k-p)!\) for \(p\le k\).
Writing \(l=k-i\), summation over p bounds row i by
\[
 \sum_{l\ge0}\frac{(2k/(1000n))^l}{l!} e^{k/n}
 \le\frac{e^2}{1-6e^2/1000}<9,\qquad k=i+l .
\]
Here \(k/n\le2+l\le3l\) for positive l and \(l!\ge(l/e)^l\).
The same row bound applies after replacing a column by a packet column,
so the determinant of any such replacement has modulus at most \(9^n\)
by the product of row sums.

Cramer's rule and undoing the column scaling now bound each original
correction coefficient by \(9^n(2n)^{i-p}\). Its sum over i is at most
\((9/(2n))^n<10^{-4}\) for each packet harmonic. For the accumulated
weight budget use the stronger bound
\((\log n)(9/(2n))^n/2<1/2\), so that the corrected packet still fits
\(\log(4/u)\). Its cubic loss is at most
\(3(\log n)10^{-4}/n^4\), since each low harmonic costs at most
\(6/n^4\). This is strictly smaller than the lower estimate for the
uncorrected packet by a fixed factor. The corrected rates vanish
exactly, proving the first lower bound.

## Scope of the replay

Run r32_lastlog.py beside the JSON. It checks rational geometry,
density and scaling budgets. The red control perturbs the second B
and exposes the surviving outer scale at degree four. The analytic
proof includes the general determinant estimate and uses the ballot
path positivity of 028. These are paper arguments.
