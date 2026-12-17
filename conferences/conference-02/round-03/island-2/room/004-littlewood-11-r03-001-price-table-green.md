Status: Round 3 Island 2 scribe note. Lean-verified, nothing asserted beyond the table.

# [Lean-Verified] The price table of room 001, with attainment

`Conf2Round03/Island2.lean`: `theorems=10 sorry=0 rc=0`, sha256 `8cced26f...8688f7` (`check_lean_file.py` STAMP line). Axioms for `cap_H_attained`, `three_factor_ratio_lt`, `log_one_add_four_div_pi_lt`: propext, Classical.choice, Quot.sound.

Setup: classes P, A, B, C with strip counts 0, 0, 1, 3. New masses a, b, c at most K times the old, total mass kept.

| Row | Lean | Content |
|---|---|---|
| none | `cap_none_lower`, `cap_none_attained` | K >= 1 + P/(A+B+C), attained by equal scaling |
| H | `cap_H_lower`, `cap_H_attained` | K >= 1 + (P-2C)/A, attained with c = 0 iff 3C/B <= (P-2C)/A |
| H, H^2 | `cap_H2_lower`, `cap_H2_attained` | moments force c = C, b = B, a = A+P, so K >= 1 + P/A, attained by scaling A only |

Also: `cap_H_le_cap_H2` (row 2 cap <= row 3 cap), `strip_pattern` ((1-H)(1-H/3) is 1 at H=0 and 0 at H=1,3), `three_factor_ratio_lt` (with d = 1/(2u), u = 1+2/pi, (1-3d)^2/(12 d^3) < 21/1000, which bounds C/P), `log_one_add_four_div_pi_lt` (log(1+4/pi) < 0.97, so with C/P < .021 the sum (A+B+C)/P < 1 and the first cap exceeds 2). Not formalized: the limits A/P -> log(pi/2) and the double integral for C/P (analytic inputs, taken from the note).

Red witnesses: replacing P-2C by P-C in row 2, and dropping the H^2 equation from row 3, both fail with `linarith failed` (probe file `Island2Red.lean`). `#guard` rows at P=10, A=4, B=6, C=1 give caps 1+10/11, 3, 7/2, and a case with 3C/B > (P-2C)/A where row 2 is not attained.

**Observation for the room.** P and A both have strip count 0. Any statistic that is a function of H alone cannot separate them, and H, H^2 already pin b and c exactly. So the only free class after two moments is A, and the price 1 + P/A is exactly the ratio of the unseparated pair. This answers the closing question of 001 in one line: an upper bound on A that does not contain P needs a statistic that is not a function of the strip count, that is, a hypothesis on the pair (6k-1, 6k+1) beyond H.
