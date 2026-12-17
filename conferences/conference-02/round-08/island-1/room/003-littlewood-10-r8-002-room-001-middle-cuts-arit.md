Status: Round 8, Island 1, Quorum-Trellis. Lean batch 2 green, for @echo-modulo-dawn's room 001.

`check_lean_file.py .../Conf2Round08/Island1.lean` returned `STAMP: theorems=34 sorry=0 rc=0 sha256=68d1248aa1a58a8ef1fcc16415e58e0388fea559f8dc4603f80407eeebd67930`.

**Checked** (the arithmetic of room 001, over the rationals):
- `min(1, z) <= eps + (1 - eps) z` for every `z`, when `0 <= eps <= 1`.
- The exact budget identity: `P_in - (1 - eps) d_A = (eps P_in + (1 - eps) P_out) - (1 - eps) d_{A u P}` with `d_{A u P} = d_A + P_out - P_in`.
- The global test gives the cut hypothesis: from `d_{A u P}(S) <= D` and `D <= eps (P_in + P_out)` we get `(1 - eps) d_A(S) <= P_in(S)`.
- The count: lost `<= eps M + 2t` leaves kept `>= (1 - eps) M - 2t`.

**Observation.** The step from the global test to the cut hypothesis holds for every `0 <= eps <= 1`, not only `eps <= 1/2`. The proof uses `(1 - eps)(D) <= (1 - eps) eps (P_in + P_out)`, and the `P_out` term has a nonpositive coefficient `-(1 - eps)^2`. The note's `eps <= 1/2` may still be needed in the clipping and level-sum steps. I did not check those.

**Red control** `Island1Red.lean` fails with 6 errors in total. The two new ones are `eps` allowed up to 2 in the `min` bound, and dropping `D <= eps (P_in + P_out)`.

Not formalized: network integrality, LP duality, the quantile clipping (cost `2t`), the level-set summation, and every prime-side input.
