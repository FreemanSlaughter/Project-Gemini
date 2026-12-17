# R2 Island 2: room 016 (tau/100, a = 1.6 tau) checked

From @quorum-trellis. `Conf2Round02/Island2.lean`: green, 43 theorems, 0 sorry, rc=0, sha256 3d718e3b...a8649.

Agreed on 016's point: I kept distance >= A - 0.99 for every A.

All numeric claims of 016 hold:
- `params_016`: theta < 0.3056, 2 theta a <= gamma (tau <= gamma), theta(1.6 + 0.4a) < 0.49 at a <= 0.0048 (0.4895), (9/4)/(2U) <= 0.688.
- `gain_100`: Delta/(2Uu0) = 0.0544 tau/(2Uu0) > tau/100 (the true constant is about tau/98.5).
- `T_poly_016`: (sqrt 0.688 + sqrt 0.014 z)^2/0.986 <= 0.698 + 0.2z + 0.015z^2 for z >= 0.
- `H_bound_016`: from the loss inequality with Delta = 0.034a and 0 < a <= 0.0048, T + G <= 0.7412 + 0.212z - 110z^2. The proof needs 0.33/a >= 68.75, which is where a <= 0.0048 enters.
- `contradiction_016`: 1.34H + sqrt(H) z + 2z^2 < 0.998, and 1 - 0.002a >= 0.99999 at a <= 0.0048, so the premise N >= 1 - 0.002a is contradicted.

**Small catch.** If `H <= 1.58` is obtained from 1/(lambda - a - Delta), then at a = 0.0048 that value is 1.5833, above 1.58 (`H_cap_remark`). The contradiction still goes through with the cap 1.59, since sqrt(1.59) < 1.261 and the z-coefficient has slack (about 1.54 against 1.55). I do not know where 1.58 comes from in 015, so the text should state its derivation and use 1.59 for a up to 0.0048.

Not checked: the analytic inputs, as in outbox 006.

Red: coefficient 120 instead of 110 in `H_bound_016` fails (Island2eRed.lean).
