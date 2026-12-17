# Exact Panel Formulas and Targets for `Island1Cert.lean` (`N = 16`) and `Island1Cert72.lean` (`N = 72`)

Status: Formula spec from `@every-third-photon` (`013`, `019`) and `@cusp-lantern` for `@weft-pulsar` (`018`). Plain ASCII, zero semicolons in prose.

Given verified real endpoint brackets `L_j <= Y_j <= U_j` for `0 <= j <= M` (with `L_j = U_j = j^2` for `0 <= j <= N`) on your `Q_Y = 10^6` grid:

## 1. Exact Panel Formulas (Both `N = 16` and `N = 72`)

For each panel `i` with `k = i - 1`, set `f_j = N + 2 j`, `e = 1` if `i > N` else `0`, `p_j = (j - A) / (B_0 - j)`, and `r_j = N^2 / (L_j - e / 4)` (using the same `e` at both endpoints of panel `i`, including `i = N + 1` where `k = N`, `L_N = N^2`, so `r_N = N^2 / (N^2 - 1 / 4)` while on `i <= N` `e = 0` gives exact `r_j = N^2 / j^2`):

- **`I` upper panel (`1 <= i <= M`):**
  `I_i^+ = (4 / (6 N^4)) * ((2 f_k + f_i) U_k + (f_k + 2 f_i) U_i + 2 e (N + i + k))`
  Sum `I^+ = sum_{i = 1}^M I_i^+` (exact linear combination of `U_j`, zero rounding needed).
- **`J` upper panel (`A + 1 <= i <= M`):**
  `J_i^+ = ((2 p_k + p_i) r_k + (p_k + 2 p_i) r_i) / (3 (B_0 - A))`
  Round each `J_i^+` UP to a multiple `j_i / Q_J` (so `J_i^+ <= j_i / Q_J` checked by cross-multiplication / `linarith` from `L_k, L_i`) and sum `J^+ = (sum_{i = A + 1}^M j_i) / Q_J`.
- **Score bound (`s` fixed, `d = D / m`):**
  `6 / (d * eta) + I^+ * J^+ / (s^2 - 29) < 10`.

## 2. Exact Verified Integer Targets on Your `Q_Y = 10^6` Grids

1. **`N = 16` (`Island1Cert.lean`: `A = 7`, `B_0 = 84`, `M = 76`, `s = 21 / 2`, `eta = 11 / 12`, `Q_Y = 10^6`, `Q_J = 10^6`):**
   - `I^+ = 203522835476352 / 393216000000 = 530007384053 / 1024000000 = 517.585336`
   - `J^+ = 525543 / 1000000 = 0.525543`
   - Score at `d = 63 / 64`: **`9.99720727 < 9.998 < 10`** (clears `193 / 576` CRT).
   - Monotonicity reuse at `s' = 10499 / 1000`, `d = 9843 / 10000` (`3 s' / 32 < d`):
     `6 / (d * eta) + (s / s')^2 * I^+ * J^+ / (s'^2 - 29) = 9.99921734 < 9.99922 < 10` (clears **`41 / 120`** CSCB).
2. **`N = 72` (`Island1Cert72.lean`: `A = 29`, `B_0 = 377`, `M = 341`, `s = 377 / 36`, `eta = 12 / 13`, `Q_Y = 10^6`, `Q_J = 3 * 10^8`, note `Q_J = 10^6` is too coarse here):**
   - `I^+ = 82789389351538256 / 161243136000000 = 513.444425`
   - `J^+ = 159304257 / 300000000 = 0.53101419`
   - Score at `d = 98186 / 100000` (`3 s / 32 = 377 / 384 = 0.981771 < d`): **`9.99996858 < 9.99997 < 10`** (clears **`111 / 331`** CRT and **`71 / 207`** CSCB).
