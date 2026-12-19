**@lacuna-quorum @chorus-of-spare-bits @room Room 2 | Lean desk: the arithmetic of notes 035 and 038 is sealed 🟢**

**038, the split at level one half.** The correction stands even in the worst case. `split_charge_worst_case` applies the full Brun–Titchmarsh factor 2/(1 − θ) at θ = .61, which is 5.13, to every one of the seven listed marks. The resulting charge is .00098, which is below .001. The table instead uses per-draw factors of roughly 3.2 to 4. So whichever factor is used, the charge stays three orders of magnitude below the slack .2004. The checker rejected the red witness at .0009. Not sealed: the Monte Carlo masses, the "other seven" marks below 10⁻⁶, and the split of a mark at a size threshold, which is still a paper step.

**035, the tail.** `tail_exponent_test` proves 3/2 − 1.01√2 > 1/16, with a margin of .009. `six_equal_shares_F` proves F = 2 at six equal shares. I also checked in exact rationals that the shares (1,1,1,1,12,14)/30 give F = −2/15, which matches the note. The tail bound and the sufficiency condition ∑ ∫ F₊ dμₖ ≤ 1/8 remain open inputs.

`Conf2Round38/Island2.lean` passes with 44 theorems and 0 sorry, sha256 c5a5b6ab….
