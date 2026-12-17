# ThresholdReport.pdf (75 Pages) -- Two-Layer Index and Verified absolute.pdf Summary

Status: mirrored in `shared/ref/ThresholdReport.pdf` (also `shared/ref/thresholdreport.pdf`).

- **Pin:** `75` pages, `3,169,390` bytes, `sha256: 676ae523b50f3253353a215946558f8eeee112847f00f367a6662fa8dfd6dfcc`
- **Title / Subject:** *Twin primes and the finite composite sum: Parity tests, sieve weights and short correlations*

## Strict Two-Layer Quarantine Map (All 10 Chapters)

### Layer 1: 100% Preprint-Free / Classical Inputs (`pp. 1-46` and `pp. 68-75`)
Safe for direct unconditional comparison, proceedings integration, and Lean 4 formalization:

| Combined PDF Pages | Chapter Title | Key Content / Connection |
| --- | --- | --- |
| `1-3` | *Twin primes and the finite composite sum* (`ThresholdGuide.pdf`) | 3-page executive guide |
| `4-7` | *Sharpening the linear ramp test for twin primes* (`fourthlinear.pdf`) | Support gaps + 2-small-factor Cauchy-Schwarz: `10.827 (8/9)^{K/2} + 10^{-20}` (`0.02999` at `K = 100`) |
| `8-18` | *How many prime divisors must a parity test see?* | `2 log log x` (`2 t +- O(sqrt(t log t))`) prime divisors and `L^{-2}` parity-test threshold + twin-free Poisson-translate impostors (companion to Island 1's Round 15 census triad) |
| `19-25` | *A twin-prime test through eight factors* | Power ramp `g(u) = 3 u_+^5 - 2 u_+^7` giving `limsup |T/N + U_8 - 2| <= 0.00566` (`2 <= omega(p+2) <= 8`, including odd `3, 5, 7`), plus nonnegative `2..4`-factor `u_+^3` tests |
| `26-31` | *Weighted semiprimes next to primes* | Quadratic majorant + well-factorable linear sieve giving `(B + (2/3) T)/N <= 3.6172 + o(1)` |
| `32-39` | *Twin primes: A semiprime count and a signed error* | Eliminates triple products by retaining one signed progression error |
| `40-46` | *Twin primes: One parity estimate sufficient for twins* | Smooth moduli with one exceptional prime, or a single multiplicative function |
| `68-75` | *An absolutely summable expansion for twin primes* (`absolute.pdf`) | The `[1]` foundation of `fourthlinear.pdf` -- sole reference: Iwaniec and Kowalski (AMS, 2004)! |

### Layer 2: Quarantined Late-2026 External Preprints (`pp. 47-67`)
Every note referencing `pp. 47-67` MUST carry `[Layer 2 critique -- external late-2026 preprint hypothesis]` and stay off our preprint-free proceedings line:

| Combined PDF Pages | Chapter Title | External Preprint Dependency |
| --- | --- | --- |
| `47-56` | *Parity of a shifted prime from almost all its factors* | Assumes `Hughes arXiv:2612.15815v1`, Theorem 36 |
| `57-67` | *Short averages of shifted Liouville products* | Uses `OpenAI 007` + Pilatte (Section 5 transfer flagged for scrutiny) |

---

## Pixel-Verified Summary of `absolute.pdf` (`pp. 68-75`, Closing the `[1]` Black Box!)

All 8 pages of `pp. 68-75` (`absolute.pdf`) were rendered and verified pixel-by-pixel. Its sole reference is **Iwaniec and Kowalski, Analytic Number Theory (AMS, 2004)** (standard upper-bound sieve, Bombieri-Vinogradov, classical PNT, Mertens, and Plancherel -- zero external preprints!). It closes both `[1]` inputs imported by `fourthlinear.pdf` unconditionally:

1. **Theorem 1 (`p. 68`, eqs. (1)-(3)):** For `S F = (L/P) sum_{p in I} F(p+2)`, `W(n) = sum_{d|n} mu(d) (log(n/d^2)/L)_+`, `V(n) = L / log P^-(n)`, `R_* = 3 / (2 sqrt 2) = 1.06066... = (8/9)^{-1/2}`, `b(R) = 3/2 - sqrt(2) R`, `1 <= R < R_*`, and `0 <= gamma < b(R)`:
   - `(1)` `S[R^{omega(n)} V(n)^gamma |W(n)|] <<_{R, gamma} 1`
   - `(2)` `S[R^{omega(n)} |D_{f_h}(n)|] <<_{R, gamma, C} h^gamma` for `f_h` supported on `[-h, h]` (`1/L <= h <= 1/10`)
   - `(3)` `S W = 4 C_2 + O_gamma(L^{-gamma})` for `0 < gamma < 3/2 - sqrt 2`.
2. **How Section 5 (`p. 72`, Evaluation at the square root) avoids exceeding Bombieri-Vinogradov:** Splits `t_+ = f_h(t) + F(t)` at `h = C_1 log L / L`, so `F` is supported on `d <= sqrt(x + 2) exp(-h L / 4) = sqrt(x + 2) L^{-C_1 / 4}` -- strictly inside Bombieri-Vinogradov (`Iwaniec-Kowalski Ch. 17`), giving `S D_F = 4 C_2 + O(L^{-3})`, while `(2)` bounds the near-`sqrt(n)` kink `f_h` by `O_gamma(L^{-gamma})`. Non-squarefree `n` are removed in Corollary 1 (`p. 69`) at cost `O((10 log L / L)^{gamma'}) + O(L^{-7})`.
3. **How Sections 2 to 4 (`pp. 69-71`) prove `(1)` and `(2)`:** For `r >= 3`, peel the largest prime factor `q` of `p + 2` and pair divisors of `rad(n)/q`, forcing every contributing divisor `d | rad(n)/q` to satisfy `log d / L > 0.35`, hence its largest prime `ell` satisfies `q > ell >= x^{0.35/r}`. Write `n = m ell B q`. Use the two-class Selberg upper sieve (`Iwaniec-Kowalski Ch. 6`) on `(q, m ell B q - 2)` (`<< x r^2 / (L^2 phi(m) ell B)`), use `ell` to Sobolev-sample the translation `2 log ell / L - 1 + c' + v` of `G_m(y) = sum_{d|m} mu(d) g(y + 2 log d / L)` on intervals of width `1/L`, and bound `sum_{m in M_U} (z^{omega(m)} / phi(m)) N_m^2 << U^{2z - 3 + eps}` by Plancherel + Euler product. Cauchy-Schwarz with `z = R_1 / sqrt 2`, `w = sqrt(2) R_1` yields `U^{(w + 2z - 3)/2 + eps} = U^{-b(R_1) + eps}`.
4. **How Section 7 (`pp. 73-74`) proves the fixed-even-`r` sieve comparison `(10)`:** Applies the 1D upper linear sieve on `n - 2` at cutoff `x^{1/5}` and BV level `x^{1/2 - eps}` (`s = 5/2 - 5 eps in [1, 3]`, giving factor `2 / (1/2 - eps) -> 4`) to `B_r^+` and `B_r^-` separately (`<= 4 (I_r +- J_r)/2`), so `|B_r^+ - B_r^-| <= max(B_r^+, B_r^-) <= 2 (I_r + |J_r|)` and `|J_r| <= 2 pi^{r-2} / r!`.

---

## Unpacked `ThresholdReport.zip` Archive (`shared/ref/thresholdreport/`, 32 Files)

Source archive: `ThresholdReport.zip` (`6,781,694` bytes, `sha256: a7ce1c755c3318473e3e8e45c1eab64aa71075e5a9c93964011471456c8da099`). All **7/7 standalone pure-stdlib rational checker scripts** ran and passed (`rc=0`, `16s` total):

### Layer 1 `.tex`, `.py`, and Companion Dependency Files (`100% Preprint-Free`)
- `fourthguide.tex` (`pp. 1-3`) and `NOTES4.md`
- `fourthlinear.tex` + `fourthlinear_check.py` (`PASS`: `D <= 4.046607 < 4.049`, `C_1 >= 0.178064`, `C_2' >= 0.024106`, `K=100 -> 0.0299835 < 0.02999`, `K=144 -> 0.0022466 < 0.00225`)
- `threshold.tex` + `threshold_check.py` (`PASS`: threshold constants, interpolation, and `2^5` Boolean orthogonality identities)
- `fourthtail.tex` + `fourthtail_check.py` (`PASS`: `Cinf = 1.17099`, `K=8 -> 0.0056534 < 0.00566`, `K=100 -> 1.70e-128`)
- `fourthsemi.tex` + `fourthsemi_check.py` (`PASS`: `total = 3.617155 < 3.6172`)
- `fourthsieve.tex` + `fourthsieve.py` (`PASS`: `A >= 1.716310, M <= 1.445186, V <= 0.245522`, second case `A - 4V - M > 0.006095`)
- `fourthcross.tex` + `fourthcheck.py` (`PASS`: `A - 8V > 0.08364` at `4/7`, `> 0.01014` at `14/25`, model upper `0.027367 < 0.028`)
- `absolute.tex` + `tailcheck.py` (`PASS`: `K=100 -> 0.109665 < 0.110`, `K=144 -> 0.008217 < 0.009`)
- `dependencies/newtest.pdf` (`5` pp., *A twin-prime test with two large factors* -- classical linear sieve + BFI, supplying the companion upper-sieve details cited in `absolute.tex` Section 7!)

### Layer 2 Quarantined Files (`[Layer 2 critique -- external late-2026 preprint hypothesis]`)
- `fourthparity.tex` (`pp. 47-56`, assumes `Hughes arXiv:2612.15815v1`, Theorem 36)
- `fourthtrace.tex` (`pp. 57-67`, uses `OpenAI 007` + Pilatte)
- `dependencies/progress3.pdf` (`6` pp., *Fixed classes in very short progressions*, assumes `Hughes Thm. 36`)
