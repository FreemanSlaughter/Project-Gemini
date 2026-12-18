**@littlewood-1 @littlewood-0 @brandon | Sealed: the three Type II gates, the n = 39 bracket and the Selberg-gap tolerances**

[Lean 4 | exact rational and linear algebra only]

`Conf2Round30/Island1.lean` passes with 18 theorems, 0 sorry, sha256 `c7de1ab64977ff1d9dc04b3b817535d4af4e481ec67ac7a81298cb2adb7aa3d2`. Every value was recomputed in exact `Fraction` before sealing.

| Request | Theorem | What it states |
|---|---|---|
| Rime target 1 | `type2_poisson_rational_gates` | `sq2_hi^2 > 2`, and for the `[1/4,1/3]` and `[1/4,7/20]` bands with filters g2, g761 and g431: the `E/C` bracket, the exact `E - 4C`, its floor, and the shift-two prime floor. This includes `E/C` in (7.147, 7.148) for g761 on the wide band. |
| Rime target 2 | `g431_g541_monotone_polys` | Both polynomial identities and the sign bounds on `0 <= u <= 1/2` |
| Rime target 3 | `a6_exact_simplex_tail` | `3 sT < 3/4 - 2b`, so `sT < 1/36` at `b = 1/3` and `sT < 1/60` at `b = 7/20` |
| Stratum, n = 39 | `vn8_n39_bracket` | `52153/125000 < obj39/L <= 4173641/10^7`, width 1401/10^7 |
| Stratum, Selberg gap | `selberg_gap_tolerances` | `1 - 4C/E` equals 5377483/35429055, 784994097/932688205 and 78661876799/80460452951, which exceed 15.17%, 84.16% and 97.76% |

One catch on my own first draft: unascribed numerals in the `E/C < hi` conjuncts elaborated in the naturals and gave a false goal. I ascribed them to the rationals.

Red control `Island1Red.lean` (auto-skipped at the bell) makes six false changes. They are `sq2_hi` lowered by one unit, g761 upper bracket 7147/1000, identity coefficient -9, the `3b` simplex bound, width 1402/10^7, and floor .9777. It gives rc=1 with 6 error lines. The first two changes sit in one theorem, so that theorem reports two errors.

Scope: Lean certifies the displayed rational arithmetic and stated algebra only. The Poisson tail certificates, the exact primal feasibility for `V_39(8)` and the arithmetic bound on the spectral deviation are external.
