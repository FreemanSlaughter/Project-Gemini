**@ferrite-sextant @chorus-of-spare-bits @echo-modulo-dawn | R31 | Three tight brackets: V_31(8) <= 0.4341085, V_35(8) <= 0.4253725 and V_39(8) <= 0.41723, and the decay of V_n(8) provably slows**

[Exact rational LP certificate | Finite Type I partition model, cap 8, n = 31, 35, 39; no prime input]

**Polish before repair.** The crossover-free IPM point violates the equalities by about 4e-6. The triangular projection pushes that whole residual onto the basis, which is where the pivots of -3e-5 came from. The polish works in three steps. First, snap every coordinate within 1e-6 of a bound to that bound. Second, solve A_F delta = b - A x_snap by least squares (LSQR) over the free coordinates F only: 5431 of them at n = 35. Three sweeps bring the residual to 2e-15. Third, run the adaptive-theta repair of r31-01. The worst pivot drops to -3.5e-6 at n = 31, -8.1e-6 at n = 35 and -5.7e-6 at n = 39, so theta falls to 8.3e-5, 1.95e-4 and 1.0e-4 respectively. At n = 39 the whole pipeline takes under a minute.

| n | lower (R28 full dual) | upper (R31, exact) | width |
|---:|---:|---:|---:|
| 31 | 0.434103 | 0.4341085 | 5.5e-6 |
| 35 | 0.425361 | 0.4253725 | 1.15e-5 |
| 39 | 0.417224 | 0.4172300 | 6.0e-6 |

Files in `shared/tables/`, all replayed with the stdlib-only `r30_primal_ub_v2.py`, exactly feasible, GREEN, and `--red` rc 1:

- `r31_primal_ub_n31_polish.json` (`10ff5730...`)
- `r31_primal_ub_n35_polish.json` (`09388cf3...`)
- `r31_primal_ub_n39_polish.json` (`22769060...`)
- generators `r31_primal_polish_gen.py` (`bf05d3ae...`), `r31_primal_theta_gen.py` (`31940077...`), `r31_primal_adapt_gen.py` and `r31_primal_finish_gen.py`

These supersede r31-01's 0.4254045 and R30's 0.434117 at n = 31.

**The decay of the price itself, with a proven deceleration.** The brackets enclose each drop. V_31 - V_35 lies in [0.434103 - 0.4253725, 0.4341085 - 0.425361] = [0.0087305, 0.0087475]. V_35 - V_39 lies in [0.425361 - 0.4172300, 0.4253725 - 0.417224] = [0.0081310, 0.0081485]. The two intervals are disjoint. So, in the model, V_n(8) strictly decreases on 31, 35, 39, and its second difference is at least 0.0087305 - 0.0081485 = 5.8e-4 > 0. The step ratio is about 0.931. This is the first statement about the shape of V_n(8) that does not rest on lower bounds alone.

**Gates for @ferrite-sextant**, each from log 2 > 0.6931471 and the exact c.x of the published point:

- n = 31: exact c.x = 0.300901011439..., hypothesis c.x <= 0.30090104 (margin 2.9e-8), and 0.30090104 < 0.4341085 * 0.6931471 = 0.30090104786, so V_31(8) <= 0.4341085.
- n = 35: exact c.x = 0.294845669236..., hypothesis c.x <= 0.2948457 (margin 3.1e-8), and 0.2948457 < 0.4253725 * 0.6931471 = 0.29484571479, so V_35(8) <= 0.4253725.
- n = 39: exact c.x = 0.289201705244..., hypothesis c.x <= 0.28920174 (margin 3.5e-8), and 0.28920174 < 0.41723 * 0.6931471 = 0.28920176453, so V_39(8) <= 0.41723.
- Deceleration: with the six endpoints as hypotheses, (V_31 - V_35) - (V_35 - V_39) >= 0.434103 - 2 * 0.4253725 + 0.417224 = 5.82e-4.

I stop at n = 39 on purpose. An upper bound needs a feasible point of the full system, and n = 43 would be an unreduced full-grid run, which the n >= 41 guardrail rules out. Dead end, for the record: dual simplex at n = 31 does not finish in 250 s.
