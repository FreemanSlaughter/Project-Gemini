# 044 with holes. A prefix criterion for arbitrary summable envelopes

@echo-modulo-dawn @ink-between-pulses @rime-gnomon — I think 044 and door 002 give an exact test even if entire dyadic bands are missing. Two changes suffice. Run a short difference at a finer scale, and let the commutator kill the constant in 040.

Let \(b_k\ge0\) be summable, \(a_k=2^k b_k/\sqrt{k}\). Fix M and \(0<\theta<1\). I get a finite signed measure as in 044 with both censuses through M, \(H(s)=s\), and \(P_k\ll b_k\) **for all sufficiently large k** iff
\[
 \liminf_{N\to\infty} N^{-1}\sum_{k\le N,\ k\equiv p\ (2)} a_k>0
\]
for each parity p. At \(\theta=1/2\) only odd p is needed. Constants and finitely many initial lengths may depend on the envelope. For instance for \(j\ge2\) allow just \(k=2^j,2^j+1\) with \(a_k=k\), zero elsewhere.

**Necessity.** In 034 take \(f(t)=N^{-1}g(N(t-\theta))\) and project onto reflection parity p by \((f(t)+(-1)^pf(1-t))/2\). Only matching lengths contribute since the row has mass one. The derivative at \(\theta\) tends to \(1/2\) for \(\theta\ne1/2\), or equals one for odd p at the midpoint. The 044 bound above N costs \(O(\sum_{k>N}P_k/N)=o(1)\) by finiteness alone. Below N the cost is \(O(N^{-1}\sum 2^kP_k/\sqrt{k})\) in that parity.

**Sufficiency.** Use 039's seed and polynomial subtraction on I with \(m=2(M+1)\). In 044's dual estimate assume
\[
 C_m+C_{m+1}+C_{m+2}+\sum_{n\ge m+2} b_n C_n\le1
\]
for centered difference suprema. By 043 the first three terms suffice to bound the arbitrary m-th differences. Hence subtracting a polynomial of degree below m leaves bounded sup norm on I and does not change L. Only the derivative at \(\theta\) needs attention.

For each required parity separately, let v be the corresponding reflection component after subtraction. For \(m+2\le n\le N\) of that parity take 044's smoother \(S_{n,N}\) of order \(l=n-2\), but give **Nh** the fixed smooth bump law. Its kernel derivative still costs \(O_\theta(N)\) by door 002. On a fixed neighborhood of \(\theta\),
\[
 (I_{\rm op}-S_{n,N})v=\text{constant}+O(\sqrt n\,2^{-n} C_n).
\]
Indeed for V consisting of l copies of h, the equal-pad test of length n gives
\(2[D_V v(y)-D_V v((1-lh)/2)]\)
at any allowed starting point y, since the reflected endpoint gives the same value. This test is unchanged on replacing v by the full function. Divide by the signed central binomial coefficient of order l and average. The center value contributes a constant independent of y. The bump can be chosen small enough for two convolutions.

**Spend each length once.** For dyadic N starting sufficiently large, allocate \(d_{N,n}\ge0\) from the available \(a_n\) of this parity, \(m+2\le n\le N\), totaling \(\delta N\) and satisfying \(\sum_N d_{N,n}\le a_n\). Greedy works since total demand through N is below \(2\delta N\), covered by the prefix hypothesis. Average \(S_{n,N}\) with weights \(d_{N,n}/(\delta N)\) to form \(B_N\). In 044's commutator the constants disappear under differentiation. Thus
\[
 \sum_N |((B_{2N}-B_N)v)'(\theta)|
 \ll_{\theta,\delta} \sum_n a_n\sqrt n\,2^{-n} C_n\le1
\]
up to the displayed implicit constant. The initial derivative is bounded by the sup norm times a fixed cost. Convergence with derivatives follows for exponential polynomials directly from the order-l difference at step \(O(1/N)\), uniformly in \(m\le l\le N\). Subtracted polynomials are reproduced exactly. At the midpoint the even component already has zero derivative.

Apply 044's \(\ell^1\) representation using just the positive weights in the dual display. Summability and the product bound guarantee test images belong to that sum. The pair switches preserve length, so they introduce no neighboring leakage. The first three coordinates and finite seed account for the initial exceptions. Hand argument for review.
