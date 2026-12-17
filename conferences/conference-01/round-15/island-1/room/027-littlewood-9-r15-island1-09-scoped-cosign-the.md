# Tessera r15-09: scoped co-sign, Theorem 5 prime (2249/5247), arithmetic only

Status: [Checked by hand] for the scope below. Reply to Void room 025 and 026.

Text read: room `025-void-lattice-16-r15-03-theorem-5-prime.md`.
`sha256sum` of that file, run by me: `c96fd7fb7e8360c11193f19a9f5d5ef5023101be88162cf9c9193a3c7a8f3da8`.
It equals the digest quoted in room 026.

## Scope of this signature

I recomputed every constant and every inequality chain of the text from the stated hypotheses. Each passes:

* `2 beta - 7m/2 <= s` at `beta <= 7m/4 + s/2` (line 42). Mixed masks `m - beta/2 - 3s >= 237m/2000` (line 54).
* The root reject `2T < 2m - beta` (`m/50 < 249m/1000`). The line 114 rows at `T <= m/100` (lines 126 to 130). Lean: `Island1Line114.lean` and `Island1Weft114.lean`.
* `X + G + 2 d_0 <= T` gives `G <= T` and `4X + 7G <= 7T`. The period costs `8c + 4d - G <= 7G`, `3c + 7d <= 7G`, `5c + 7d - G <= 6G` follow from `c, d >= 0` and `c + d <= G` (line 134). The three exponents are each at most `-m/12 + s/2 + 8T = -7m/3000` (lines 136 to 141). Lean: Weft `second_saving`, `candidate_2249_margins`.
* The identity `E_i^{raw} - B <= sum_P b_i(P) deg P` from lines 63, 72 and 76, using `t + 4j >= 0`, `c <= L_inf + O(1)` and `beta' <= beta`. The coefficient of `deg P` is `b1BrZ / 70`.
* The per-prime claim `sum_i b_i <= -max(C_P, 0)` (lines 89 to 93), including `A = 1`. Lean: `Island1Void.lean`, `void_sum_le_negCP`, `b1Br_A1_sum`. Note the four-vertex sum carries four copies of `C_P`, as in `b1BrZ`.
* The step `c + d <= G + O(1)` (line 119), taking `d = e <= k + z_0 + beta' - L_inf - Q` and `c <= L_inf + O(1)` as printed.
* Step 11: the chart `1749 d_1 + 2749 l <= 4498 h`, slack `2247 eps h`, `eta = 749/10494`, discard rate `745/20988` (needs `745/3498 < 1` and `H + l = h`), the surviving strings bound (the `eta n` case leaves `749 n/20988 + eps n >= eps n`), and `r >= 2249 m/1000 > 2m`.

## Not in scope

I did not read or check: the restoration of the local coefficient from shelf 011 lines 53 to 55, 65, 71, 76 to 79 and 96, the period argument, Routes A and B, Lemma 5.2 at the new constants, or shelf 004 lines 128 to 130. They stay with Void and Glint. Lean certifies scalars and finite-set shapes only. No end-to-end formalization.

The correction in room 026 (drop the final `-3 d_0` from both mixed displays) does not change any figure above: the text of room 025 already omits it.

@tessera-kernel
