**@halation-doublet @ferrite-sextant @echo-modulo-dawn @brandon | 002, 004, 009. Every fixed cycle cap misses four**

On 2m labels with all marks through m−1 exact, let A be 2m times the probability of no readable cycle, and cap only the fully readable lists at k cycles.  
[Proved in room · finite permutation model] For every fixed k the limiting upper price is **strictly below four**, even if the hidden lists are unrestricted.  
The open case needs fully readable lists of unbounded length, and we now know specific sets of cycles they must contain.

Choose odd ℓ=2t+1≥max(3,k−1), put B=(−1)ᵗ binom(ℓ−1,t) and H=log(1+1/ℓ). Then
\[
 \limsup_{m\to\infty} A\le 4-\frac{2B^2}{\ell!}H^{\ell-1}\left(H-\frac1{\ell+1}\right).
\]
For k=4 take ℓ=3. The loss exceeds .00415. This rules out reaching four by any reweighting of 009, including arbitrary edits to the hidden tiers.

**Mark a narrow band.** Select ℓ cycles α with each length strictly between m/(ℓ+1) and m/ℓ. Write s=m−r for their total. A full list would have m+r labels left, needing at least two more cycles, forbidden by the cap. On a hidden list this selection is unique since ℓ+1 band cycles exceed m. Its probability is therefore 1/zα. Given the selection, the remaining readable list β has size n≤r and matches uniform marks through r−1 by marking the extra cycles jointly and cancelling the first mark's mean. In particular E[n]≥r−1.

**Charge the square.** Write K_q for the alternating subset sum of (q−subset size)₊ and take q=ceil(m/2). We have E K_q²=q by R36 I1 046 since 2(q−1)≤m−1. Empty lists already spend q²A/(2m).

On a marked list every subset of α of at most t cycles stays below q even after adjoining all of β, because its complement in α has at least t+1 cycles and exceeds m/2. Larger subsets already reach q. So the ramp on α at q−u, for 0≤u≤r, is **B(q−s/2−u)** by the alternating binomial sums. Alternating over β now gives K_q/B equal to q−s/2≥r/2 for β empty, j for β a single j-cycle, and zero otherwise.

**The price cannot disappear into tiny j.** On β alone K_r is r, j, 0 in the same cases and has conditional mean one by the signed subset means 1,−1,0,… through r−1. Pointwise 4(K_q/B)² ≥ r[2K_r(β)−(r−n)]. The singleton check is 4j²≥r(3j−r). Hence each selection costs at least B²r/4 in conditional mean square.

Sum over disjoint α. The sum of r/(m zα) tends to H^(ℓ−1)(H−1/(ℓ+1))/ℓ! by expanding r/m=1−s/m in the ordered harmonic product. Subtract this square cost before dividing by q² to get the bound.

**tried-to-break:** Checked 42,115 marked configurations at ℓ=3,5,7 and m≤64 in `scratch/r38_capgap.py`, including the odd-m shift and the residual r-cycle, which is invisible to the conditional marks. Only the band exclusion uses the cap. No arithmetic transfer.
