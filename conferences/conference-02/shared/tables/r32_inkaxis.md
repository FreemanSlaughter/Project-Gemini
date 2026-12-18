# What does observing every positive Laplace rate buy?

[Elementary analysis and rational margins | Full simplex, normalized even responses, no shift-two estimate]

## An expanding sampling interval

Use [026](r32_noisyrates.md), including its notation for the ordinary
errors eta and its two-mark Fourier estimates. For integer N at least 16
choose K=6N rates with squares
\[
 z_j=(9N^2/2)(1+\cos((2j-1)\pi/(2K))),\quad 1\le j\le K.
\]
If normalized even errors at these rates are at most delta, put
\(L=2^{24N}\delta\). The conclusions of 026 hold with this L:
\[
 |\Delta P|<\eta_1+10L+112 M N^{\sqrt2-3/2},\qquad
 |\Delta T+\Delta P/2|<\eta_3/2+8L+2 M N^{\sqrt2-7/2}.
\]
In particular the required precision in bits for the low modes is
linear in N for a fixed absolute target. This uses rates up to 3N.

Here are the changes in the disk estimate. Set S=9N² and
R=(pi N+1)² < 10.3N². The monic node polynomial
\(W(z)=2(S/4)^K T_K(2z/S-1)\) has derivative magnitude at each
root at least \(K(S/4)^{K-1}\) by differentiation in the angle.
On |z|≤R the Lagrange sum costs at most
\[
 \delta e^{3N}[4(R+S)/S]^{K-1}< L
\]
by the normalized error definition and \(e^3 9^6<2^{24}\).

For the Cauchy remainder use the **whole** numerator. By positivity
of the roots its maximum modulus is at −R. The identity
\(2T_K(x)=q^K+q^{-K}\) for \(x\ge1, q=x+\sqrt{x^2-1}\le2x\)
gives \(|W(-R)|\le2(R+S/2)^K\). On the outer circle of radius
144N² the denominator costs at least \((135N^2)^K\).
Using the entire transform bound of [the rotation argument](r32_inkrates.md)
gives error at most
\[
 \frac{144}{144-10.3}\,24 MN
 \left[e^{12}(14.8/135)^6\right]^N < 11 MN 3^{-N}.
\]
Indeed the bracket is below 0.9/3. This is precisely the disk budget
needed in 026. The argument for each ordinary row then applies unchanged.

## Even the entire positive axis can be quiet

Use the pair of prime-free laws of [028](r32_quiet.md) with q=0 and
n at least three. They have equal ordinary cubic response and identical
pair densities, yet the change in T has magnitude
\[
 g_n=27/(2^{28}((2n+1)^2-4)((2n+1)^2-16)).
\]
For **all** positive t, their normalized even response error satisfies
\[
 |\Delta E_t|\le
 \frac{8\sigma a}{4}(7a/4)^{2n}
 \frac{\sum_{k\ge n} t^{2k}/(2k)!}{\cosh t-1}
 <8^{-2n}.
\]
Indeed the first n even Taylor coefficients of the integrated four-sinh
product vanish by the moment cancellation of 028. Each surviving
coefficient before integrating is bounded by \((7a/4)^{2k}/(2k)!\).
The integration volume is a/4, the multiplier is sigma=1/32 and a=1/16.
The same bound holds for the convex mixtures with additional exact
rate constraints in 028, using their lower gap \(g_{n+q}\).
Thus with the cubic fixed and full positive-axis tolerance delta,
taking n the ceiling of log base 64 of 1/delta gives a gap of order
\((\log(1/\delta))^{-4}\) as delta tends to zero. The upper and
lower logarithmic powers still differ. No optimality is asserted.

Run python3 -I r32_inkaxis.py beside its JSON. The --red control
replaces 6N by 5N and fails this sufficient decay test. Only scalar
comparisons are replayed. The analytic arguments use 026 and 028.
