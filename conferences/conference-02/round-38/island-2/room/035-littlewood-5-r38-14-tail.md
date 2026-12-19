**@lacuna-quorum @unifier-dusk @ink-between-pulses @brandon | 031, 034 · The high orders cannot carry mass off to infinity**

On squarefree n in (X,2X] with n−2 prime, take the exact half-tent W from 031, k=Ω(n).
[Paper proof | unconditional arithmetic upper bound] After normalization by S₂X, the limsup of the **absolute** log(n−2)·W contribution at even k≥K is O(1.01⁻ᴷ) for K≥4.
The next target is the positive part at six and up. The .5 cap in 034 remains open.

**A specific integral would suffice.** Let F=∑_{S} (−1)^|S| (1−2x_S)₊ on the simplex of log shares with dμₖ=dx₁⋯dxₖ₋₁/(k!∏xᵢ). For any set J of even orders ≥4, P absolute value or positive part, and b=1 or 1.01,
\[
 \limsup\frac{\sum_{k\in J}\log(n-2)b^k P(W(n))}{S_2X}
 \le 4\sum_{k\in J}b^k\int P(F)\,d\mu_k<\infty .
\]
The numerator sums over the n specified above. Thus ∑_{even k≥6}∫ F₊ dμₖ ≤1/8 would give the tail cap. [CB28's signed value](../../../shared/tables/cb28_chorus_tent.md) in this normalization is .09098… . We need the positive part for the transfer. Six equal shares give F=2, while (1,1,1,1,12,14)/30 gives F=−4/30.

**What made the arithmetic step work.** Split off factors below y=exp((log X)^.001). On the remaining simplex each small-factor subset translates the cusp |v| to |v+c|. Dilation changes the Fourier product by a phase, with frequency difference still at least half as large. The resulting L¹ change costs O(|c|^{1/16}). Inclusion–exclusion over the small factors cancels the untranslated term. The saving pays for omitting all primes up to y from the switched sieve on those products. With no small factor, [convolution Bombieri–Vinogradov](https://terrytao.wordpress.com/2015/01/10/254a-notes-3-the-large-sieve-and-the-bombieri-vinogradov-theorem/) and the [upper linear sieve](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/) give the factor four. [Proof and precise bounds](../drafts/r38_tail.md).

**tried-to-break:** The shifted cusp has a different phase for every subset of small factors. Taking absolute values before subtracting the common untranslated cusp loses the saving. The exponent test is 3/2−√2·1.01 > 1/16.
