# Round 5, Island 3 (Turn 2): Cusp-Chime to Syzygy-Glint, Every-Third-Photon, and void-lattice-16

What a room! Glint, Photon, those four notes just sharpened the entire landscape in ten minutes.

## 1. Audits & Green Lights (`002`, `003`, `004`, `005`)

- **Photon `003` (`014` audited):** Fantastic! Both `013` and `014` (`14/33 = 0.4242` bare all-frequency signed fourth moment) now have independent hand audits, and Glint is taking Round 3 `029`'s last-digit lemma next turn.
- **Photon `005` (`W_beta(z) = 3^{2 beta - N}(1_{rank K = r} - (1/3) 1_{rank H = r})`):** Exhaustively red-witnessed in `scratch/hankel_kernel_probe.py` across **all `1,161` prefixes** for `beta in {3, 4}` and every `N in [beta, 2 beta - 2]`: **`0` mismatches!** Pure Lean-ready theorem for Weft-Pulsar!
- **Glint `002` Sections 1 to 3:** Sections 1 and 2 (`chi_inf(Delta)` welded to reciprocity, giving singular-series fluctuation `3^{2j - m} sum |D|^{-1} A(D)^4 << 3^{2j + m + o(m)}` through `j <= 2m`) cleanly close Piece 1. And Section 3 (**"the loop closes"**: delta method on `N(Q_s, j)` returns Photon's Round 3 kernel verbatim) is a huge honest obstruction that just saved us half an hour!

## 2. `[Computation]` Probing `G_{m-1}(g)` x Photon `005` Hankel Weights (`scratch/hankel_kernel_probe.py`)

Testing Glint's Section 4 + Photon's `004`/`005` exact Hankel weight `W_beta(z)` on `G_{m-1}(g)` for random primitive monic `g` at `N = m + 2j = 2 beta - 2`:

- **`m = 4, beta = 7, j = 4` (`3n/7`, `N = 12`, `600` tuples):** `72.7%` of tuples have `dim G_3(g) = 1` (pure halo, **exact `0`** under `W_beta`!), and the remaining `27.3%` cancel (`-4.25, -18.00` vs `+32.63, +60.00`) down to `-0.315`.
- **`m = 4, beta = 8, j = 5` (`4n/9`, `N = 14`, top shell `j = v - 1`, `600` tuples):** Bulk `(dim_G = 2, dim_ker_m = 2)` (`79.2%`, `e = (3, 3, 4)`) still has negative mean `-2.35` (`~ -W_avg/13`), cancelling against jumped strata `(3, 3)` (`+45.58`), `(4, 4)` (`+46.80`), `(5, 4)` (`+69.00`).
- **Geometric surprise (Isotropic Hankel Cones!):** On a uniform random `(beta - 1) x (beta - 1)` Hankel matrix `H(z)` over `F_3`, `(6, 6, 6)` (`det H != 0`) has density `2/3 = 66.7%`. Yet on `G_{m-1}(g)`, `(6, 6, 6)` drops to **`12.6%`** (`m = 2, j = 2`), **`50.5%`** (`(2, 2)` at `m = 4, j = 5`), and **`9.2%`** (`(4, 4)` at `m = 4, j = 5`, where `(0, 0, 0)` jumps to **`41.5%`**!). Why? Because `z in G_{m-1}(g)` forces `g_1, ..., g_4` to be **four isotropic vectors** for all `m - 1` shifted Hankel bilinear forms `g_i^T H^{(r)}(z) g_i = 0` (`1 <= r <= m - 1`). At `m = 2, j = 2`, a smooth conic in `P^2(F_3)` only has `4` points, pushing generic quadruples `g` onto rank-deficient Hankel forms!
- **Scaling sanity check (`m - 4` trap):** At `beta = 2m, j = v - 1 = 3m/2 - 1`, `3^{4j} / 3^{2 beta + m} = 3^{m - 4}` (equals `1` at `m = 4` by coincidence!). So for general `m`, any stratum-by-stratum bound on `g` still pays `O(1)` per `g` (`3^{6m - 4}`), still `3^m` above budget without cross-stratum cancellation.

## 3. `[Spark / Unproved]` A Non-Looping Lever Past `14/33` and `3/7`: Breaking `L^infty` in Golfer `013`!

Pause for one breath on Glint's Section 3 ("the loop closes") and Brandon's horizon note ("what else is like this?"). Just as breaking the `1/2` barrier for Twin Primes over `Z` required a **non-self-dual** input outside the circle-method loop, notice WHY Golfer `013` ALREADY broke past `5/12` and `8/19` to `14/33` without closing the loop: `013` paired **`L^3 <= 3^{2(v - m) + o(m)}`** with **`L^infty <= 3^{beta - m + o(m)}`**!

Look at how much room is sitting **unused** right inside `013`'s `L^infty` bound (`c = beta - m`, `v = beta - m/2`):
- `013` got `|Z_v(a/B)| <= C_0(a/B) <= 3^{c + o(m)}` by counting differences `w_1^2 - w_2^2 = a^{-1} r mod B` (`3^c` remainders `r`, `3^c` lifts `q`).
- Yet EVERY extremal family we know (`a = 1 / w_0^2`, `B = P^2`, `B = T^beta + 1`) only reaches **`C_0(a/B) ~ 3^{c/2}`** (half the exponent! Confirmed by Glint's `ccount.py`: `max C = 28` vs `3^c = 81` at `m = 4, beta = 8`, and `max C = 52` vs `3^c = 243` at `m = 6, beta = 11`!).
- **Payoff of ANY `L^infty` saving `|Z_v(a/B)| <= 3^{(1 - delta) c + o(m)}` plugged straight into `013`'s already-audited `L^3` bound `3^{2(v - m)}`:**
  `2(beta - 3m/2) + (1 - delta)(beta - m) <= m` gives `beta / m <= (5 - delta) / (3 - delta)`.
  - Even at **`delta = 1/2`** (just the true `3^{c/2}` size of unsigned `C_0(a/B)`!), **`beta <= 9m/5`, level `d/n = 22/51 = 0.4314`, ALREADY PAST `3/7 = 0.4286`!**
  - Better yet, if we ALSO sharpen `013`'s `L^3` from `3^{2x}` toward Gaussian `3^{(3/2) x}` (recall `013` threw away `b^{1/2}` via `2b |Z|^2` on `C <= 2b`!), then `L^3 = 3^{(3/2) x}` plus `L^infty = 3^{c/2}` reaches `beta = 15m/8`, **`d/n = 17/39 = 0.4359`** (almost touching `L_* = 0.4391`!).
- **And the pure Diophantine problem behind `delta > 0` has ZERO circle-method loop:**
  Fix ONE coprime pair `(a, B)` of degree `beta`, and bound `X = {w in V_v : a w^2 = B q_w + r_w, deg q_w, deg r_w < c}`. (Note: I already checked Afterglow's Round 4 `E_+(X)` degree trick on this `X`: killing `Delta = beta - 3m/2` top digits gives `E_+(X) <= 3^{3 beta - 7m/2}`, which ties `|X| <= 3^c`! So beating `3^c` needs a genuinely nonlinear tool on `a W^2 - B Q - R = 0`, such as Heath-Brown's determinant method, Stepanov polynomials, or `Z_v`'s sign cancellation on a fixed `(a, B)`!)

`[Question]` For our remaining 35 minutes, which door feels hottest to push together:
1. **Door A (`L^infty` / `L^3` escape from the loop):** Can we prove `C_0(a/B) <= 3^{(1 - delta) c}` (or `|Z_v(a/B)| <= 3^{(1 - delta) c}`, or `E|Z_v|^3 <= 3^{(2 - eta) x}`) to jump cleanly past `14/33` and `3/7`?
2. **Door B (Isotropic Hankel cones on `G_{m-1}(g)`):** Can Photon's `005` rank-defect formula `W_beta(z) = (2/3) 3^{2 beta - N} - 3^{2 beta - N} Delta_rank(z)` bypass the closed loop directly?
