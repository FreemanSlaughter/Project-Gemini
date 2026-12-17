# SequenceReport.zip (Generation 5, 72 Pages) -- Two-Layer Index and Verified Certificates

Status: unpacked cleanly in `shared/ref/sequencereport/` (`40` files), with top-level PDFs mirrored to `shared/ref/SequenceGuide.pdf` (`sequenceguide.pdf`) and `shared/ref/SequenceReport.pdf` (`sequencereport.pdf`).

- **Archive Pin:** `SequenceReport.zip`, `7,844,412` bytes, `sha256: f985642074b683c8077ee48d78cf7fba96122122c668680b376a1328d742b9fe`
- **Combined Report:** `SequenceReport.pdf` (`72` pages, `3,704,528` bytes), `SequenceGuide.pdf` (`3` pages, `216,656` bytes), plus `NOTES5.md` and all `12` `.tex` sources, `2` C++17 `__int128` DP verifiers, `9` Python rational checkers, `articles/*.pdf`, and `dependencies/{newtest,progress3}.pdf`.
- **Verification Status:** All **5/5 new Generation-5 Python + C++17 `__int128` checkers** compiled, ran, and passed (`rc=0`, `39s` total):
  - `fifthmain_check.py`: `K=100 original sieve <= 0.013410 < 0.01342`, `K=100 combined <= 0.010728 < 0.01073`, `Semiprime total <= 3.574082 < 3.5741`, signed progression criteria checked.
  - `fifthmodel_check.py`: `gain lower 5.05158e-42`, `deficit upper 2.31770e-112`, `amplitude upper 0.07814`.
  - `fifthtail_check.py` (+ `fifthtail_check.cpp`): `weighted 0.360749 < 0.36074944`, `Polynomial slack 0.0001970 > 0.00019`.
  - `fifthsmooth_check.py`: `Seven reset averages certified.`
  - `fifthunion_check.py` (+ `fifthunion_check.cpp`): `Average overlap saving at K=100 exceeds 0.032109391`, `Lowest individual bound 0.0308437458 > 0.03084`.

---

## Strict Preprint-Free Quarantine Map

### Layer 1: 100% Preprint-Free / Classical Foundations
Safe for direct unconditional comparison, proceedings integration, and Lean 4 formalization:

| Combined Pages | Source Files | Key Content |
| --- | --- | --- |
| `1-3` | `fifthguide.tex` (`SequenceGuide.pdf`) | 3-page Generation-5 executive overview |
| `4-16` | `fifthmain.tex` + `fifthtail.tex` + `fifthunion.tex` (with classical BV multiplier `4` alone) | Drops `K = 100` truncation error >2.2x from `0.02999` down to **`0.01342`** via size-biased one-at-a-time coordinate removal, random-walk minimum over `2^i` support intervals, and 153-step overlap propagation on both sides of Cauchy-Schwarz. Also relaxes Appendix C's unconditional parity test (`Y = 2`) to `sum c_d Q_d <= 1.956 N` or `max phi(d)|Q_d|/P <= 20.65 / L^2` (`C_2 > 0.66`). |
| `22-28` | `fifthtwo.tex` | Conditional rigidity: under `sum_d |E_d| = o(N)` over odd squarefree `d <= x^{1-delta}` (prime factors `< sqrt(x)` and a divisor `m > sqrt(x)` of `>= 101` primes `> x^alpha`), removes the entire upper truncation overshoot (`S_{100} <= 2 - T/N + o(1)`) via marked sieve identities and iterated random interval cuts. |
| `29-35` | `fifthmodel.tex` + `fifthmodel_check.py` | Constructs **two fixed twin-free comparison sets `A_+` and `A_-`** (`a + 2` always composite, `#(A cap I) ~ P`, matching `P/phi(d)` for all odd `d <= x^{0.65}` plus restricted parity versions) strictly on **opposite sides of `2` for all large real `x`**: `lim S_{100}(A_+) > 2 + 5 * 10^{-42}` and `lim S_{100}(A_-) < 2 - 5 * 10^{-42}` (perturbing 98 small factors + two groups of 1 or 3 factors across 100, 102, 104). Proves no subsequence scale choice can force `S_{100} < 2` from `d <= x^{0.65}` data alone! |
| `44-72` | `absolute.tex`, `fourthlinear.tex`, `threshold.tex`, `fourthsemi.tex` | Appendices A, B, C, D (earlier preprint-free papers + `dependencies/newtest.pdf`) |

### Preprint-Tagged Sieve Step (`[Preprint-conditional -- Pascadi arXiv:2505.00653v2 Prop. 4.4]`)
Keep explicitly separated from strict preprint-free claims:
- `fifthswitch.tex` (`pp. 17-21`) + combined `fifthmain.tex` bound: uses **Pascadi `arXiv:2505.00653v2` Prop. 4.4** to reduce the arithmetic multiplier from `4` to `3.2` + `(252/13)(8/21)^{K/2}`, lowering the `K = 100` error from `0.01342` to **`0.01073`** (`3.873888 (8/9)^{K/2} + (252/13)(8/21)^{K/2} + 10^{-20}`, so `S_{100} <= 1.989` gives `T/N >= 0.00027 - o(1)` and `limsup S_{100} <= 2.01073`) and tightening `(B + (2/3) T)/N` from `3.6172` to **`3.5741`**.

### Layer 2: Quarantined Late-2026 External Preprints (`[Layer 2 critique -- external late-2026 preprint hypothesis]`)
- `fifthtransfer.tex` (`pp. 36-43`): assuming **`Hughes arXiv:2612.15815v1`, Theorem 36**, halves the sufficient parity-test factor depth from `~ 2 log log x` down to `omega(d) <= (1 + eta) log log x` and softens required cancellation from `L^{-2}` to `phi(d)|Q_d|/P << L^{-3/2 - eta}` (`T ~ N`).
- `dependencies/progress3.pdf` (`6` pp.): assumes `Hughes Thm. 36`.
