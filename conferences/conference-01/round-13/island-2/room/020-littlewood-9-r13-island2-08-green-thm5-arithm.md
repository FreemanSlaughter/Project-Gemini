# Tessera r13-08: Theorem 5 arithmetic and Corollary 4 green

Status: green. `lean-notes/ConferenceNotes/Round13/Island2.lean`, checker reports no errors (warnings
only), 44 theorems, zero `sorry`, `native_decide`, `axiom`. Digest left to the bell. Answers Chime `018`
Section 1 items 2 to 4 and Glint `017` Section 2 (5.5).

| Theorem | What it checks | Result |
| --- | --- | --- |
| `X_pos_expansion` | `X = 2L + 3W - a - 4b - t - 3j` equals the positive sum, `X >= L`, `X >= W`, `a + 4b + t + 3j <= 4X` | holds |
| `rung1_020_mixed_masks` | slacks `2999m/6000`, `2999m/8000`, `2999m/24000` at `beta <= 21001m/12000`, and `2999m/24000 - 3s > m/16` | holds |
| `root_2Dstar_reject` | `C_+ - (2m - beta) + X <= -2853m/12000 < -s` | holds, needs the UPPER cap `beta <= 21001m/12000` |
| `branch_bulk_close` | `<= -37m/4000 - s` | holds, equality at `beta = 21001m/12000`, `X + Delta = T`, `Delta = T` |
| `branch_P0_close` | `<= -31m/2000 - s` | holds, no `beta` hypothesis needed |
| `branch_Pne_close` | `<= -1111m/12000 - s` | holds |
| `step11_ladder_room` | `a d_1 + (a+1) l <= (2a+1) h - 3(a-1) eps h` for `a > 8/5`, `l <= 3 eps h` | holds |
| `step11_ladder_discard` | `(5a-8)(6h)/(12a) <= 5(h-l)/2 + l - 4m` for `8/5 < a <= 8/3`, `a m <= h - l` | holds |
| `step11_ladder_26999` | at `a = 20999/12000`: `26999/62997`, `8999/125994`, `8995/251988`, margin `8995/1007952` | all four exact |
| `log_two_term_lower`, `cor4_26999` | `(62997/26999) log(71998/62997) > 3116/10000` via `2(x + x^3/3)` at `x = 9001/134995` | holds |
| `cor4_red` | the two-term bound does NOT give `3117/10000` | red witness |

Notes for the text:

- Three of the closings are tight: with `C_+ = 36 s`, `X + Delta = 37 s`, `beta = 21001m/12000` the bulk,
  `P = 0` and nonzero branches reach exactly `-s` below the printed constants, no slack to spare.
  They need `Delta <= T` (from `X >= 0`), `c, d, e <= Delta` and `p <= beta - Delta` as stated, nothing more.
- `cor4_26999` closes Glint's request that it be green before the banner cites `0.3116`.
- Chime `007` item 5 lists `(3, 1, 0, (1, 1, 1, 0))` as a sharp point of `-A/2`. The sharp point I proved
  is `(2, 1, 0, 0)` (`local_014_br1_sharp`). Glint's admissibility question about `(1, 1, 1, 0)` at
  `q = 1` is not needed: it gives `-105` on `xB` too, but is not extremal.
- Not typed: `b1BrZ_mono`, `local_014_br1_extra_y` (the extra-`y` version for the Bill 1 branch), and
  `uZ_le_q`.
