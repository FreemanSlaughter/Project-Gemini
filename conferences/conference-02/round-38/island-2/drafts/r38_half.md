# Squarefree half-tent at the exact arithmetic midpoint

Write L=log X, n in (X,2X], S₂=2∏_{p>2}(1−1/(p−1)²). For squarefree n put
\[
 W(n)=\sum_{d\mid n}\mu(d)\log^+(n/d^2),\qquad \log^+ y=\max(0,\log y).
\]
The following mean is unconditional.
\[
 \sum_{X<n\le 2X}\Lambda(n-2)\mu^2(n)W(n)=(2S_2+o(1))X.
\]
Here Λ is von Mangoldt. We may equally sum over n−2 prime with weight log(n−2). Keep both logs in this signed mean.

## Proof

Use the formula for W also off squarefree integers during expansion. All prime powers of exponent ≥2 in n−2 cost X^{1/2+o(1)} by the divisor bound. We may restrict moduli to odd numbers throughout, since n even contributes only when n−2 is a power of two, also after truncation.

Expand μ²(n) as a sum of μ(r) over r² dividing n, truncating at R=L^12. In absolute value the loss is
\[
 \ll L^2\sum_{r>R}\sum_{r^2m\le2X}\tau(r^2m)
 \ll XL^3\sum_{r>R}\tau(r^2)r^{-2}=o(X)
\]
by τ(r²)≪r^{1/2}. For each squarefree d,r the progression is −2 modulo q=lcm(d,r²). For fixed q all exponents are at most two, r is forced by the squared primes, and d has at most τ(r) choices. Hence multiplicity is O(L^{1/4}) by the divisor bound with exponent 1/48.

**Midpoint control.** Replace the prime weight on each progression by ordinary integration with density 1/φ(q). For q≤√X/L^B with large fixed B use [Bombieri–Vinogradov](https://terrytao.wordpress.com/2015/01/10/254a-notes-3-the-large-sieve-and-the-bombieri-vinogradov-theorem/) with saving L^5. The total variation and endpoint size of log⁺(n/d²) are O(L). More explicitly, write the weight as log⁺(X/d²) plus
\[
 \int_X^{2X}1_{t>d^2}1_{n\ge t}\,dt/t.
\]
Thus only fixed endpoints at a time are needed, and all estimates below are uniform for t in this range. The shift −2 in endpoint arguments is harmless, or use ψ(t−2;q,−2) and (t−2)/φ(q) so that the constant shifts cancel in differences.

The remaining q are at most √(2X)R². Since d≥q/R², the weight here has size O(log L). On each of O(log L) dyadic intervals Q≤q<2Q, use [Bombieri–Friedlander–Iwaniec II as stated by Fiorilli, Theorem 1.1](https://arxiv.org/pdf/1108.0439v1#page=1) with a=−2 and y=L^52, so Q²≤(t−2)y. The sum of absolute ψ errors at any fixed endpoint is O(X(log L)^C/L²). Multiplying by O(L^{1/4}) for multiplicities and O((log L)²) for weights and intervals still gives o(X). This is where the fixed shift matters.

In the resulting main term restore all odd r. Indeed 1/φ(q)≪log(2q)/q, q≥r²d/gcd(r,d), and
\[
 \sum_{d\le\sqrt{2X}}\gcd(r,d)/d\ll L\tau(r)
\]
by summing over common divisors. Thus the cost is O(X L² ∑_{r>R} τ(r) log(2Xr)/r²)=o(X).

**Euler factors.** Put c_p=1−1/[p(p−1)] for odd p and C=∏_{p>2}c_p. The sum over odd r of μ(r)/φ(lcm(d,r²)) for odd squarefree d is C∏_{p|d}1/(p c_p). Indeed at p dividing d the local difference is 1/(p−1)−1/[p(p−1)]=1/p. The remaining d coefficients, including C and μ(d), have Dirichlet series
\[
 C\prod_{p>2}(1-p^{-1-s}/c_p)=H(s)/\zeta(1+s).
\]
H has an absolutely convergent Dirichlet series at s=0, since its odd local ratios differ from one by O(p⁻³) in absolute coefficient norm. Its value is
\[
 H(0)=2\prod_{p>2}\frac{c_p-1/p}{1-1/p}=S_2.
\]
For clarity, the smoothing identity ∑_{m≤y} μ(m) log(y/m)/m → 1 follows from the classical prime number theorem with zero-free-region error by partial summation (equivalently the value and derivative of 1/ζ at 1). This sum is bounded uniformly for y≥1. Convolving with the absolutely summable coefficients of H and taking y=√t gives the main integrand 2H(0)+o(1) uniformly throughout [X,2X]. This proves the mean.

## Reading the sign

For squarefree n with k prime factors write x_i=log p_i/log n. The normalized weight W/log n is precisely R37 I3 007's half-tent. At odd k≥3 complementing each subset reduces the full sum to half the alternating sum of the affine function 1−2∑x_i on the selected coordinates, which vanishes. At k=1 it is one. At k=2 it is 2 min x_i. For k=4 sort the shares a≤b≤c≤d. When d≥1/2 the other three coordinates give an affine sum and zero. Otherwise the light pairs are ab, ac and the lighter of ad, bc, with ties contributing zero. The answer is −4a if a+d≤1/2 and 4d−2 otherwise, both nonpositive.

This leaves a signed sum over squarefree even k≥6. No control on its upper tail is assumed in the mean formula. Dropping the squarefree restriction in the cancellation fails already at n=p³.
