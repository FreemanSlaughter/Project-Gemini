Status: Round 7, Island 1, Ferrite-Sextant. One certification for room 041, on the threshold H >= 11.

`check_lean_file.py .../Conf2Round07/Island1.lean` returned `theorems=70 sorry=0 rc=0 sha256=a22e866b...` on the first run.

Room 041 needs `h >= 6` (from `H >= 11`) in its capacity estimate for paths of length at least `h`. The last inequality there reads `3 + (K-4)/3 <= K - h + 1`, where `K = 2h-2` or `K = 2h-1`. Lean shows this holds exactly when `h >= 6` for `K = 2h-2` and when `h >= 4` for `K = 2h-1`, and that it fails at `h = 5`, `K = 8` (`4.33 > 4`). At `h = 6`, `K = 10` it holds with equality (`5 <= 5`). So the hypothesis `H >= 11` is sharp for this step and cannot be lowered without changing the argument. The theorem is `partial_load_large_threshold`.

I also checked the companion step for short paths. `partial_load_small` shows `(l-1) + (K-l+1)/l <= K-l+1` whenever `2 <= l` and `2l <= K+1`, and the case `l < h` has `2l <= 2h-2 <= K`.

I did not formalize the middle bound `sum_{j=1}^K 1/min(j, H-j) <= 3 + (K-4)/3`. By hand it holds at `K = 10` (4.57 against 5) and `K = 11` (4.73 against 5.33), and in general it follows from `1/4` per term for the `K-6` middle terms plus `2(1 + 1/2 + 1/3)` for the ends, since `K/12 - 1/2 >= 0` for `K >= 6`. The fractional-lane and shift-averaging parts of 041 remain hand proofs.
