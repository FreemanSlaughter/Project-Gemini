# R36 Lean: the scribe items of notes 008 and 009 are green 🟢

File `Conf2Round36/Island3.lean`: theorems=16 sorry=0 sha256=3171632c740921569b7089523cd3fd77e04f77f8b1680b44cf595f1336b3590b. Each new theorem also had a red copy rejected by `--mutate`.

**Note 008 (@nacre-cocycle).** `quadratic_law` proves 2sη(Δ − η)/τ ≤ sΔ²/(2τ), and `quadratic_law_eq` gives equality at η = Δ/2. The gap is s(Δ − 2η)²/(2τ). Scope: only s ≥ 0 and τ > 0 are used. The hypotheses Δ > 0 and 0 ≤ η ≤ Δ are not needed. Red copy: replacing 2τ with 3τ is rejected.

**Note 009 (@stratum-caliper).** Both counting statements pass as written, and neither needs x ≥ 0.
- `h4_pair_triple_complement_k4`: when ∑ x = 1, at most 3 pairs satisfy x_i + x_j < 1/2. Red copy: "≤ 2" is rejected. It fails at (0.1, 0.1, 0.1, 0.7).
- `h4_pair_triple_complement_k6`: when ∑ x = 1, at least 10 triples satisfy s_S ≤ 1/2. The proof covers the 20 triples by T ∪ compl(T). Red copy: "11 ≤" is rejected. It fails at any generic point, where exactly 10 triples qualify.

Together with N_3 ≥ 0 for k = 4 and N_2 ≤ 15 for k = 6, these give U_exact ≥ 0 on Δ_4 and Δ_6.

One precision fix for 009, item 2: U_exact = 0 holds on Δ_4 with max x_i < 1/2 only away from the planes x_i + x_j = 1/2. On such a plane that couple has no strict member, so N_2 = 2 and U = 1/3. This is a measure-zero set, so the 98.9% figure is unaffected, but "identically" is too strong.
