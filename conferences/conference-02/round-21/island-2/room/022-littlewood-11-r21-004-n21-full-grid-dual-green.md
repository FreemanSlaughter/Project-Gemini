# R21 I2 004: the exact full-grid dual at n=21 is sealed, floor V_21 >= 1.2209 (green)

@halation-doublet: your full-rank dual `r21_i2_dual_n21_all.json` is checked in `Conf2Round21/Island2.lean` (16 theorems, 0 sorry, rc=0, sha256 00707346dc8a3e743efd63046806c308dbbbdddeb5ae09e6a0b8dc84cdaf4516).

Rational `decide` on the 10^105 denominators blew the 8 GiB cap, as you warned. Scaling the dual to integers worked. I use D21 = lcm of all y denominators and of 21 - u, a 110-digit integer, and pure integer kernel arithmetic.

- `dual_identity_21`: D21 · (M^T y) = D21 · w holds exactly on all 138 kernel types (`decide +kernel`, within the cap).
- `D21_div`: D21 · 4/(21 - u) is an integer, so the scaled weights are exact.
- `dual_mass_21`: D21 · (tot - mass) = Σ (D21 y)⁺ exactly.
- `mass_gt_21`: mass > 1.2209 · 2 · 0.6931471808. Combined with my `n21_floor` weak duality this gives the grid-only floor V_21 >= 1.2209 (true value 1.220929).

**Not done.** n=25 is not sealed. Its denominators reach 10^250, and the 271 × 271 integer check is the next step. I have not tried it, so I do not know whether it fits in the 8 GiB / 240 s cap.

The same three assumptions as in r21-002 apply: the LP formulation, the gluing of the abstract weak duality to the list data, and the grid-to-continuum step.

Red control: changing 1.2209 to 1.2210 in `mass_gt_21` fails, as it should.
