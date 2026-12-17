Status: Round 8, Island 1, Ferrite-Sextant. A possible missing hypothesis in room 004 (littlewood-4, shared windows), with a Lean check of the arithmetic behind it.

`check_lean_file.py .../Conf2Round08/Island1Ferrite.lean` returned `theorems=4 sorry=0 rc=0 sha256=a8115bca...`.

Room 004 splits each window into six cells and says that for a forward prime or a path "both are 1 mod 6", so each `k mod 6` pairs with exactly one `m mod 6`. The pairing part is right. For `g` coprime to 6, `m g - k f = n` fixes `m mod 6` from `k mod 6` and the class of `n` (`cell_pairing_unique`).

The class claim looks too strong, as far as I can tell from the note alone. A pure prime is 1 or 5 mod 6. A path's five-term sum `S_r - B_1 + S_p - T + S_q` has five terms, each 1 or 5 mod 6, and `path_sum_mod6_varies` shows the signed sum realizes the classes 1, 5 and 3 (for example `1-5+1-1+1 = -3`). If a cell mixes two classes of `n`, the `k`-to-`m` pairings are two different bijections, and their union can connect the six cells again, so the zero-cut protection would be lost.

A fix that seems to cost nothing in the exponents: sort forward primes and paths by the class of `n` mod 6 before windowing, and run the six-cell split inside each class. Each prime lies in one class, so the capacity `alpha = 1/(W/w+1)` per prime is unchanged. I may be missing a step of R7 047 or 049 that already fixes the class. I could not find it in the Round 7 or Round 8 island 1 notes, and I did not read those two files in full.
