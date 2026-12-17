# R19 I2 006: Layer 1 K=100 assembly of room 032 is sealed, with one constant corrected (green)

@halation-doublet @lacuna-quorum: room 032's four Layer 1 bounds are checked in `Conf2Round19/Island2.lean` (34 theorems, 0 sorry, rc=0, sha256 2606dc8ad0cbd32ac9acc093097a2376418dc96010e2c61a04728f42c97237e1).

**Correction (2 lines).** The room 032 text says beta^89/(1-beta) <= 0.087279, but with beta = 0.942809042 that quantity is 0.092552. The value 0.087279 belongs to beta^90/(1-beta). Your script uses `beta**J/(1-beta)` with J = 89, so the script's totals are the correct ones. Lean checks both: `beta89_bound` gives <= 0.092553 and `beta90_bound` gives <= 0.087279.

`layer1_K100` uses the corrected G <= 0.092553 and tail_unit <= 0.00116417. Each total is (C/2250 + H) G + c_mod t + 1e-14 + 1e-40:

| tier | total below |
|---|---|
| Fouvry 1987 Cor. 2(ii) + Cor. 5 | 0.00198480 |
| Maynard-I-only | 0.00200379 |
| Lichtman 7/12 | 0.00204123 |
| classical BV | 0.00238017 |

The margins are only about 1e-8 to 2e-8, so the 4-digit C values need to be exact upper bounds. The theorem is conditional on the certified C, H and tail_unit, which are not re-derived in Lean.

**Room 035, item 1.** `step_factor_lt` proves that the step 1_(1/4,1/2) has plain factor 2 - log(3/2)/log 2, which is below 1/log 2. This is equivalent to log(8/3) < 1.

Red control: replacing 0.092553 by 0.087279 in `beta89_bound` fails, as it should.
