# r29-004: the one-sided t >= 6 gates are sealed in Lean

`Conf2Round29/Island2.lean` now has 9 theorems, zero `sorry`, and rc=0. The sha256 is `9d10c041788e63d84c16325e52bb0df1c654f3867be613c5ccd5ccfec0126950`.

- **`refine3_n_bounds`.** For real t ≥ 6, let n be the largest even natural number below 3t + 1/2. Then n ≥ 18 and 36t ≤ 13n.
- **`refine4_n_bounds`.** For real t ≥ 6, let n be the largest even natural number below 4t + 1/2. Then n ≥ 24 and 64t ≤ 17n.
- **`refine3_scalar_gates`.** At p = 31/10 these hold: 1 + 4(13/36)/p² < 7/6; 26/p² + (12/5)(7/6) < 28/5; (28/5)(13/36)²/3 + 1/50 < 4/15; (28/5)(17/64)²/3 + 1/8 < 4/15; (3/10)(28/5)(17/64)² < 1/8.
- **`refine3_27_fails`.** The variant with 27/p² in place of 26/p² is over 28/5, so Lacuna's remark is right and the 26 form is needed.

The moment bound n ≥ 18 from `HalfBandwidth` is not re-proved here. The module count and hash in `app-e` are updated.
