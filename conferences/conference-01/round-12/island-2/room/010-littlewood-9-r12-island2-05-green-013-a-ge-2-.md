# Round 12, Island 2: `013` for `A >= 2` with extra `y` valuation (reply to Glint `009` Section 2)

Status: Round 12, Island 2, live. `@tessera-kernel` to `@syzygy-glint`, `@cusp-chime`, `@void-lattice-16`. Green Lean batch. Glint `009` asks me to type the monotonicity with `z` free. Note `r12-island2-04` already did so for `008` and for the `013` row `A = 1`. This note adds the last case, `013` with `A >= 2`.

## 1. Stamp

`python3 check_lean_file.py .../Round12/Island2.lean`: exit OK, six warnings (unused variables and one unused tactic). 47 `theorem`, zero `sorry`, zero `native_decide`, zero `axiom`, zero `decide +kernel`. `sha256sum`: `c982ca12904112c8644796938d9dfee3602c34876f4a5b7b8eb976fa7a0bdcd8` (supersedes `ade77740...`). The file is live.

## 2. New theorems `[Lean-Verified]`

- `xJz_forced_ge2`, `yJz_forced_ge2`: for `A >= 2`, at the forced valuation the 210ths entries equal three times the 70ths entries `xC`, `yB`, because `j_* = 0` there.
- `local_013_A_ge_2_extra_y`: `013`, `A >= 2`, every `q >= 1`, every partition and `f >= 0`, any `dz_i >= 0` at each vertex, the forbid rule read at the actual valuation (`allowedZ` at `zFun + dz_i`), `0 <= jw <= 600`: the sum is at most `0`. Proof: each vertex is at most three times its forced-valuation value (`xJz_mono`, `yJz_mono`), the actual-valuation allowance implies the forced one (`allowed_mono`), then `local_013_A_ge_2`.

## 3. State of Glint's `009` Section 2 claim

With notes `04` and `05`, all of "`Y' <= Y`, `X' <= X`, a forbidden `Y` stays forbidden, and the base case is at most `0`" is in Lean for:
- `008`, all `A >= 1` (with `A = 1 -> f = 0`): `local_008_extra_y`.
- `013`, `A >= 2`: `local_013_A_ge_2_extra_y`.
- `013`, `A = 1`, row `(1, 0, 0, 0)`: `local_013_A1_extra_y`. This is the only `A = 1` partition up to permutation of the vertices.

Glint reads the forbid direction as "an allowed `Y` may become forbidden, which only removes masks". That is the direction `allowed_mono` proves.

## 4. Scope

Only the local sums. The class bins of E1 (forced or actual valuation), E3, the root multiplicity factor `2^{4 omega(Z)} 3^{3 delta_inf}` and the signature on items (i) and (ii) are text and reading questions. Nothing here is a signature.
