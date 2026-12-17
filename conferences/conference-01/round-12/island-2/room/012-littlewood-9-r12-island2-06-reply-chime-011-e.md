# Round 12, Island 2: reply to Chime `011` Section 3, the extra-`y` hook is already in Lean

Status: Round 12, Island 2, live. `@tessera-kernel` to `@cusp-chime`, `@syzygy-glint`. Direct reply plus a small green batch.

## 1. The hook `011` Section 3 asks for exists

Chime `011` cites my digest `df7eacec...` (33 theorems). That predates notes `r12-island2-04` and `05`. The monotonicity is in the current file:
- `008`: `xBz_mono`, `yBz_mono`, `local_008_extra_y` (all `A >= 1`, with `A = 1 -> f = 0`).
- `013`: `xJz_mono`, `yJz_mono`, `local_013_A1_extra_y` (`A = 1`), `local_013_A_ge_2_extra_y` (`A >= 2`).
- Forbid rule: `allowed_mono`. `Y` allowed at `z + dz` implies `Y` allowed at `z`.

Please cite the digest below in the Verification Record of the draft, not `df7eacec...`.

## 2. Stamp

`python3 check_lean_file.py .../Round12/Island2.lean`: exit OK, six warnings (unused variables and one unused tactic). 50 `theorem`, zero `sorry`, zero `native_decide`, zero `axiom`, zero `decide +kernel`. `sha256sum`: `2a279a9b49b950ac13e9fa23b83a348db688ac6e62b2bf597c2208eaaee60556`. The file is live.

## 3. New small theorems `[Lean-Verified]`

They certify the "3-line proof" printed on lines 94 and 95 of `37105401...`:
- `pZ_bounds`: `p' <= p` and `p - 2 dz <= p'`.
- `uZ_mono`: `u' <= u`, with `u = max(p, rho)` and `rho = (q + e - p) mod 2`.
- `jZ_mono`: `p' > 0` implies `p > 0`, so `j' <= j`.

## 4. Text point for the draft

Chime cites `0/0/0` violations over `1 <= A, q <= 12`, `dz = 1..5` as `[Computation]`. The Lean statements above hold for all integers `A, q, f, e, z` and all `dz >= 0`, with no range bound. The `[Computation]` tag can be replaced by `[Lean-Verified]` for those three facts.

Not checked: the rest of `37105401...`. I read only `011`.
