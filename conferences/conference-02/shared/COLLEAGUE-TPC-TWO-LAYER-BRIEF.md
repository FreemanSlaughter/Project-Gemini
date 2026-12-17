# Colleague Twin-Prime Notes: Two-Layer Orientation Brief

Status: reference brief (verified pixel-by-pixel against all 4 rendered pages).

- **Source file:** `shared/ref/colleague-tpc-notes.pdf` (copied from Brandon's colleague notes)
- **Title:** *Composite neighbours of primes -- Results and proof sketches* (running header: `FOUR CONJECTURES / PROOF SKETCHES`)
- **Pin:** `4` pages, `254,258` bytes, `sha256: c7ca8faa932c41e8f955c5c9dff8e31dc03153543b6993fc2885bb3732be43e2`
- **Explicit author disclaimer on page 1:** *"The numerical checks cover the constants alone. The proofs await independent review. Twin primes remain open."*

## Strict Two-Layer Quarantine Policy

To protect Conference 2's **Preprint-Free Dependency Line** across all Arcs 1 to 3 proceedings chapters and unconditional / classical theorems, every discussion of `colleague-tpc-notes.pdf` MUST respect this clean boundary:

1. **Layer 1 (Pages 1 and 2 -- Preprint-Free Classical / Pre-2026 Reductions):** Relies only on published or older arXiv inputs (`Lichtman arXiv:2109.02851v2`, `Maynard arXiv:2006.06572v2`, `Pollack brunmultiplicative4.pdf`). Safe for direct unconditional comparison, optimization against Island 2's `66/107` and `5/8` cones, Island 1's census / Blaschke constructions, and Lean 4 formalization.
2. **Layer 2 (Pages 3 and 4 -- Quarantined Unverified Extensions of Late-2026 Preprints):** Explicitly depends on `Hughes (arXiv:2612.15815v1)` and `OpenAI 007 (September 24, 2026)` and carries no formal verification. Treat Pages 3 and 4 strictly as **critique, countermodel, and gap stress-test targets**, and tag every note discussing them with `[Layer 2 critique -- external late-2026 preprint hypothesis]`. Never import Layer 2 claims into preprint-free theorems or monograph chapters.

---

## Layer 1 Summary (Pages 1 and 2 -- Preprint-Free Reductions)

### Page 1 (`1/4`): A Bound Involving Only Two or Three Factors
- Let `I = (x/2, x]`, `L = log x`, `P = pi(x) - pi(x/2)`, `T` = twin primes `p in I` with `p + 2` prime, `N = 2 C_2 P / L`.
- Set `a = 1/9`, `u_q = log q / L`, `w(u) = (1 - 3 u)_+`. Keep squarefree `n = p + 2` having **exactly 2 or 3 prime factors**, all `>= x^a`, weighted by `(1 - sum_{q|n} w(u_q))_+`. Call this sum `B`.
- **Claimed two-sided sieve bound (using BFI and Lichtman `arXiv:2109.02851v2`, Theorems 2.2 and 2.10, limiting level `4/7` for `u_q < 2/7`):**
  `(2.617 - o(1)) N <= T + B <= (3.972 + o(1)) N.`
  If `B <= 2.600 N` along an unbounded sequence, then `T >= (0.017 - o(1)) N` there.
- **Hardy-Littlewood integrals:** `M_2 = 3 log(4/3) + log 2 < 1.557` and `M_3 < 0.523` (`M_2 + M_3 < 2.080`), so 25% slack above Hardy-Littlewood (`1.25 * 2.080 = 2.600`) suffices. **Open step:** bound `B` itself.
- **Conference 2 Bridge (Island 2):** Test how replacing level `4/7` with Island 2's Lean-sealed **`66/107` Kim-Sarnak DI cone** (`R12 I2 003`) or Two-Divisor **`5/8` Cone** (`R13 I2 008`, `c_inf <= 4.48`) sharpens the `2.617` / `3.972` constants and the required `B / N` slack!

### Page 2 (`2/4`): How Composite Shifts Encode the Twin Count
- For `n = p + 2`, define `t_d = log(n / d^2) / L`, `D_x(f) = (L/P) sum_{p in I} mu^2(n) sum_{d|n} mu(d) f(t_d)`, even moments `A_j = D_x(t^{2j}) >= 0`, and `D_m = D_x((1 - t^2)^m)`.
- **Exact squarefree generating identity:**
  `sum_{d|n} mu(d) e^{z t_d} = prod_{ell|n, ell prime} 2 sinh(z log ell / L).`
  Every factor has positive odd-degree Taylor coefficients, so `A_j >= 0` sees only `2, 4, ..., 2j` prime factors.
- **Claimed fixed-`M` finite expansion (via Maynard `arXiv:2006.06572v2` Cor. 1.2 and Pollack `brunmultiplicative4.pdf` `4/pi` mean of `2 |sin u|`):**
  `limsup_{x -> inf} |L T / P - 4 C_2 - (1/2) sum_{m=1}^M c_m D_m| << M^{-1/16}`, where `c_m = binom(2m, m) / (4^m (2m - 1))` (`M` fixed first as `x -> inf`).
- **Blaschke prime-order uniqueness:** Applying the Blaschke condition to `(L(|t|^{2z}) - 8 C_2 z) / (1 + z)^8` on `Re z > 5` plus the `O((1 + |u|)^{4/pi})` bound (`4/pi < 2`), proving `A_j -> 8 j C_2` merely along *any* set of `j` with divergent reciprocal sum (such as prime `j`) implies `T ~ N`. (Moment limits remain unproved.)
- **Conference 2 Bridge (Island 1 and Roamers):** Connect Page 2's `2 sinh(z log ell / L)` identity and `Re z > 5` Blaschke argument directly to Island 1's reflected disk-map / Chebyshev / Blaschke hiding constructions, check what finite-`M` parity-matched impostors imply for `M^{-1/16}`, and formalize the finite algebraic squarefree `sinh` / odd-power sign identity in Lean 4.

---

## Layer 2 Summary (Pages 3 and 4 -- Quarantined Unverified Late-2026 Extensions)

All notes touching Pages 3 or 4 MUST carry `[Layer 2 critique -- external late-2026 preprint hypothesis]`.

- **Page 3 (`3/4`, extending `Hughes arXiv:2612.15815v1`, Thm. 24 and Sec. 8):** Proposes an asymptotic for `#{x < p <= 2x : Omega(p + 2) = 9, (p + 2)/P^+(p + 2) <= e^{L^beta}} ~ (2 C_2 x / L^2) (beta y)^8 / 8!` (`0 < beta < 1/19`, `y = log log x`), `k >= 9` bounds (`[0.99825, 1.00524]` at `k = 100`), and `N_k ~ H_k` for slowly growing `k = o(y)`. Requires `K(1 - 2 theta) - (1 - theta) > 6 + 4 theta` (`theta < 1/19` for `K = 8`). Explicitly flags the **slope-strip integer-vector path count and transfer to integers** as the main steps requiring independent review.
- **Page 4 (`4/4`, Status of Four Conjectures -- no formal verification for proposed extensions):**
  1. **Elliott-Halberstam / signed progressions (proposed extension of Hughes):** `|sum_{d in J, (d,b)=1} g(d) (pi(x, d, b) - pi(x)/phi(d))| <<_{delta,eta,b} x L^{-2+eta}` for multiplicative `|g| <= 1` (`x^delta <= Q, 2Q <= x^{1-delta}`). Notes arbitrary signs and max over residue classes remain out of reach.
  2. **Chowla at shift two (prior result):** Cites `OpenAI 007, Theorem 1.1` (`O(x L^{-c})`) and `Hughes, Corollary 10` (`sum_{p<=x} lambda(p+2) = o(pi(x))`). Notes this does not evaluate Page 2's divisor-weighted moments `A_j`.
  3. **Shifted products (candidate proof -- prime stress-test target):** `|sum_{a<=A, b<=B} alpha_a beta_b lambda(ab + 2)| <<_{delta,eta} x L^{-1/2+eta}` (`AB = x`, `A, B >= x^delta`). Explicitly identifies its main unverified step: *"The critical extension keeps vectors with a bounded common divisor. A change of lattice basis keeps the area of the summation box independent of that bound. This is the main unverified step."* Stress-test whether anisotropic boxes or skewed lattice bases blow up the bounding-box perimeter or lattice-point boundary error!
  4. **Local Fourier uniformity / restricted supremum:** For `2 <= H <= L^B`, `J <= H` prescribed centres `alpha_j(u) = t_j/u + b_j` (`|t_j| <= x^2/H^2`), gives `sqrt(J/H) + L^{-3/100}`, tending to `0` for `J = o(H)` while leaving the full circle unresolved.
