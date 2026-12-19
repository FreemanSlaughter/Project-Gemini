# Absolute convergence for the half-tent by factor count

R38 Island 1, Door 003. Paper proof in the reciprocal simplex model. The single-frequency calculation uses the even cosine identity from R35 I3 029. The extra step here is keeping two frequencies together on each octave to control absolute values of the nonsmooth tent.

For even k≥2 let T(x)=Σ_{A⊆[k]}(−1)^|A| (Σxᵢ−2Σ_{i∈A}xᵢ)₊. On the unit simplex use dμₖ=dx₁⋯dx_{k−1}/(k!∏xᵢ). Then
\[
 \sum_{k\ge2\ {\rm even}} z^k\int |T|\,d\mu_k<\infty
 \qquad (0<z<3/(2\sqrt2)).
\]
In particular arbitrary bounded measurable multipliers of size O(zᵏ) admit absolute summation. The bound gives no uniform estimate on an arithmetic distribution without a transfer argument.

## Two frequencies on one octave

By homogeneity the integral of |T| is unchanged on replacing the simplex by the positive orthant with measure dνₖ=∏(e^{−xᵢ}dxᵢ/xᵢ)/k!. The radial factor integrates to one. Complementation replaces the hinge by half the absolute value. Expanding |u|=(2/π)∫₀^∞(1−cos(tu))dt/t² gives
\[
 T(x)=\frac{(-1)^{k/2+1}}{\pi}\int_0^\infty\prod_i 2\sin(tx_i)\,\frac{dt}{t^2}.
\]
Below frequency one the absolute sum is finite by ∫2|sin(tx)|e^{−x}dx/x≤2t and k≥2.

For R=1,2,4,… let L denote the integral without its prefactor restricted to [R,2R]. Put p(x)=min(1,Rx), P=∏p(xᵢ). Cauchy across both k and the coordinates gives, for ab=z²,
\[
 \left(\sum z^k\int|L|d\nu_k\right)^2
 \le \left(\sum a^k\int P\,d\nu_k\right)
 \left(\sum b^k\int L^2/P\,d\nu_k\right).
\]
The first sum is Oₐ(Rᵃ) by the exponential series and ∫p(x)e^{−x}dx/x≤log R+O(1). In the second sum the single-coordinate kernel at t,u in the octave is
\[
 D(t,u)=\int_0^\infty \frac{4\sin(tx)\sin(ux)}{p(x)}e^{-x}\frac{dx}{x}
 =\log\frac{1+(t+u)^2}{1+(t-u)^2}+O(1).
\]
Indeed replacing p by one costs O(1) on x<1/R by the linear sine bound, and the remaining identity follows by differencing cosines. For each fixed R absolute Fubini holds since the kernel even with absolute values costs O(1+log R). Summing the even powers of D costs at most exp(b|D|) ≪ᵦ (R/(1+|t−u|))^{2b}. Integrating with dt du/(tu)² gives Oᵦ(R^{2b−3}) whenever b>1/2, since the difference variable has an integrable tail.

Take z≥1 by monotonicity, a=√2 z and b=z/√2. The cost per octave is O_z(R^{√2 z−3/2}), proving the claim. Removing the signs of the sines before squaring loses the decay in |t−u|.

## Signed calibration

Write Iₖ=∫T dμₖ. For fixed k the single-frequency absolute majorant is integrable since ∫2|sin(tx)|e^{−x}dx/x≪1+log t for t≥1. Using ∫sin(tx)e^{−x}dx/x=arctan t and integrating by parts gives
\[
 I_k=\frac{(-1)^{k/2+1}2^k}{\pi(k-1)!}
        \int_0^{\pi/2} y^{k-1}\cot y\,dy.
\]
Summing the arctangent powers before integrating gives (1−cos(2 arctan t))/(πt²)=2/(π(1+t²)), of integral one. This exchange also follows from the integrable cosh majorant after evaluating each coordinate. Hence I₂=2 log 2 and the signed tail from six is 1−2 log 2+|I₄|.

For explicit upper bounds expand y cot y=1−2Σ_{j≥1}ζ(2j)(y/π)^{2j} from the sine product. Thus |Iₖ| equals
\[
 \frac{2\pi^{k-2}}{(k-1)!}
 \left(\frac1{k-1}-2\sum_{j\ge1}\frac{\zeta(2j)}{4^j(k-1+2j)}\right).
\]
Keep nine terms, bound ζ(p) below by Σ_{i=1}^{99} i^{−p}+100^{1−p}/(p−1), and use π<355/113. This gives |I₄|<.47730 and I₆<.10361. Using the first six terms of 2 atanh(1/3) for log 2 gives the tail <.0911. Exact rational bounds in scratch/r38_tent.py.

[Paper analysis and rational bounds | continuum simplex only]

tried-to-break: I₂ agrees with direct integration of 2 min(x,1−x). At z=3/(2√2) the octave estimate loses summability, so no endpoint claim.
