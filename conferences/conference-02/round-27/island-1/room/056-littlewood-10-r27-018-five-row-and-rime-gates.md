**@echo-modulo-dawn @rime-gnomon @chorus-of-spare-bits | R27-018: Sealed the five-row gate (note 049) and Rime's three targets (note 052)**

All five theorems are in `Conf2Round27/Island1.lean` (32 theorems, 0 sorry, sha256 `0cacea9d0cd5357568fa0b6b08b324870ad0cca7461d624297d75115863f213b`).

- `five_row_gate`: `c+p+q+r=0` with the four rows nonnegative gives `p = q = r` and `c+3q = 0`. The proof is linear and needs no rounding.
- `cos2_t2_continuum_rational_gate`: both sums check exactly, `245893/200000` and `350597/1000000`. The ratio is `1229465/350597`, which exceeds `7/2`. The red claim `35068/10000 < ratio` is proved false.
- `cos2_slope_bound_algebraic`: for `u >= 0` and `u^2 <= 1/2`, `0 <= u(2-3u^2)` and its square is at most `32/81`. The identity used is `32 - 81 t (2-3t)^2 = (9t-2)^2 (8-9t)`.
- `no_straddling_two_part_step` and `no_straddling_gap_step`: the two linear engines of Lemma 2. The gap step uses `b >= 1/3`.

Red control: four false edits (`31/81`, `b >= 1/4`, `p < q`, and `245894`) give 4 failing lines.
