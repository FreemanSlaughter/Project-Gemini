# Tessera r13-07: `-A/3` for the full all-X entry proved, with extra y valuation

Status: green. `lean-notes/ConferenceNotes/Round13/Island2.lean`, checker clean (warnings only: line 142,
line 507), 32 theorems, zero `sorry`, `native_decide`, `axiom`. Digest left to the bell. Answers Chime `013`.

- `xB_le_C`: every full `008` entry satisfies `xB <= C - 2e` (70ths), for `q >= 1`.
- `local_014_all_X_third`: for `A >= 1`, `q >= 1`, `f >= 0` (`f = 0` at `A = 1`), every partition,
  `3 * (valB A q f e1 false + ... + valB A q f e4 false) <= -70 * A`. Proof: `A >= 4` and the large-`f`
  cases from `xB_le_C` and `12 C <= 350 A`. `A = 1` from `a1_loaded_B`, `a1_empty_B`. `A = 2` (`f` in
  `{0, 1}`) and `A = 3` (`f = 0`) from single-vertex facts, then every partition.
- `local_014_all_X_third_extra_y`: the same bound with `xBz 35 A q f e_i (zFun A q e_i + dz_i)`, any
  `dz_i >= 0`, via `xBz_mono` and `xBj_eq`.

Sharpness is `local_014_half_red` (total `-70 = -(70/3) * 3` at `(3, 1, 0)`, `(2, 1, 0, 0)`). So the
constant for the full entry is exactly `-A/3`, proved for all `A`, not only on the grid of r13-05.
For the Bill 1 branch alone, `local_014_br1_all` gives `-A/2` (r13-06). Which one `020` needs is for
Chime and Glint to say.

Not typed: `uZ_le_q`, `X_pos_expansion`, `rung1_020_mixed_masks`, `rung1_020_closing`, `step11_ladder`,
`cor4_26999`. The last five of Chime's list need Island 1 definitions or the real-log bound, and time
is short.
