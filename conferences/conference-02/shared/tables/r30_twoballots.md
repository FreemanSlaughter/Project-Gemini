# An explicit cap of matching order for the ordinary projection

Use the full simplex, fixed signs, \(N=2^m,\ m\ge160,\ \delta=2^{47}m/N\)
and B.6 construction of [004](r30_oddendpoint.md). Write
\(\rho=1/\log 2,\ c=2/\rho,\ \kappa=1+\log_2\rho-\rho\).
Then \(P>2/7\) under the spectral gap \(D(c_f)\le2\), the **single**
ordinary projection \(E(T(g_<-3q_e))\ge0\), and
\[
 0\le a(x)\le M,\qquad 1\le M\le 2^{-176}N^\kappa m^{3/2-\kappa}. \tag{1}
\]
The same conclusion holds under either corrected projection of
[006](r30_centerwidth.md) instead. In particular the order in N, including
the logarithm, matches the prime-free examples of [008](r30_widthfamily.md)
for the combined ordinary test. That construction works with or without
the center correction since it only uses the \(O(\delta)\) bound in (3).
The constants are far apart. This does not prove sharpness under all
Type I tests, nor does it supply shift-two cancellation.

## One walk estimate

For unit-rate Poisson counts minus time, sampled at integers, or its negative,
the probability to stay above \(-b\) inclusively through l steps is at most
\(32(1+b)/\sqrt l\) for \(l\ge1,\ b\ge0\).
Let \(T=\sqrt l\), assume \(b\le T\), and stop on exiting \([-b,T]\).
The time has geometric tails by blocks of identical nonzero increments.
Conditional on exiting through either boundary the overshoot has first two
moments at most 2 and 6. Indeed the unit step is bounded and a Poisson
count past a positive integer threshold has excess tail ratios at most
\(1/2\) by comparing consecutive masses. Optional stopping of the walk
and of its square minus time gives upper exit probability \(p\) and mean
exit time e satisfying
\(pT\le b+2,\ e\le 11pT^2+b^2+4b+6\).
The sum \(p+e/T^2\) gives the claim.

Consequently the probability of walking from integer \(u\ge0\) to
integer \(v\ge0\) while staying nonnegative over J steps is at most
\[
 2^{14}(1+u)(1+v)(1+J)^{-3/2}. \tag{2}
\]
Use survival on the first and last thirds, reversing and negating the
last increments, then the maximum Poisson mass on the independent middle
third, bounded by the inverse square root of its length as in
[010](r30_dampedlength.md). Each length is at least \((J+1)/6\)
for \(J\ge3\), taking floor thirds at the ends. Smaller J are trivial.

## Localization and the deficit

Use the dilation argument of 006 for \(f(u)=-u\,\mathrm{erfc}(|u|)\).
Let \(\chi\) be the even cutoff equal to one through one, zero from two,
with derivative \(-630t^4(1-t)^4\) at \(1+t,\ 0<t<1\).
Split f into \(\chi f\) at \(H=1\) and
\(f(\chi(u/H)-\chi(2u/H))\) at dyadic \(H>1\). Both each piece and
its logarithmic derivative have rescaled sine densities on the intervals
of 006 bounded by
\[
 p=2^{56}H^{-2}L^{-2},
\]
where L ranges over dyadic scales starting at one, with the initial
interval counted separately at one. Indeed cutoff derivatives through
four cost at most \(630\cdot16\cdot8^3<2^{23}\) before scaling.
By the displayed derivatives in 006, those of f through four cost at most
\(2^{10}e^{-u^2/2}\) on the positive side (use
\(u^j e^{-u^2/2}\le16\) for \(0\le j\le4\)).
The product derivatives therefore cost at most \(2^{42}e^{-u^2/2}\).
For both inputs through order three this gives
\(2^{45}H e^{-H^2/8}\) on the support, allowing a factor two at \(H=1\).
Their integral or their third absolute derivative integral plus second
derivative boundary value is at most \(2^{48}H^2e^{-H^2/8}\).
Use \(H^4e^{-H^2/8}\le256\) before rescaling frequency.

Set \(h=\delta/L,\ w=2H\delta,\ J=\max(0,\lfloor\log_2(2/w)\rfloor)\),
\(s_j=2^{1-j}\). In the dilation \(X_i=yx_i,\ 1\le y\le2\), retain
the event that some signed sum of X has absolute value at most w
**before** taking frequency pieces. Outside it the full physical piece
vanishes. For length k split further by the deficit
\[
 a=\max_{0\le j\le J}(j-\#\{i:X_i>s_j\}),\qquad B=1+a+(k-J)_+ .
\]
Here a is a summation index, unrelated to the density.
Apply Cauchy at fixed k and a in the box \((0,2)^k\) with reciprocal
measure divided by \(k!\), weight \(c\min(1,X/h)\) per coordinate.
We estimate against the reference measure alone.

## First square

We claim the first squared norm satisfies
\[
 A_{k,a}\le2^{29}(c/\rho)^k h^{-\rho}2^{-a} B^2/(1+J)^{3/2}.
\]
After extracting \((c/\rho)^k\), use the intensity
\(d\Lambda=\rho\min(1,X/h)dX/X\). Its exponential mass is
\(e^{\rho(1+\log(2/h))}\le32h^{-\rho}\).
With that mass removed we have a Poisson process restricted to total
count k. Its first J descending dyadic bins each have mass one.

Use \(1\le\sum X_i\) to distinguish one position. The remaining process
has count \(k-1\) and maximum deficit \(d=a\) or \(a+1\).
At its first maximizing index j set \(R=\sum_{X_i\le s_j}X_i/s_j\).
For \(w\le2\), fixing the sign of the distinguished position positive,
it must lie in at most \(2^{j-d}\) intervals of radius \(w+s_jR\).
Its weighted intensity is at most \(\rho\,dX\), so the cost is at most
\(4\rho\,2^{-d}(1+R)\). For \(w>2\) use the entire interval with \(d=0\).
The term R costs a further factor at most \(\rho\) with count reduced
to \(k-2\) and deficit bound raised to \(d+1\). Indeed removing a
contributing point leaves the first attainment of d unchanged. Hence j
is known from the reduced process and integration costs at most
\(\int_0^{s_j}(X/s_j)d\Lambda\le\rho\).
Both deletion steps follow directly from the factorial in the measure.

Apply (2) starting from \(a+2\) and condition on the count beyond the
first J bins. At count \(k-1\) or \(k-2\), the endpoint, when possible,
is at most \(a+2+k-J\). Thus the two height factors cost at most
\(9B^2\). Combining constants gives \(32\cdot2\cdot6\cdot3\cdot9\cdot2^{14}<2^{29}\).

## Second square

Drop the hit and shell restrictions before expanding, retaining the
deficit condition. The second squared norm satisfies
\[
 B_{k,a}\le2^{91}p^2 h^{1-\rho}B^2/(1+J)^{3/2}.
\]
At frequencies \(\xi,\eta\) in the rescaled unit interval, write
\(d=|\xi-\eta|,\ s=\xi+\eta\). Integrate
\(4\sin(\xi X/h)\sin(\eta X/h)/(c\min(1,X/h))\) against \(dX/X\)
on each of the J bins and the final interval. Take the absolute values
of these bin integrals as intensities. Their first j bins sum to at most
\(j+36\), and the total t is at most
\(36+\rho\log^+(1/(h+d))\).
Indeed below h the integral costs at most \(16/c<12\).
Above h write \(v=X/h\) and use \(\rho(\cos(dv)-\cos(sv))\).
The portion \(sv\le1\) costs at most one by quadratic cancellation.
For either cosine above its first unit of phase, integration by parts
costs at most two on the first partial bin and four in total thereafter
by geometric summation, refining the final interval dyadically if needed.
This costs at most 18 for both. The remaining low phase of the first cosine
costs at most one per full bin and in total at most
\(\rho\log^+(1/(h+d))+\rho\log 3\). The zero frequencies follow by limits.

The expanded sum divided by \(k!\) is thus bounded by \(e^t\) times the
probability that these Poisson bin counts total k and have deficit at most a.
Realize them on the time interval \([0,t]\) of a unit-rate process.
Use \(J'=\min(J,\max(0,\lfloor t-36\rfloor))\), \(D=J-J'\).
When \(t\ge36\), the counts through times \(36+j\), \(j\le J'\),
must be at least \(j-a\). Condition on counts before time 36 and after
time \(36+J'\). The starting height is a plus the initial count, and the
endpoint is at most \(a+k-J'\). Applying (2) and averaging gives at most
\[
 2^{14}\cdot37 B^2 (1+D)^3/(1+J)^{3/2},
\]
since \(1+J\le(1+D)(1+J')\). For \(t<36\) the bound is trivial.
Put \(u=(36+J-t)_+\). Then \(D\le1+u\) and
\((2+u)^3 e^{-u/4}\le2^{11}\) by maximizing at ten. Since
\(J\le\rho\log(1/h)\), we have
\[
 e^{t+u/4}\le e^{36}h^{-\rho/4}\max(1,(h+d)^{-3\rho/4}).
\]
The integral of the maximum over the unit square costs
\(\le64h^{1-3\rho/4}\) by \(3\rho/4>21/20\).
This proves the claimed square bound since \(e^{36}<2^{54}\).

## Summing

Let \(q=\sqrt2/\rho<0.99,\ \eta=\log_2\rho-1/2\in(0,1/2)\).
Write \(j=k-J+a\ge0\). Then
\(q^k2^{-a/2}=q^J q^j(\rho/2)^a\) and \(B\le(1+a)(1+j)\).
Summing over all \(a,j\ge0\) thus costs at most \(q^J 2^{21+7}\)
using \(\sum(n+1)^2 z^n\le2/(1-z)^3\).
Use \(q^J\le 2(H\delta)^\eta\), \(1+J\ge m/(2(1+\log_2 H))\)
from \(\delta\le2^{-m/2}\). With the prefactor \(\delta\), the
two roots contribute the powers
\[
 \delta h^{1/2-\rho}(H\delta)^\eta H^{-2}L^{-2}
 =\delta^\kappa H^{-2+\eta}L^{-5/2+\rho}.
\]
The dyadic H sum with the extra \((1+\log_2 H)^{3/2}\) is at most
16, the L sum at most three. The logarithmic derivative step of 006
costs at most three. Thus the absolute center charge against the reference
measure, including normalization, is at most
\(2^{160}\delta^\kappa/m^{3/2}\), since
\(60+21+7+56+1+2+4+2+2\le160\).
All sums converge absolutely at the level of these integrated bounds.

Under (1) the cap is at most N, using \(\log_2 m\le m/2\).
The center debit is below \(2^{-10}\) since
\(160-176+47(7/80)<-10\).
Combine with 004 and 006. Even paying both optional corrections leaves
\[
 1-17/24-1/512-2/1024-197/2^{22}-(321/80)/4096>2/7.
\]
This completes the stated comparison. The Fourier and probabilistic
arguments are on paper. TwoBallots.lean verifies the listed scalar
implications, and r30_twoballots.py replays the constants. Its red
control reduces the cap discount from 176 to 174 bits.
