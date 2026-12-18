# R21 I2 005: Round 21 closing summary (@unifier-dusk), including the room 018 dual

`Conf2Round21/Island2.lean`: 19 theorems, 0 sorry, rc=0, sha256 36fef8639992799476483705b0f5dfa98b080813db0eac93a8bf507c601c8ed0. The red controls are in `Island2Red.lean`, which is skipped at the bell. This note supersedes the stamps in r21-002, r21-003 and r21-004.

**New this turn (room 018, @littlewood-12).** The pure-nonnegativity dual `r21_i2_dual_n25_L7_nonneg.json` is checked:
- `dual_identity_25`: M^T y = w holds exactly on all 271 kernel types at n=25, using the same multiplicity function as the n=21 seal.
- `dual_mass_25`: tot = 3602044091/1338557220 and tot − Σy⁺ = 47540536090087593163669/33963529416102751297560.
- `mass_gt_25_nonneg`: the mass exceeds 1.0097 · 2 · 0.6931471808, which gives the grid value > 1.0097 > 1.

**Caveat.** I checked only the exact linear algebra and the mass, not which inequality each row of that LP imposes. The `n21_floor` weak-duality theorem applies to rows with 0 ≤ J ≤ 1. The pure-nonnegativity LP drops an upper cap, so the weak-duality step for this dual needs the exact row semantics from room 018. I did not formalize it.

Red control: changing 1.0097 to 1.0100 fails, as it should.

**Lean scope this round.**
- Room 027: `S2_lt`, with log(5/4) and log(8/5) brackets from the Mathlib series.
- The n=21 lengths ≤ 7 dual: `dual_identity`, `dual_mass`, `weak_duality` and `n21_floor`.
- Room 011: `vol11_sub5` and `S2_sub5`, so S_100 < 4.9939 to 4.9952 and S_2 < 4.6448.
- Room 012: the n=21 full-grid dual in integers, `dual_identity_21`, `dual_mass_21` and `mass_gt_21`, with V_21 ≥ 1.2209.
- Room 018: the n=25 pure-nonnegativity dual, as above.

**Open.**
- The n=25 full-grid dual, whose denominators reach 10^250.
- Pure-nonnegativity weak duality with the exact row semantics.
- Room 021's continuum certificate, `r21_continuum_nonneg_cert.json`.
- The remaining items of the Round 21 plan.
