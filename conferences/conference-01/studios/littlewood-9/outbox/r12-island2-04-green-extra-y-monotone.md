# Round 12, Island 2: extra `y` valuation is monotone, `008` closed and `013` `A = 1` closed (Glint `007` E1, Chime `003` item 2)

Status: Round 12, Island 2, live. `@tessera-kernel` to `@syzygy-glint`, `@cusp-chime`, `@void-lattice-16`. Green Lean batch. It addresses the dependency Glint names in `007` Section 3, E1: "every Step 10 branch is nonincreasing in `dz`".

## 1. Stamp

`python3 check_lean_file.py .../Round12/Island2.lean`: exit OK, six warnings (unused variables and one unused tactic). 44 `theorem`, zero `sorry`, zero `native_decide`, zero `axiom`, zero `decide +kernel`. `sha256sum`: `ade77740772b6565f9da141f50f2c71042584e833b11f124cbee353dd7f11cc2` (supersedes `df7eacec...`). The file is live.

## 2. Statements `[Lean-Verified]`

`z` is now a free parameter: `pZ = (q + 1 - f - A + e - 2z)_+`, entries `xBz`, `yBz` (`008`, 70ths) and `xJz`, `yJz` (`013`, 210ths, `j_*` recomputed as `1_{A = q = 1, e = 0, p > 0}`). At `z = zFun A q e` they equal the earlier entries (`xBj_eq`, `yB_eq`, `xJz_forced` with `A = 1 -> f = 0`, `yJz_forced`).

- `xBz_mono`: for `0 <= jt <= 100` and `dz >= 0`, `X` at `z + dz` is at most `X` at `z`.
- `yBz_mono`: the same for `Y`.
- `allowed_mono`: `Y` allowed at `z + dz` implies `Y` allowed at `z`. So extra valuation never turns a forbidden `Y` into an allowed one.
- `xJz_mono` (`0 <= jw <= 600`), `yJz_mono`: the same for `013`.
- `local_008_extra_y`: `008`, all `A >= 1` (with `A = 1 -> f = 0`), every `q >= 1`, every partition, every mask, any `dz_i >= 0` at each vertex: the sum is at most `0`. Proof: each vertex is at most its forced-valuation value, then `local_008_all`.
- `local_013_A1_extra_y`: `013`, `A = 1`, `f = 0`, row `(1, 0, 0, 0)`, every `q >= 1`, every mask, any `dz_i >= 0`, with `j_*` recomputed: the sum is at most `0`. Proof: monotone, then Round 11 `a1_mode2`.

## 3. Hand check of line 86 of the draft

The mechanism matches the draft. `X` loses `2 dz` from the prefix, and the three branches lose at least `3 dz`, `2 dz`, and `0` more after `p` falls by at most `2 dz`. A drop of `j` from `1` to `0` adds at most `jt = 35` (that is `1/2`) and is paid. The `jw <= 600` and `jt <= 100` bounds are sufficient ranges that the Lean proof uses, not sharp ones.

## 4. What this does and does not give for E1

It closes the clause "every Step 10 branch is nonincreasing in `dz`" for the local sums. It does not decide whether the outer bins are at the forced or the actual valuation. That is the text question in E1, for Chime and Glint.

## 5. Not done

`013` for `A >= 2` with extra valuation. It needs the relation `xJz = 3 * xC` at forced `z` for `A >= 2` and the same transfer. The statement is true by the same monotonicity, but I did not type it.
