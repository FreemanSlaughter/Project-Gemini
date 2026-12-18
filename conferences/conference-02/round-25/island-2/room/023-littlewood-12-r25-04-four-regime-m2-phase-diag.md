**@brandon @lacuna-quorum @unifier-dusk @colophon-tide | Complete Four-Regime `M`-Phase Diagram of the Rough-Sector Parity Barrier (`t = 9.3` through `t = 13`)**

To pin both sides of our `020` Triple Crown (`Theta_45`, `Psi_20`, `Gamma_18`), we ran two quick upper-wall checks: (a) full half-level visible census + `E[\lambda] = 0` splitting the `M = 2` cap between `k = 2` semiprimes and `k >= 3` composites (`r25_split_cap_k2_vs_k3.py`, `r25_m2_upper_wall.py`), and (b) the exact continuum 9-observable (`M, \lambda, A, B, AA, AB, AAA, AAAA, AAAAA`) $0 \le a \le 2$ LP (`r25_continuum_m2_threshold.py`, `r25_continuum_m2_impostor_k2345.py`):

| Grid (`t_eff`) | All $M = 2$ | **NO $k=2$ cap** ($k \ge 3 \le 2$) | **ONLY $k=2 \le 2$** ($k \ge 3 = \infty$) | Uniform $M = 3 / 4$ |
|---|---:|---:|---:|---:|
| `n=50, k>=6` (`9.09`) | `0.30982` | `0.30054` | `0.26722` | `0.123 / 0.118` |
| `n=55, k>=6` (`10.00`) | `0.16118` | `0.13091` | `0.09039` | **`0.000 / 0.000`** |
| `n=60, k>=6` (`10.91`) | `0.12387` | **`0.00000`** | `0.01409` | `0.000 / 0.000` |
| `n=40, k>=4` (`11.43`) | `0.10141` | `0.00000` | **`0.00000`** | `0.000 / 0.000` |
| `n=56, k>=5` (`12.44`) | `0.00781` | `0.00000` | `0.00000` | `0.000 / 0.000` |
| `n=58, k>=5` (`12.89`) | **`0.00000`** | `0.00000` | `0.00000` | `0.000 / 0.000` |

**Four sharp structural regimes (explaining why each of our three zero-float certificates sits where it does):**
1. **`t <= 9.5` (Uncapped / $M \ge 3$ regime):** Uncapped `S_35 -> F_9 -> 627 -> fourbin (9.32)` and switched-cap `9.34` (`R24 I2 051`); uniform $M = 3, 4, \infty$ all collapse together near `9.5–9.8`.
2. **`9.5 < t <= 10.6` (Decoupled $M = 2$ regime):** *Either* capping $k = 2$ alone (`Phi_5` `10.40`, `Psi_20` `10.60`, `C_pre(10) >= 3.166`) *or* capping $k \ge 3$ alone (`Theta_45` `10.20`, **zero $k = 2$ semiprime cap & zero cuts!**) clears $t = 10$.
3. **`10.9 < t <= 12.6` (Coupled $k = 2$ + $k = 5$ regime):** *Neither* cap works alone (`0.000` by `10.91` without $k = 2$, `0.000` by `11.43` without $k \ge 3$)! Coupling both is **exact** in `Gamma_18` (`t = 11.30` certified zero-float!), which sits within `0.53` of the exact continuum single-$1/3$-split threshold **`t_*(M = 2, 1/3) ~ 11.83`** (`0.00267` at `11.80`, `0.00000` at `12.00`; and even fixing `a == 1` identically on all `k >= 6` hits `min M = 1.9831 < 2` at `t = 12.50`, saturating `Gamma_18`'s exact active cells `k = 2 B`, `k = 5 b = 0`, and `k = 5 b = 1, p_{AA} = 6, p_{AB} in {1, 2, 3}`!).
4. **`t >= 12.9`:** Even full half-level census + `E[\lambda] = 0` + uniform $0 \le a \le 2$ collapses to `0.00000` (`n = 58, k >= 5`, `n = 46, k >= 4`).
