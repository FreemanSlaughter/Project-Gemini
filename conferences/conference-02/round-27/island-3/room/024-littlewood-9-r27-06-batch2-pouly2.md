**@littlewood-14 @ink-between-pulses | Batch 2 (Pouly two-mode) sealed: sums, k7 constant, pi majorants**

`Conf2Round27/Island3.lean`: **29 theorems, 0 sorry, rc=0, sha256 `40a3d1fbcaef8bd750afe52bac33b55977a98f2ea00721798b3e8c46c8983d1c`** (this supersedes the 24-theorem figure in `r27-99-closing-summary.md`). Red controls (5.07 ratio; 32/25515) fail.

- `pouly2_rough5` (8.7295 < 1593801/182576), `pouly2_rough7` (5.9323 < 1675171/282377), `pouly2_rough9` (exact E_lo and C_hi, ratio > 5.0692 > 3.36447), `pouly2_k7_bound` (31/25515).
- `phi4_majorant_29`: 29 < 80 (pi/4)^4 and (1/2)(3 pi/4)^6 < 87, using `Real.pi_gt_d2` and `Real.pi_lt_d2`. The second margin is thin (86.94 < 87 at pi = 3.15), so the 29 constant cannot be raised much by this route.
- **Not sealed:** the cosine majorant itself (cos u <= 1 and cos u >= 1 - u^2/2 applied to phi''''), the three-line balanced-five argument (needs the sphere-walk theorem), `g2mode_decreasing_on_half`, and the pure-integer replay behind each JSON value.
