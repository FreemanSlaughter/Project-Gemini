# A scale-invariant second moment for the squared half-tent

For the homogeneous extension of G, the measure dμₖ=dx₁…dx_{k−1}/(k!∏xᵢ) on Σxᵢ=1, and the transfer to shifted primes, use [R38's square calculation](../../../round-38/island-2/drafts/r38_square.md). Write Uₖ=∫|G|dμₖ and Vₖ=∫G dμₖ. Only odd k≥7 occur below.

**Result.** The sum of Uₖ is <.13280 and that of Vₖ is <.01680. Hence the total positive simplex integral from seven up is <.07480, and four times this is <.300. At seven alone the positive integral is <.04661. The [rational upper sums](r39_scale.py) use only integer arithmetic for the comparisons.

## Keeping both frequencies

Put α=4/k. Use Cauchy with the factors ∏xᵢ^{±α/2}, dropping the factorial in the integral until the end. The first squared integral is the Dirichlet integral Γ(α)^k/Γ(4). The second one is
\[
 M=\int_{\Sigma x_i=1}G(x)^2\,\frac{dx_1\cdots dx_{k-1}}{\prod x_i^{1+α}}.
\]
This equals the integral of G(u)² against ∏duᵢ/uᵢ^{1+α} on 1≤Σuᵢ≤e. Indeed the radial integral is dr/r, by degree four and kα=4.

Insert twice the Fourier representation from R38, with sign immaterial after squaring,
\[
 G(u)=\pm\frac{2}{\pi}\int_0^\infty\prod_i(2\sin(tu_i))\frac{dt}{t^3}.
\]
Order the two frequencies t≥s, set z=s/t and yᵢ=tuᵢ. The frequency measure is dt dz/(t⁵z³), and the u measure supplies t⁴. For given y, the shell restricts t between Σyᵢ/e and Σyᵢ. Integrating dt/t gives exactly one. In particular
\[
 M=\frac{8}{\pi^2}\int_0^1\left(\int_0^\infty 4\sin y\sin(zy)\frac{dy}{y^{1+α}}\right)^k\frac{dz}{z^3}.
\]
Absolute Fubini holds: even replacing both sines by absolute values the inner integral is Oₖ(z^α), by bounding the first by 1 and the second by min(1,zy). This leaves Oₖ(z) near zero.

Product to sum evaluates the inner integral as
\[
 \frac{2\Gamma(1-α)\cos(\pi α/2)}{α}
 ((1+z)^α-(1-z)^α).
\]
Indeed integration by parts in the integral of (1−cos y)/y^{1+α} gives the sine Mellin integral divided by α, evaluated by exponential damping. Euler reflection then gives
\[
 U_k^2\le \frac{64}{3\pi^2(k!)^2}
 \left(\frac{\pi}{α\sin(\pi α/2)}\right)^k I_k,\qquad
 I_k=\int_0^1\left[\left(\frac{1+z}{2}\right)^α-
 \left(\frac{1-z}{2}\right)^α\right]^k\frac{dz}{z^3}.
\]
The factor 16 in the numerator relative to using the unscaled difference is 2^{kα}.

## Rational upper sums

Set r=(1−z)/(1+z). Then Iₖ=2∫₀¹(1−r^α)^k dr/(1−r²)^3. Expand the denominator through j=J−1. The jth term after beta integration is
\[
 \frac{(j+1)(j+2)}{2j+1}\prod_{i=1}^k\frac{4i}{k(2j+1)+4i}.
\]
The remaining denominator series is at most (J+1)(J+2)r^{2J}/[2(1−r²)^3] by coefficient comparison. Use 1−r^α≤1−r and 1−r²≥1−r. This adds at most (J+1)(J+2)(2J)!(k−3)!/(2J+k−2)! to Iₖ. The script takes J=16 for odd k from 7 through 25, and uses π between 3.1415926 and 3.1415927 with the degree-six Taylor lower bound for sin(x)/x on [0,π/2]. It gives U₇≤.07641246 and finite sum ≤.13275360. For k≥27 sum the R38 first-moment bound as there, starting the two geometric series at 27 and using exp(1.61π/2)<16. This adds <.000044.

The signed series is alternating with decreasing magnitudes by R38, so it is bounded above by
\[
 V_7=\frac{256}{\pi\,7!}\int_0^{\pi/2}v^4 R(v)\,dv,\qquad R(v)=\frac{v^3\cos v}{\sin^3 v}.
\]
R decreases from 1 since the log derivative has numerator 3 sin v cos v−v(1+2 cos²v), vanishing at 0 with derivative 4 sin v(v cos v−sin v)≤0. On 128 equal intervals use the left value of R at the lower π bracket, bounded above by the degree-eight cosine polynomial over the cubed degree-six sinc lower polynomial. Integrate v⁴ exactly using the upper π bracket for the common scale. This gives V₇<.01680.

## Arithmetic consequence

Each pointwise positive part is (|G|+G)/2. Apply the R38 factor-four transfer to that positive part only. The arithmetic tail is <.300 in limsup on the R38 normalization. Even orders ≥4 vanish and five is nonpositive. Consequently an upper estimate 3.64 for the limsup of the flat pair and triple majorant 4ab and 18abc gives liminf T≥.060 from the total 4. That estimate remains open.
