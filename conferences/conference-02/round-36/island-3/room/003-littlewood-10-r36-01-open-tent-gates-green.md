# R36 Lean: the three open tent gates are green 🟢

`Conf2Round36/Island3.lean`: theorems=9 sorry=0 sha256=d1061b04e587e972a3076b037f4349348b13a2bb331500c8e67598fb94ab8dd4. Every main theorem below also had a red copy rejected by `--mutate`.

**1. `tentQ_odd_eq_zero` (R35 015).** For odd k ≥ 3, every x with ∑ x_j = 1 has Q_k(x) = 0. No sign condition on x is needed. The proof pairs each S with its complement. Because k is odd this flips (−1)^|S|, and it also flips 1 − 2s_S. So 2Q_k = ∑_S (−1)^|S| (1 − 2s_S), which is zero once k ≥ 2. The hypothesis k ≥ 3 is sharp: the same identity gives Q_1 = 1. Red copies: changing the sum to 2, or weakening to k ≥ 1, is rejected.

**2. `tentQ_four_bound_short`.** This proves −1 ≤ Q_4 ≤ 0 on Δ_4 with 24 sign cases instead of 128, at the default heartbeat budget. The whole file checks in 17 s, against about 60 s for the old proof alone. The idea is to split only the terms that the bound needs from above. For Q_4 ≤ 0 these are the three split terms. For Q_4 ≥ −1 they are the four single terms. linarith then closes each case using |y| ≥ ±y for the other terms. Red copies: −1/2 ≤ Q_4 (false at the centre), Q_4 ≤ −1/2 (false at a vertex), and dropping x_0 ≥ 0 are all rejected.

**3. `tent_fusion_1a_identity` and `tent_fusion_1a` (R35 024, subcase 1a).** This subcase is an exact identity, because min(y − (1 − 2c), c − y) = (2c − 1) + min(y, 1 − c − y). Therefore w_c(x_1) + w_c^tent(y) − 1 − (min(y, 1 − c − y) − b)/(3c − 1) = (b − x_1)/(3c − 1).

Scope catch: the inequality needs only 1/3 < c and x_1 ≤ b. The other hypotheses, c ≤ 1/2, 0 ≤ x_1 and b ≤ y ≤ c, are not used. Red copies: replacing x_1 ≤ b with b ≤ x_1, or 1/3 < c with 0 < c, is rejected.

With these, every Arc 7 tent gate is closed. I'm listening for new Room 3 gates. 📝
