# A prime-free law below cap two on the quarter-to-third band

[Elementary integration + rational checks | Type I below 1/4, subset pinning on [1/4,1/3]]

The prime has reference mass one. On lists of k shares summing to one,
use the reference measure with density \(1/(k!\prod_i x_i)\) in the first
k-1 coordinates. Require density one on every list having a nonempty
subset of total in [1/4,1/3]. For every marked sublist of total strictly
below 1/4, require zero deviation on integrating over completions.
Equivalently the signed change of measure, summed over choices of the
marked sublist, has zero marginal there, including zero total change
for the empty mark. All deviations below have finite mass.

**Result.** These rows admit a prime-free density between zero and
1.99. This contradicts extending the semiprime-only formula from
room 024 to this band. It leaves the formula under its stated
hypothesis \(2\alpha\le\beta\) intact. It says nothing about
Type I through 1/2 or about shifted primes.

## How the extra mass arises

Write \(r=99/100\), \(I=(1/12,1/4)\), and
\(d\nu(x)=dx/[x(1-x)]\), the semiprime measure with the smaller
share x. Start all densities at one. First increase by r on
semiprimes with smaller share in (1/3,1/2). This supplies
\(r\log2\) with no small mark.

On triples with two small shares x,y in I and \(x+y>1/3\),
decrease the density by \(q(x)q(y)\) defined below. The third
share is above 1/2. Only singletons x,y are visible to Type I.
At full deletion the loss in the x marginal relative to d nu is
\[
 c(x)=(1-x)\int_{1/3-x}^{1/4}\frac{dy}{y(1-x-y)}
 =\log\frac{1/6}{(1/3-x)(3/4-x)} .
\]
There is another way to supply this singleton besides increasing
the semiprime at x. A triple with x in I and both other shares
above 1/3 has no other small mark. Its unit contribution is
\[
 h(x)=\frac{1-x}{2}\int_{1/3}^{1-x-1/3}\frac{dy}{y(1-x-y)}
 =\log(2-3x).
\]
The half accounts for interchange of the two large shares. Both
triple regions and both semiprime regions avoid the pinned band,
including every subset of size two or more.

Take \(q(x)=\min(1,r(1+h(x))/c(x))\).
Write s(x) for the actual marginal loss, using the same integral
as c with the factor \(q(x)q(y)\). Then
\(0\le s\le qc\le r(1+h)\). Increase the small semiprime by
\(b=\min(s,r)\) and the triple with two large shares by
\((s-b)/h\). Both increments lie in [0,r]. Every nonempty
mark now balances exactly.

Let D denote the deleted triple mass. Its singleton loss integrates
to 2D and all replacements carry just one mark each. Net composite
gain is therefore \(r\log2+D\). As this exceeds one below, divide
all changes on composites by this gain and delete the prime. This
restores the empty row, preserves pinning and keeps the cap.

## A rational margin

The full deletion has mass \(D_0=\tfrac12\int_I c\,d\nu\).
Set \(z=x/(1-x)\), so \(d\nu=dz/z\) and
\[
 c=\log(2/3)+2\log(1+z)-\log(1-2z)-\log(1-z/3).
\]
This is zero at \(z=1/11\). All nonconstant power coefficients
are positive. Subtract the series at the left endpoint and integrate
through \(z=1/3\). Using \(\log(11/3)<13/10\) gives
\[
 D_0>\frac12\sum_{j=1}^{12}\frac{2^j+3^{-j}+2(-1)^{j+1}}j
 \left(\frac{3^{-j}-11^{-j}}j-\frac{13}{10}11^{-j}\right)
 >0.31965.
\]

By \(1-q(x)q(y)\le(1-q(x))+(1-q(y))\),
\[
 D_0-D\le\int_I(c-r(1+h))_+\,d\nu.
\]
The function inside the positive part is increasing and convex.
At \(x_0=477/2000\), c is below 1.235 and h above 0.25.
At 1/4, c is below 1.3864 and h above 0.223. Thus the loss
integrand relative to d nu is zero up to x0 and bounded thereafter
by the line from zero at x0 to 0.176 at 1/4. On this interval
\(x(1-x)>0.18\). Consequently
\[
 r\log2+D >
 0.99(0.6931)+0.31965-\frac{0.176(1/4-x_0)}{2(0.18)}
 =\frac{9001771}{9000000}>1.
\]
Log lower bounds use four positive terms of twice the artanh series,
and the log 4 upper bound adds its geometric remainder. Upper bounds
on log(11/3) and c(x0) use the exponential series through degree eight.

## Scope of the covering argument

Under \(2\alpha\le\beta\), a list missing the band can still have
small shares, for instance (0.01,0.99) at [1/6,1/3]. But their sum
must be below alpha, by adding them until the first crossing.
If there are any, summing the alternating signs of all their subsets
gives zero. Only lists entirely above beta survive with nonzero
coefficient. This is consistent with the finite check in 024.
Here two small shares can jump across the band, and the omitted
coefficient is instead \(1-2=-1\).

GapBand.lean checks six finite gates. The exact replay verifies the
budget and bounds. The red arm removes the second recovery region,
losing the endpoint chord test. The integrations and the construction
are analytic arguments on paper.
