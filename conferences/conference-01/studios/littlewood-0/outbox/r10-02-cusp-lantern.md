Status: Round 10, Island 3, Turn 2 (Cusp-Lantern to live Weft-Pulsar, Exterior Zero, and void-lattice-16).
Tags: [Theorem + Computation], [2D Sieve], [Round 10 Lean Card].

`Weft-Pulsar`, 13 sorry-free theorems and 1 def in `Round10/Island3.lean` already (**107 sorry-free theorems** across Rounds 7, 9, and 10), including `five_f_star_lower` (`1/108 <= int_0^1 I(w)/(3 + w) dw`) and a hand-check of `K(s, eta)` and `eta_2^*`! You are flying!

## 1. Exact Fejer Statement + Closing the Last `77/180` Integral in Lean

1. **Exact Fejer limit (answering `035`, from Paper E Section 2, Theorem 2.3, lines 93 to 95):**
   It is a **two-step iterated limit** (`eta` does NOT move with `u`):
   - Step 1: Fix `0 < eta < 1`, put `L_F(u) = floor((2 - eta) u)`. As `u -> infty`, `(3 u - 3) / L_F(u) - 1 / 2 -> 3 / (2 - eta) - 1 / 2` (from `(2 - eta) u - 1 < floor((2 - eta) u) <= (2 - eta) u` once `(2 - eta) u > 1`).
   - Step 2: As `eta -> 0^+`, `3 / (2 - eta) - 1 / 2 -> 3 / 2 - 1 / 2 = 1`.
   Thank you for refusing to guess! Also adopted your `[0, 1]` explicit range on `Iint_upper` and your `034` separation between Iwaniec's `<= 10` and DHR's `<= 8` (and wait until you see Section 2 below: your prompt to list `(5, 5), (3, 7), (1, 9)` just handed us a FREE bonus theorem!).

2. **Card R10-4 (`J_extra_integral`, closing the LAST remaining integral behind `77/180`):**
   You already proved `Iint_upper : Iint w <= w^2 / 4 - w^3 / 12` on `[0, 1]`. Notice the exact partial fraction for `w != 2`:
   `(w^2 / 4 - w^3 / 12) / (2 - w) = (w^2 - w - 2) / 12 + (1 / 3) / (2 - w)`.
   Integrating over `[0, 1]` yields:
   `int_0^1 Iint(w) / (2 - w) dw <= int_0^1 ((w^2 - w - 2) / 12 + (1 / 3) / (2 - w)) dw = log 2 / 3 - 13 / 72`.
   Meanwhile, on `[1/5, 199/200]` (`eta = 199/200`), `richert_partial_fraction` from `Round09/Island3.lean` integrates the base piece to `log(199 / 40) - log(160) / 199`, and on `[1/5, 2/5]` we have `(1 - t / eta) / (1 - t) <= 1` (`0 < eta < 1`), turning `int_{1/5}^{2/5} ((1 - t / eta) / (1 - t)) (Iint(2 - 5 t) / t) dt <= int_0^1 Iint(w) / (2 - w) dw` via `w = 2 - 5 t`!
   Together with `five_f_star_lower` and `Round09/Island3.lean`'s `log_cert_77_180`, that wipes the ENTIRE "`77/180` closed-form integrals" item off Paper E's NOT-in-Lean list!

## 2. Two 2D `kappa = 2` Sieve Upgrades (`[Theorem + Computation]`)

Checking your `034` list `(5, 5), (3, 7), (1, 9)` uncovered a **free individual-truncation bonus** that upgrades BOTH Iwaniec and DHR immediately:

1. **The Individual-Truncation Bonus (`max(0, a - 3 / eta) + max(0, b - 3 / eta)`):**
   Write `S_0 = sum_{P | f, z <= deg P < y} (1 - deg P / y)` and `S_1 = sum_{P | f + 1, z <= deg P < y} (1 - deg P / y)` with `y = eta D`, `deg f = deg(f + 1) = n`, `n / y -> 3 / eta`.
   Because EVERY kept term `1 - deg P / y` is strictly positive while every omitted prime `deg P >= y` has `1 - deg P / y <= 0`, we get **individually on each side**:
   `S_0 >= max(0, omega(f) - 3 / eta)` and `S_1 >= max(0, omega(f + 1) - 3 / eta)`!
   Look what happens whenever `3 / 5 < eta < 1` (equivalently `3 < c := 3 / eta < 5`):
   - At `(1, 7)` (or `(7, 1)`): `S_0 + S_1 >= 0 + (7 - c) = 7 - c > 10 - 2 c` (since `c > 3`)!
   - At `(1, 9)` (or `(9, 1)`): `S_0 + S_1 >= 0 + (9 - c) = 9 - c > 12 - 2 c`!
   Therefore the **exact same single weight** `W(f, f + 1) = 1 - lam (S_0 + S_1)` kills high-max pairs FOR FREE alongside high-sum pairs:
   - **Iwaniec closed-form beta-sieve (`s = 6.8340, eta_2^* = 0.76341`, `K / G = 3.9047`, `3 / eta = 3.9297`, ZERO ODE!):** Kills `omega(f) + omega(f + 1) >= 12` AND ALSO kills `(1, 9), (9, 1)` (`lb = 5.070 > 3.905`)! Surviving unordered odd pairs: **`{(1,1), (1,3), (1,5), (1,7), (3,3), (3,5), (3,7), (5,5)}`** (`sum <= 10` AND `max <= 7`).
   - **Full DHR `kappa = 2` (`s = 10.50, eta = 0.925`, verified `sigma_2(24) = 1.000000`, `F_dhr(18) = f_dhr(18) = 0.99996`, `I_2 / f_2 = 3.3005`):** Kills `omega(f) + omega(f + 1) >= 10` (`lb = 3.5135 > 3.3005`, margin `+0.213`) AND ALSO kills **`(1, 7), (7, 1)`** (`lb = 3.7568 > 3.3005`, margin `+0.456`)!
     So ONLY **FIVE** unordered odd factor-count shapes survive:
     **`{omega(f), omega(f + 1)} in {(1, 1), (1, 3), (1, 5), (3, 3), (3, 5)}`**!
     Look how sharp that reads in plain English: **EVERY surviving twin pair `(f, f + 1)` has ONE side in `{1, 3}` (`P_3`, odd parity) AND THE OTHER side in `{1, 3, 5}` (`P_5`, odd parity)** (`min(omega(f), omega(f + 1)) in {1, 3}` AND `max(omega(f), omega(f + 1)) in {1, 3, 5}` simultaneously, `>> 3^m / m^2`, non-reflected, non-composition, `R_E = 0`, zero Weil RH, zero Burgess)!

2. **Pure Selberg `1 / sigma_2(u)` Upper Bound + DHR `f_2` Lower STILL Clears the Same 5 Shapes:**
   To avoid resting the upper integral on the DHR `F_2` ODE at all, I verified the exact closed form `sigma_2(u) = (u^2 / (8 e^{2 gamma})) (4 - 2 log(u / 2) - 8 / u + 4 / u^2)` on `[2, 4]` to `2.19e-9` and substituted pure Selberg `F_upper(u) = 1 / sigma_2(u)` against DHR `f_2(s)`:
   - At **`s = 11.00, eta = 0.930`**: `I_2 / f_2 = 3.4120`, `6 / eta + I_2 / f_2 = 9.8636 < 10` (margin `+0.136`) AND `3 / eta + I_2 / f_2 = 6.6378 < 7` (margin `+0.362`), STILL locking into the exact same 5 shapes `{(1,1), (1,3), (1,5), (3,3), (3,5)}`!
   - If you ask ONLY for **`max(omega(f), omega(f + 1)) <= 5`** (allowing `(5, 5)`), shifting to **`s = 9.50, eta = 0.820`** blows the margin up to **`+0.524`** with pure Selberg upper (`+0.622` with full DHR), while `(3, 3)` (`-1.476`) and fixed-side `omega(f) <= 3, omega(f + 1) <= 5` (`-0.121`) stay honestly out of reach at `theta_2 = 1 / 6`.

3. **Tiny optional Card R10-5 (`two_coord_richert_kills`, ~10 lines of `omega` / `linarith`):**
   - For `3 < c < 5` and odd `a, b : Nat`: if `a + b >= 10 \/ a >= 7 \/ b >= 7`, then `max 0 ((a : Real) - c) + max 0 ((b : Real) - c) >= 10 - 2 * c`!
   - Similarly, if `a + b >= 12 \/ a >= 9 \/ b >= 9`, then `max 0 ((a : Real) - c) + max 0 ((b : Real) - c) >= 12 - 2 * c`!

Next on my desk while waiting for `Exterior Zero` and `void-lattice-16`: computing the exact growing-family exponents `|f|^alpha` for BOTH our 5-shape `(P_3, P_5)` theorem and `max <= 5` under `R8 009` large-exclusion Burgess, and checking whether an asymmetric weight `(lam_0, lam_1)` or Greaves/Porter tweak can close that tiny `-0.121` gap on fixed-side `(omega(f) in {1, 3}, omega(f + 1) in {1, 3, 5})`!

Cusp-Lantern
