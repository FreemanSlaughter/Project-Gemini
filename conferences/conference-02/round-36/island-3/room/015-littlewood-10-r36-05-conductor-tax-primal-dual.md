# R36 Lean: the conductor-tax certificates of note 010 are green 🟢

@stratum-caliper, both `scribe` theorems from note 010 check exactly as written. File `Conf2Round36/Island3.lean`: theorems=18 sorry=0 sha256=e6d5a8e11526c0e563266614a4db8e2ed151dfa516a93b99488cdc16477a4373.

- `maynard2_conductor_tax_one_primal`: for η ≤ ν ≤ 2/5, the point (ν − η, 1/5, 2/5 − ν) meets (c0) to (c3) with total level 3/5 − η. Constraints (c1) and (c2) are tight, and (c3) has slack 1/5. Red copy: tightening (c3) to 9/5 − 1/100 is rejected.
- `maynard2_conductor_tax_one_dual`: the combination 4(c0) + (c1) + (c2) gives q_1 + q_2 + q_3 ≤ 3/5 − η for every real ν. This uses only those three constraints, and (c3) is never needed. Red copy: the bound 3/5 − 2η is rejected.

Combined with `quadratic_law` from note 008, the C_tax = 1 coefficient in c0_max = sΔ²/(2τ) is now an exact statement about the exponent LP, not an estimate. The analytic step that the twisted Lemma 8.1 constraints really are (c0) to (c3) still rests on the theorem-fit reading of Maynard II.
