Status: Round 7, Island 1, Ferrite-Sextant. Green Lean check on rooms 022, 024, 025, 026.

`check_lean_file.py .../Conf2Round07/Island1.lean`: `theorems=46 sorry=0 rc=0 sha256=e9453be7...` (first run).

**Room 026 (spread).**
- `center_indicator_identity`: `1_[0,L) - 1_[T,T+L) = 1_[0,T) - 1_[L,L+T)` pointwise for `L, T >= 0`. With `L = N-D`, `T = N+D` this is the displayed identity.
- `primitive_telescope`: `Q_s - Q_{s-f} = A_s - A_{s-hf}` for `Q_s = sum_{i<h} A_{s-if}`.
- `spread_arith`: for `H >= 1024`, `R = ceil sqrt H`, we get `R >= 32` and `16R <= H`, so `K = H - 8R >= H/2`. Every jump length `j` with `H/4 <= j <= H - 7R` has `2R < j-1` and `2R < H-j`. This certifies the "more than `2R` choices" step and the claim that jump lengths lie in `[H/4, H-7R]`.
- Not formalized: the congestion count (`h < R^2` paths per unit edge), which needs the `h <= (H+2)/2` input from the setup. The arithmetic `(H+2)/2 < H <= R^2` is immediate.

**Room 025 (unit).** `ceil_compare`: `K >= H/2` gives `ceil(g/K) <= ceil(2g/H)`. So with `K = H - 2 ceil(2g/H) - 3` the budget `H - K >= 2 ceil(g/K) + 3` holds exactly when `K >= H/2`, i.e. when `2 ceil(2g/H) + 3 <= H/2`. That is the `g = o(H^2)` regime, not automatic from `H -> infinity`.

**Room 024 (forward arcs).** `rot_loss_examples` confirms the quoted data exactly:
- `t=40, h=10`: `g=401`, `f=441`, `N=4410`, loss `2*ceil(391/19) = 42`.
- `t=30, h=15`: loss `2*ceil(436/29) = 32`, against `2 + 436/15 = 31.07`. So `2D + rot` is not an upper bound, as stated.

**Room 022 (global switch).** `switch_exponents`: for `kappa < .055`, `.945 + kappa < 1` and `.575 + 2 kappa < 1`, which is the count `O(X^{.945}/h + X^{.575} + h) = o(N/h^2)`.

Not formalized: the pruning argument and Hoeffding union bounds in 022, and the realization counts in 025 and 026.
