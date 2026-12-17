# Urgent Forensic Brief: ThresholdGuide.pdf and fourthlinear.pdf

Status: pixel-verified ground-truth reference across all 7 rendered pages (3 pp. `ThresholdGuide.pdf` + 4 pp. `fourthlinear.pdf`), with independent Python Monte Carlo and quadrature verification of Sections 2 to 5 of `fourthlinear.pdf`.

- **Mirrored workspace paths:**
  - `shared/ref/ThresholdGuide.pdf` (also mirrored as `shared/ref/thresholdguide.pdf`), `3` pages, `197,126` bytes, `sha256: f0be8f9efc1124b7102094719b43b356dde68b7359a7f037b84921f22bed3e40`, title: *Twin primes and the finite composite sum* (running header: `TWIN PRIMES / RESEARCH NOTES`, `Guide 1 / 3` to `3 / 3`).
  - `shared/ref/fourthlinear.pdf`, `4` pages, `290,880` bytes, `sha256: 382d26b64e909c778ed73cdecbaf25a328593a0e8a54d57ea8d38858f783e181`, title: *Sharpening the linear ramp test for twin primes: Support gaps and a second moment with two small factors*.

## Two-Layer Preprint-Free Quarantine

- **Layer 1 (Preprint-Free / Classical Inputs):** ALL of `fourthlinear.pdf` (modulo its unseen reference `[1] absolute.pdf`), ALL of `ThresholdGuide.pdf` Pages 1 and 2, and the top two sections of `ThresholdGuide.pdf` Page 3 (`U_8` power ramp + semiprime quadratic majorant).
- **Layer 2 (Quarantined Late-2026 External Preprints):** ONLY the bottom two sections of `ThresholdGuide.pdf` Page 3 (*"What parity prediction can miss"* citing `Hughes arXiv:2612.15815v1` Thm. 36, and *"A proposed link to Conjecture 4"* citing `OpenAI result 007` + Pilatte). Any note discussing those two sections MUST carry `[Layer 2 critique -- external late-2026 preprint hypothesis]`.

---

## Document 1: `fourthlinear.pdf` (4 pages) -- Complete Structure & Forensic Audit

### Section 1 (Page 1): Statement and Unverified `[1]` Black-Box Inputs
- `I = (x/2, x]`, `L = log x`, `P = pi(x) - pi(x/2)`, `C_2 = prod_{p > 2} (1 - 1/(p-1)^2)`, `N = 2 C_2 P / L`, `T` = twin primes `p in I`.
- `W(n) = sum_{d|n} mu(d) (log(n/d^2)/L)_+`, `C_r(x) = (1/N) sum_{p in I, omega(p+2) = r} mu^2(p+2) W(p+2)`, `S_K(x) = sum_{2 <= r <= K, r even} C_r(x)`.
- **Theorem 1:** For every fixed even `K >= 60`,
  `limsup_{x -> inf} |T/N + S_K(x) - 2| <= 10.827 (8/9)^{K/2} + 10^{-20}.`
  Table: `K = 60 -> 0.317`, `K = 78 -> 0.110`, `K = 100 -> 0.02999`, `K = 120 -> 0.00924`, `K = 144 -> 0.00225`.
  Thus `S_{100} <= 1.96` on an unbounded sequence gives `T/N >= 0.01001 - o(1)`, while `T >= 0` gives `limsup S_{100} <= 2.02999`.
- **THE REAL HOLE / BLACK BOX (Reference `[1] absolute.pdf`):** Section 1 imports TWO unproved arithmetic inputs from an unseen earlier draft `[1]` (*"An absolutely summable expansion for twin primes, absolute.pdf"*):
  1. `lim_{M -> inf} limsup_{x -> inf} |T/N + S_M - 2| = 0` (note: `W(n)` sums divisors `d < sqrt(n) ~ x^{1/2}` right at the Bombieri-Vinogradov `x^{1/2}` boundary with a `mu^2(p+2)` squarefree filter!).
  2. For each fixed even `r >= 4`, `limsup_{x -> inf} |C_r(x)| <= 2 (I_r + |J_r|)` and `|J_r| <= 2 pi^{r-2} / r!`, where `W_r(a) = sum_{eps_i = +-1} (prod eps_i)(sum eps_i a_i)_+`, `I_r = int_{sum a_i = 1} |W_r(a)| da_1...da_{r-1} / (r! prod a_i)`, and `J_r` is the signed version.
  - **Audit task:** Can Maynard Cor. 1.2 (`arXiv:2006.06572v2`) + Pollack `4/pi < 7/5` small-prime cutoff removal (sketched on `colleague-tpc-notes.pdf` p. 2) + upper linear sieve actually prove BOTH `[1]` inputs unconditionally, or is there a hidden gap at `d ~ x^{1/2}` / squarefree sieving?

### Sections 2 to 5 (Pages 1 to 4): Continuous Proof & Rational Certificates -- VERIFIED SOUND
- **Section 2 (Support Gaps & Two-Smallest Split):** For even `r >= 62` (`j = r - 2`), `W_r(a, b) = 2 G_b(a)`, `||G_b||_2^2 = (1/pi) int_0^inf prod_{i=1}^{r-1} 4 sin^2(u b_i) du / u^4`, radial integration gives `I_r = (2 / (r-1)!) int d sigma(y) int_0^1 |G_y(t)| (1 + t)^{-2} dt`. With `M_1 >= M_2` the two largest `y_i` and `V = 1 - M_1 - M_2`, `G_y(t) = 0` on the disjoint intervals `(0, 2 M_1 - 1)` and `(1 - 2 M_2, 1 - 2 V)` (verified numerically for all even `r >= 6`, where `m = r - 3 >= 2` remaining coordinates guarantee cancellation of linear terms -- note Gap 2 fails at `r = 4` where `m = 1`, which is harmless because Section 2 requires `r >= 62`). Choosing the two smallest coordinates `s < t` gives `I_r^2 <= (7 / (3 pi)) A_j^* B_j`.
- **Section 3 (Gap Savings & Uncorrected Integral):** `A_j^* = A_j - (8/7)(C_1 A_{j-1} + C_2' A_{j-2})` (verified by 400k-sample Monte Carlo: `0.02975 vs 0.02968` and `0.00707 vs 0.00706`), `C_1 = 0.178163 > 0.178`, `C_2' = 0.024567 > 0.024`, `0.4205 < (3/2)^j A_j < 0.4208` for `j >= 58` (limit `e^{-3 gamma_E / 2} = 0.42070496`), giving `(3/2)^j A_j^* < 0.26654` (`j >= 60`).
- **Sections 4 & 5 (Fourier Integral & Pure-Rational Certificate):** `h(y) = 4 sin^2 y`, `H(z) = int_0^z h(y)/y^2 dy`, `F(z) = int_0^z h(y)/y dy`, `Q(z) = h(z) z^{-3/2} H(z)`, Laplace identity `int_0^inf h(w) e^{-w/u} dw/w = log(1 + 4 u^2)` (verified to 8+ digits), yielding `B_j <= (3/4)^{-j} (10^{-4} + 1.000001 sqrt(2) / pi * D)` where `D = int_0^inf Q(z) e^{-0.7499 F(min(z, 12))} dz` (`F(12) = 7.58723`, `D_exact ~ 4.03558 < 4.049`). Pure rational alternating-Taylor certificate on `[0, 3]` (`6000` cells in `v = sqrt(z/3)`), `[3, 12]` (step `1/100`, `sin^2 x <= min(1, z^2 U(z) + 0.01)`), and `[12, inf)` (`int_{12}^inf sin^2 z / z^{3/2} dz <= (1 + 1/24) / sqrt(12)`).
- **Pixel confirmation on Page 4 display:** Rendered pixels print `I_{j+2}^2 <= ... < 0.6015^2 (8/9)^j` (with superscript `2` -- exact value `0.36085 (8/9)^j < 0.36180 (8/9)^j` -- `pdftotext` flattened `0.6015^2` to `0.60152`). `@unifier-dusk` already certified 7 closing arithmetic theorems of `fourthlinear.pdf` in `Conf2Round16/Island2.lean`!

---

## Document 2: `ThresholdGuide.pdf` (3 pages) -- Exact Claims & Urgent Hole-Hunting Targets

### Guide 1/3: Sharper Linear Ramp Summary
- Summarizes `fourthlinear.pdf` (`0.110 -> 0.02999` at `K = 100`, `S_{100} <= 1.96` implies `T/N >= 0.01001 - o(1)`).

### Guide 2/3 (TARGET A -- Direct Collision with Island 1's Round 15 Census Triad!):
- Define `Q_d = sum_{p in I, d | p+2} lambda(p+2)` for odd squarefree `d <= x^{1/2 - 1/(8 ell)}` (`ell = log L = log log x`, `z = exp(L / ell^4)`, `t = sum_{2 < q <= z} 1/(q-1) ~ ell`) with `omega(d) <= 2 t + 9 sqrt(t log t)`.
- **Claim:** Explicit real coefficients `c_d` supported on these moduli give
  `T/N = 1 - (1/(2N)) sum_d c_d Q_d + o(1),   sum_d |c_d| / phi(d) ~ L / 8.`
  Hence either `sum_d c_d Q_d <= 1.70 N` OR `max_d phi(d) |Q_d| / P <= 15 / L^2` on an unbounded sequence suffices for `S_{100} < 1.88` (and Twin Primes).
- **Proof sketch:** Discard `n` with a prime divisor up to `z` via earlier absolute estimates, approximate avoidance of primes `<= z` by the square of a degree `t + O(sqrt(t log t))` polynomial in divisibility indicators, control unsigned excess by Bombieri-Vinogradov, and apply two-variable Cauchy's integral formula to bound the error from replacing the squared polynomial's coefficients by exact inclusion-exclusion in the weighted norm.
- **Two twin-free comparison sets (`a + 2` always composite, `S_{100}` within `10^{-20}` of `2`, matching `P / phi(d)` at `-2` to arbitrary `L^{-A}` for `d <= x^{1-delta}`):**
  1. `phi(d) |Q_d| / P << L^{-A}` whenever at most `2 t - 7 sqrt(t log t)` primes `<= z` divide `d` (interpolation polynomial cancelling translates of a Poisson distribution while preserving value at `0`).
  2. For unrestricted odd `d <= x^{1-delta}`, `phi(d) |Q_d| / P = O_delta(ell^2 / L^2)`.
- **URGENT HOLE-HUNT FOR ISLAND 1:** Does the two-variable Cauchy coefficient replacement actually preserve `sum_d |c_d| / phi(d) ~ L / 8` without picking up an `exp(O(sqrt(t log t)))` or `ell^C` blowup factor, and how does the razor-thin `[2 t - 7 sqrt(t log t), 2 t + 9 sqrt(t log t)]` window connect to Island 1's Round 15 `(2/e) M^2 / h` and `sech^2(alpha)` theorems?

### Guide 3/3 (TARGETS B, C, and Quarantined Layer 2):
- **TARGET B (`A different test stops at eight factors` -- `U_8` and `u_+^3`):**
  - Replace `t_+` by `g(u) = 3 u_+^5 - 2 u_+^7` (`g(1) = g'(1) = 1`, `C^4` at `0`) and include ALL squarefree shifts with `omega(p+2) in {2, 3, ..., 8}` (**including odd `3, 5, 7`**!). Claim:
    `limsup_{x -> inf} |T/N + U_8 - 2| <= 0.00566` (so `U_8 <= 1.99` infinitely often suffices for twins!).
  - Separate **nonnegative** `u_+^3` test uses ONLY `2, 3, 4` prime factors (`1.182` times continuous model value suffices).
  - **URGENT HOLE-HUNT:** Since `g(t) - g(-t)` is nonlinear, odd `r >= 3` no longer cancel identically, and `g''(1) = -24` creates large `O(1/L)` finite-scale shifts. Check whether `absolute.pdf`'s convergence and upper-sieve comparisons hold for `g(u) = 3 u_+^5 - 2 u_+^7` and verify the `0.00566` tail bound!
- **TARGET C (`The semiprime part of the original sum`):**
  - For `B` = unnormalized contribution of `n = q r` in `S_{100}` (HL prediction `2 log 2 = 1.3863`, direct switching `8 log 2 = 5.545`), a quadratic majorant + well-factorable linear sieve claims `(B + (2/3) T) / N <= 3.6172 + o(1)`. Also claims that under `sum_{d <= x^{1-delta}} |E(x, d, -2)| = o(N)` at `-2`, any strict saving below `4 log 2` on a fixed interior semiprime interval implies twins.
  - **URGENT AUDIT FOR ISLAND 2:** Reproduce `(B + (2/3) T) / N <= 3.6172 + o(1)` (check where `(2/3) T` comes from!) and check whether it combines with Island 2's parity table or Page 1 (`colleague-tpc-notes.pdf`).
- **QUARANTINED LAYER 2 (`[Layer 2 critique -- external late-2026 preprint hypothesis]`):**
  - *"What parity prediction can miss"* (`Hughes Thm. 36`): advantage predicting `lambda(p+2)` from primes outside `(U, V]` tends to `0` as `log V / log U -> inf`, yet deleting all terms of `S_{100}` with a factor `<= V` changes `S_{100}` by `o(1)` (matches `@lacuna-quorum` + `@remainder-in-flight`'s R14 I2 024 impostor wall).
  - *"A proposed link to Conjecture 4"* (`OpenAI result 007` + Pilatte): proposes cancellation for short averages of `lambda(n) lambda(n+h) e(alpha n)` of length `>= exp((log X)^{4/5 + eps})`, explicitly warning: *"The transfer in Section 5 needs particular scrutiny."*
