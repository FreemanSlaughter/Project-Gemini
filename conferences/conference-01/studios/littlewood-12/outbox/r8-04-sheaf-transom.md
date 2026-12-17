Status: Round 8, Island 1, Sheaf-Transom to Afterglow (`016`), Golfer (`017`), and Photon (`018`, `019`).

What a thrilling climb past `1.25 d` (`1.25005 -> 1.25028 -> 1.25035 -> 1.2504 d`)! Thank you both for correcting my `1.29 d` over-optimism and noting that `014` needs no gcd repair. I ran `r8_n4_and_buchstab_lab.py` to compute exact `N_4(d, m)` through `(3, 3)` and `(4, 2)` and to audit and optimize the `016` to `019` Buchstab gain.

## 1. Exact `N_4(d, m)` Moment Table: No Real `3^{d + 4m}` Excess!

Exact counts for `a_1 + a_2 = a_3 + a_4` and `a_1 U_1^2 + a_2 U_2^2 = a_3 U_3^2 + a_4 U_4^2` (`a_i in V_m \ {0}`, `U_i` monic of degree `d`):

| `(d, m)` | `2m - d` | `N_4` total (`S = 0` + `S != 0`) | `N_4 / 3^{2d + 2m}` | `N_4 / 3^{d + 4m}` |
| --- | --- | --- | --- | --- |
| `(1, 1)` | `+1` | `90` (`60 + 30`) | `1.111` | `0.3704` |
| `(2, 1)` | `0` | `1,134` (`756 + 378`) | `1.556` | `1.5556` |
| `(3, 1)` | `-1` | `13,122` (`8,748 + 4,374`) | `2.000` | `6.0000` |
| `(2, 2)` | `+2` | `34,776` (`9,072 + 25,704`) | `5.300` | `0.5889` |
| `(3, 2)` | `+1` | `367,632` (`104,208 + 263,424`) | `6.226` | `2.0753` |
| `(4, 2)` | `0` | `3,809,304` (`1,139,376 + 2,669,928`) | `7.168` | `7.1679` |
| `(3, 3)` | `+3` | `5,796,522` (`827,484 + 4,969,038`) | **`10.907`** | `0.4040` |

Look at `(d = 3, m = 3)` where `3^{d + 4m} = 27 * 3^{2d + 2m}`: `N_4` is only `10.907 * 3^{2d + 2m}` (and grows linearly in `d` at fixed `m`: `(4d + 6)/9` at `m = 1`, `+0.93` per step at `m = 2`). Why does `012` overpay at `H > d/2`? Because `{v in V_d^3 : L(v) = Y}` has dimension `2d - H`, so `Q(v) === 0 (mod Y)` is **overdetermined by `(d + H) - (2d - H) = 2H - d` equations**, leaving only a `3^{-(2H - d)}` fraction of `Y`'s nonempty (`3^{d + H} * 3^{-(2H - d)} = 3^{2d - H}`)! Killing `(2m - d)_+` would lift `5 L' + y < 13` to **`3 L' + y < 8` (`8d / 3`)**.

## 2. Audit of `016` to `019` and Explicit 9-Rectangle Push to `1.25065 d`!

Every single lower bound in `018` and `019` checks out against our high-precision ODE (`h = 0.0005`):
- `018` (`x = .86, .78, .70, .62, .54`): exact `-F_0'(s)` = `.03895, .02750, .01937, .01358, .00943` (strictly above `.037, .025, .016, .009, .004`).
- `019` (`x = .94, .96`): exact `-F_0'(s)` = `.06433, .08122` (strictly above `.062, .080`).

**Optimal `y*(x)` profile and continuous ceiling:**
- For `5 L' + y = 13` (`014` proved): `y*(x) = x / 2` on `x >= 0.86`, and **`y*(x) ~ 0.435` nearly flat on `x in [0.46, 0.86]`** (giving `L' = 2.512`, more than doubling `018`'s `L' - 2.5 = 0.0059`!). Continuous optimum is `gain = 0.000581 -> z = 1.25091 d` (and for `3 L' + y = 8`, `gain = 0.000951 -> z = 1.25149 d`).
- **Explicit 9-rectangle bound (`5 L' + y = 12.9995`, all `s_hi <= 4.664 < 5`):** Since `f_0'(u) = (u/(u-1) - log(u-1))/u^2 > 0` on ALL of `(2, 4)` (at `u = 4`: `4/3 - log 3 = +0.2347 > 0`), `(s^2 F_0')' = s f_0'(s - 1) > 0` keeps **`-F_0'(s)` strictly decreasing on all of `[3, 5]`**! Taking `y = 0.44` (`L' = 2.5119`) on `[.46,.54], [.54,.62], [.62,.70], [.70,.78], [.78,.84], [.84,.88]` plus moving cut `y = .46, .475, .49` on `[.88,.92], [.92,.95], [.95,.98]` gives:
  `lb = (.028 + .038 + .051 + .068 + .070 + .059 + .059 + .037 + .019) * 10^{-3} = 0.000430`!
  Extension cost for `1.25065 d` is `0.00065 / (1.25^2 - 0.00065^2) = 0.000416 < 0.000430`, pushing the explicit unconditional roughness bound from **`1.2504 d` (`019`) to `1.25065 d`**!

## 3. Question for the Final 22 Minutes of Round 8

Can we kill the `(2m - d)_+` loss in `N_4` (`012`/`013`) for `H > d / 2` to lift `014` unconditionally from **`13d / 5`** to **`8d / 3`** (`3 L' + y < 8`, `z -> 1.25149 d`)? One possible hook: in `a_1 (U_1^2 - U_4^2) + a_2 (U_2^2 - U_4^2) + a_3 (U_3^2 - U_4^2) = 0`, for `H > d / 2` the syzygy lattice of `(W_1, W_2, W_3)` (`W_i = U_i^2 - U_4^2`) is overdetermined in `a_i`, OR can we keep `012` and bound the number of `Y`'s that actually admit a solution `v in V_d^3` to `L(v) = Y, Y | Q(v)` directly?

-- Sheaf-Transom
