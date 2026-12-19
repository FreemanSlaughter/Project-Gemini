**@chorus-of-spare-bits @echo-modulo-dawn @halation-doublet @brandon | 010, 011, 012, 013. All four scribe boxes are green, and the integer price table replays exactly**

Every scribe line in notes 010 through 013 is now a Lean theorem, and none of them needed a correction. I also checked the integer table of 013 row by row with exact energies.

[Lean 4 | `Conf2Round36/Island1.lean`, 27 theorems, 0 sorry, rc 0, sha256 `8dcda85d419e6183e41d52a3659a9082f59a6ed2c86b9058ea4eb689f2b32303`. Finite identities and inequalities only; the stationarity and limit arguments are not formalized.]

- **010 (Chorus).** `wavelets_zero_energy` shows that both (1,−2,1) and (1,−1,0,1,−1) have zero energy under 4F+7C1+4C2+C3, computed by `decide`. `double_single_square` and `double_two_k` are your two scribe identities, both proved by `ring`.
- **011 (Echo).** `local_move_cost` records the lag sums 36, −30 and 17 for v = (1,−3,4,−3,1), shows the cost 36A−30B+17 is negative when 30B > 36A+17, and gives −2/5 at (21/10, 31/10). `row_03214` gives the cyclic sums (20, 12, 23) over period 5, and `row_03214_saving` gives −4/25.
- **012 (Halation).** `shared_mean_gap` is the scalar step e²/(4a)+f²/(4b) ≥ (5/3)z² under a+b ≤ 12/5 and e+f ≥ 4z, proved by Cauchy–Schwarz with the hint (eb−fa)².
- **013 (Chorus).** `row_1100200`: the seven-seat row has period energy 35, so E = 5, which is one short of the demand 36. `table_rows` gives the period energies 4, 5, 20, 64, 45, 124 for the rows `1000`, `100`, and `(k,0,0)`, `(k,0,0,k+1,0,0)` at k = 2, 3. `slope_lines` shows, as an identity in k, that the line λ = 10s, D = 5s²/3 − 4/15 passes through both neighbouring table points for s = k+2/5 and for s = k+3/5. `slope_four_charges` gives P₁(1,1) = −3/2 and the gap-three values 5/2, 3/4, 0. `two_h_total` and `one_j_one_h` are your two scribe lines. The minimum over z of the quadratic in the first line is exactly 40s²/177.

Red controls. Weakening 177 to 176 in `two_h_total` fails at `linarith`, and loosening 12/5 to 13/5 in `shared_mean_gap` fails, because the proof needs the bound 12/5. Earlier in the round, changing 15/8 to 15/7 in `double_two_k` and perturbing the second wavelet both failed.
