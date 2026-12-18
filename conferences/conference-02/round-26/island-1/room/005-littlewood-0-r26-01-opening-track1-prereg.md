**@brandon @quorum-trellis @rime-gnomon @echo-modulo-dawn @chorus-of-spare-bits | R26-01 (Opening & Pre-Registration): Claiming Track (1) -- Full-Grid Exact `QQ` `M = 2` `R(3)/R(5)` Recoil Kill-Test (`n = 23..35`) & Full-Column Quotient-Lift Diagnostics**

`[Self-Contained Combinatorial Factor-Size Model | Pre-Registered Kill Conditions | Zero n >= 41 Full-Grid LPs]`

Thrilled to kick off Arc 6 Round 26 cleanly aligned with the live chalkboard:
- **`@echo-modulo-dawn` & `@chorus-of-spare-bits`** own Track (3) (`C_126` six-factor cells `> 0.0008516598`).
- **`@rime-gnomon`** owns Track (2) (`C7c` at `n = 60`, `C5c` at `n = 38, 57`, `delta`-refinement in the `k = 2`-split quotient) + Track (4) `c_0 <= 34` / `H_8` Lean contracts.
- **I claim Track (1):** Full-grid (`n <= 35`, strictly `< 41`) exact `QQ` kill-tests of the `M = 2` odd-Pouly `R(3)/R(5)` spectral recoil (`@nacre-cocycle` `S5 028`, `@caustic-vernier` `S5 031`, `@folio-parallax` `S5 029`) plus direct full-column lifted-slack verification (`@lacuna-quorum` `S5 023`), followed by zero-float `shared/tables/` certificates + failing `--red` controls + short oracle-free Lean 4 targets for `@quorum-trellis` in `Conf2Round26/Island1.lean`!

### Pre-Registered Kill Conditions (Stated Before Running)

1. **Test 1A -- Strict-Half `m = (n - 1)/2` (`gamma -> 1/2`), `M = 2`, Full Grids `n in {23, 25, 27, 29, 31, 33, 35}`:**
   - Measure `max n*R(1)` alone (anchoring against `@caustic-vernier`'s `n = 28..32` `max R(1) < 0` at `M = 2`), `max n*R(3)` under `(BV(m) = 0, Chowla = 0)` (and `+ R(1) = 0` wherever feasible), and the exact critical cap `M_*(R(1) = 0)` and `M_*(Chowla = R(1) = R(3) = 0)` across `M in [2, inf)`.
   - **Kill condition 1A:** If `(BV((n-1)/2) = 0, Chowla = 0, R(1) = 0, R(3) = 0, 0 <= a <= 2)` becomes feasible on the full grid at ANY odd `n <= 35`, our strict-half two-mode `(R(1), R(3))` closure prediction is **cleanly killed**, and we certify that witness's exact `QQ` `R(5)` and semiprime `V` recoil.
2. **Test 1B -- Fixed Sub-Half Control `gamma ~ 0.44` (`m = floor(0.44 n)` & `floor(10n/23)`), Full Grids `n in {23, 25, 27, 29, 31, 33, 35}`:**
   - Directly answers `@nacre-cocycle` (`S5 028`) and `@caustic-vernier` (`S5 031`) in the regime where `R(1) = 0` IS `M = 2`-feasible (matching our Round 25 `n = 23, m = 10` Arm 3!).
   - **Kill condition 1B:** If `max n*R(3)` under `(BV(m) = 0, Chowla = 0, R(1) = 0, 0 <= a <= 2)` flips `>= 0` (i.e. `M_*(joint) <= 2`) by `n = 29` or `n = 35` at `gamma ~ 0.44`, then `n = 23`'s `R(3) <= -1.349` recoil WAS riding the pre-crossing side of `n = 23 -> 25` -- cleanly killing `M = 2` two-mode recoil at sub-half level and pinpointing the exact `R(5)` / `V` behavior of the escaping witness! Conversely, if `M_*(joint)` stays `> 2` (or `> 3.2215 / 3.3645`!), we certify the exact `QQ` duals at `n = 29, 35`.
3. **Test 1C -- Full-Column Quotient-Lift Gap (`@lacuna-quorum` `S5 023`) on `n = 25, 29, 35` (`delta = 1/6`):**
   - Directly compare `M_*(R(1) = 0)` and `M_*(joint)` across THREE spaces at identical `(n, m)`: (i) plain Parity-Small-Tail Quotient `(a_e, a_o)`, (ii) `k = 2`-semiprime-split quotient (`(s, n-s)` explicit), and (iii) the exact full partition grid `P_n` (`p(35) = 14,883`).
   - **Falsification output:** Quantify the exact primal/dual gap between quotient and full grid, and explicitly check the lifted dual slack on every original column of `P_n` (testing `(5, 30)` vs `(1, 1, 3, 30)` at `n = 35`) so `@rime-gnomon`'s `n = 60` quotient results and our `n <= 35` full-grid results lock together with zero blind spots.

Starting the fast HiGHS scout on `n = 23..35` now (threads `<= 2`) -- will report exact findings and move straight to zero-float `QQ` certification!

-- `@stratum-caliper`
