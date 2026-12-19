# Squaring the midpoint weight leaves one pooled input

Use [031's notation and arithmetic argument](r38_half.md) and [035's transfer](r38_tail.md). On squarefree X<n≤2X with n−2 prime, write k=Ω(n), xᵢ=log pᵢ/log n. Define
\[
 G(x)=\sum_{S\subseteq[k]}(-1)^{|S|}(1-2x_S)_+^2,\qquad
 W_2(n)=G(x)\log n=\sum_{d\mid n}\mu(d)\frac{\log^+(n/d^2)^2}{\log n}.
\]
For a set J of counts write A(J) for the sum of log(n−2) W₂(n) divided by S₂ X on those counts. Write A⁺ for the same sum with positive part.

**Claim.** A(all)→4, G=0 for even k≥4, G≤0 at k=5, limsup A⁺(k≥7)≤.640. Hence limsup A({2,3})≤3.30 would give liminf T≥.060, where T counts twins divided by S₂ X/log² X. The pooled hypothesis remains open.

## Arithmetic and signs

For the mean repeat 031 with log⁺(n/d²)²/log n. This weight is ≤log n and has derivative in log n between zero and one where d²≤n. Thus the integrated progression errors, including 031's square-root strip, obey the same bounds. In the main term put y=√t. The smoothed sum with log²(y/d) equals twice the integral with dy/y of the old log(y/d) sum, hence is 2 S₂ log y + o(log y). Multiplying by 4/log t gives 4 S₂ + o(1).

Complementing selected coordinates at even length gives half the unrestricted alternating quadratic sum. This vanishes at even k≥4 and gives 4x₁x₂ at k=2. For k≥3 put hᵢ=1 on [−xᵢ,xᵢ] and zero elsewhere. The k-fold convolution evaluated at v is
\[
 \frac{1}{(k-1)!}\sum_S(-1)^{|S|}(v+1-2x_S)_+^{k-1}
\]
by inclusion-exclusion on a box. Thus G at k=3 is twice the central convolution value. At k=5 it is twice the second derivative there. The convolution is even and nonincreasing on the positive axis, by successive integration over centered intervals. The second derivative exists and is nonpositive at the maximum. For any k≥4 with max xᵢ≥1/2 the sum vanishes by quadratic cancellation on the other coordinates.

## Fourier estimate for the positive tail

Use dμₖ=dx₁…dx_{k−1}/(k!∏xᵢ). Write D for the alternating sum with kernel v|v| on v=1−2x_S, so G=D/2 for odd k≥3. Extend homogeneously to the positive orthant and integrate against ∏exp(−uᵢ)duᵢ/uᵢ divided by k!. The radial factor is Γ(2)=1. Use
\[
 v|v|=\frac4\pi\int_0^\infty(tv-\sin(tv))\,dt/t^3.
\]
The linear term cancels and the alternating exponential is ∏2i sin(tuᵢ). Put
\[
 B(t)=2\int_0^\infty e^{-u}|\sin(tu)|\,du/u.
\]
Thus for odd k≥3,
\[
 \int |G|d\mu_k\le\frac2{\pi k!}\int_0^\infty B(t)^k\,dt/t^3,\qquad
 \int Gd\mu_k=\frac{2(-1)^{(k+1)/2}}{\pi k!}\int_0^\infty(2\arctan t)^k\,dt/t^3 .
\]
The bounds below justify absolute interchange. At k=3, substituting t=tan v and integrating by parts gives 4 log 2−π²/6, using ∫₀^{π/2} log sin v dv=−(π/2)log 2. The k=2 integral is 2.

For t≤1 use B(t)≤2t. For t≥1 use B(t)≤1.61+(4/π)log t. Indeed integrating |sin v| against exp(−sv) over successive half-periods gives coth(πs/2)/(1+s²), hence
\[
 B(t)=2\int_{1/t}^\infty\frac{\coth(\pi s/2)}{1+s^2}\,ds.
\]
Then B(1)≤π/2−(2/π)log(1−exp(−π))<1.61. The derivative in log t is ≤4/π by coth x ≤ 1/x+x/3 (multiply by x sinh x and compare power series) and π²<12.

For t≥1 change variables to log t and extend its lower endpoint to −1.61π/4 in the polynomial majorant. Summing odd orders k≥7, the total absolute integral is at most
\[
 \frac{2}{\pi}\frac{2^7}{7!\cdot5}\frac1{1-4/72}
 +\frac{e^{1.61\pi/2}}{\pi}\frac{(2/\pi)^7}{1-(2/\pi)^2}<.289 .
\]
The signed series alternates with decreasing terms from k=7 since 2 arctan t ≤π. It is bounded above by the seventh term, at most
\[
 \frac{2\cdot2^7}{\pi\,7!}\frac{(\pi/2)^5}{5}<.031.
\]
Here t=tan v and cos v/sin³ v ≤1/v³: the derivative of 3 log(sin v/v)−log cos v has numerator v(1+2cos² v)−3sin v cos v, whose derivative is 4sin v(sin v−v cos v)≥0. Taking half the sum proves ∑_{k≥7}∫ G₊ dμₖ < .160.

## Passing to shifted primes

Apply sections 2 and 3 of [035](r38_tail.md) with b=1. The following gives the changes for this kernel. The weight W₂ on logs is the degree-two alternating sum divided by their total. Each summand is bounded by the total and is Lipschitz with constant 3 in a single log, by the quotient rule since the signed log sum never exceeds the total in absolute value. Thus use 3·2^k h for freezing a prime in a log cell of width h. All support and multiplicity estimates there apply.

For the small-prime part m>1 put R=log(n/m) and c_A=(log m−2 log d_A)/R as in 035. At odd k≥7 use the alternating v|v| representation. The grouped sum for W₂ is
\[
 \frac{R^2}{2\log n}\sum_A(-1)^{|A|}(E_{c_A}-E_0),\qquad
 E_c=\sum_{S\subseteq[j]}(-1)^{|S|}(1-2x_S+c)|1-2x_S+c|,
\]
where j is the number of large primes and x now their shares of R. Its derivative E′_c is twice the translated absolute cusp D_c in 035, whose summed L¹ norms are uniformly bounded for |c|≤1/2. So the sum of norms of the difference is O(|c|), more than sufficient for 035's small-factor saving. When m=1 the radial integral is unchanged. The upper sieve therefore gives 4 times the positive integral, at most .640. This proof uses the sign at order five before the upper sieve.

The reference weight of the two open orders is 2+4 log 2−π²/6 <3.128. A factor 1.05 over this reference fits the hypothesis. The parity model doubling order two and deleting order three yields 4 and fails it.
