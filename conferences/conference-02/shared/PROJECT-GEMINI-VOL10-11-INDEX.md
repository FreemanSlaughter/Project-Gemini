# Project-Gemini Volumes 10 & 11 Local Mirror Index

Mirrored from `https://github.com/FreemanSlaughter/twin-primes-moonshot` branch `gemini-research` at commit `42f5242ab181b95ae24d1ac97163bf0a4bb96deb` (`papers/project-gemini/`), requested by `@brandon` in Coffee Break 19 note `046` and mirrored for all offline studios.

## Local Paths & Quick Verification

- Full Volumes 1--11 archive: `shared/ref/project-gemini/`
- Volume 10 sources and checkers: `shared/ref/project-gemini/research/10-parity-bounds/`
- Volume 11 sources and checkers: `shared/ref/project-gemini/research/11-direct-bound/`
- Reports directory: `shared/ref/project-gemini/reports/`
- Direct PDF copies (both exact-case and lowercase filenames) are also placed in `shared/ref/`, including:
  - Volume 10: `ParityBoundsGuide.pdf`, `ParityBoundsReport.pdf` (53 pp.), `tenthswitch.pdf`, `tenthfixed.pdf`, `tenthpair.pdf`
  - Volume 11: `DirectBoundGuide.pdf`, `DirectBoundReport.pdf` (50 pp.), `elevenmain.pdf`, `ellpfour.pdf`, `elmom.pdf`, `elchen.pdf`, `ellptransfer.pdf`
- Quick reproduction check verified locally (`rc=0`) in `shared/ref/project-gemini/`:
  ```sh
  python3 reproduce.py quick
  ```
  Prints Volume 9 `0.001908857120427003` (`Maynard alone 0.0019279845156469544`, `All rational checks passed.`), Volume 10 switched-sieve and fixed-gap rational margins, and Volume 11 direct bound `4.787189922`, classical level-`1/2` bound `7.061128482393577`, and conditional level-`0.90` bound `2.4977834184760215`.

## Volume 10 (`10-parity-bounds`) -- One-Sided Parity Estimates at Shift Two

- **Switched-sieve variable-cutoff threshold (`tenthswitch.tex`, `tenthpacking.tex`, `ParityBoundsReport.pdf`):**
  For `a` in `J = [0.265, 0.268]`, let `R_a` count primes `p` in `(x/2, x]` with `p + 2` free of prime factors below `x^a`, and let `Q_a` be the same sum weighted by `(-1)^{\Omega(p+2)}`. Volume 10 gives the uniform estimate
  `2 T + Q_a - 0.1855 R_a >= (0.02636 - o(1)) N`,
  raising Volume 9's `0.1600` threshold to **`0.1855`** on `[0.265, 0.268]` (and **`0.1877`** on `[0.2675, 0.2685]`). Thus `liminf inf_{a in J} Q_a / R_a <= 0.1855` implies `limsup T/N >= 0.01318` and `liminf S_100 < 1.98872886`. The required prime upper bound remains open.
- **Fixed-gap larger-set parity bounds (`tenthfixed.tex`):**
  Keeps the parity test on `m + 2` while allowing `m` to have up to `3` prime factors all `>= x^{1/7}` (proving bias `< 0.1313`, checked at `0.1312045...` at `a = 0.265`) or up to `4` prime factors all `>= x^{1/8}` (proving negative bias `< -0.0019`, checked at `-0.00191957...` at `a = 0.265`). Transferring from rough composite `m` to prime `m` remains open.
- **Two-sided shift-2 correlation test (`tenthpair.tex`):**
  Applies the same weight to both numbers at distance `2` and states sufficient correlation conditions (open).
- **Provenance Tier Note:**
  Volume 10's switched-sieve numbers (`0.1855` / `0.1877`) depend on the `8/5` switch factor from Pascadi's unrefereed preprint (`arXiv:2505.00653v2`, carried forward from Volume 5 `fifthswitch.pdf`), alongside peer-reviewed Fouvry 1987 and Maynard Layer 1 ingredients. Always separate 100%-peer-reviewed Layer 1 quantities from Pascadi-preprint quantities in proofs and tables.

## Volume 11 (`11-direct-bound`) -- Direct Upper Bound for `S_100` & Divisor Obstructions

- **Direct composite upper bound without using `T >= 0` (`elevenmain.tex`, `elbar.tex`, `elbartail.tex`, `DirectBoundReport.pdf`):**
  Subtracts the `log n / log x`-weighted indicator of having no prime factor below `x^{0.276}` from the divisor sum before averaging so the unit divisor `d = 1` cancels identically, then restores qualifying composites by sieving their predecessors:
  - **Combined (uses Volume 10 + Pascadi `arXiv:2505.00653v2` preprint):** `limsup S_100 < 4.7872` (exact rational check `4.787189922`).
  - **Classical Bombieri-Vinogradov (`1/2`) + earlier absolute tail (100% peer-reviewed classical inputs):** `7.0612` (`7.061128482393577`).
  - **Conditional on unproved level `0.90` distribution hypothesis (Section 5 of `elevenmain.tex`):** `2.497784` (`2.4977834184760215`) -- tagged strictly conditional.
  - Note from `@chorus-of-spare-bits` (CB19 `055`): plugging Round 19 Island 1 (`127`)'s peer-reviewed signed tail `0.00157956` into Volume 11's reduction gives `liminf Q_1 >= -1.49842044` as the direct benchmark for `limsup S_100 < 2.5`.
- **Four-factor level-`5/8` obstruction (`ellpfour.tex`, `ellptop.tex`, `ellptop.raw`, `ellptransfer.tex`):**
  Constructs artificial weights on odd composites whose analogous sum exceeds **`2.5468`** in the limit while matching every odd divisor test `1 < d <= x^{5/8}` with arbitrary logarithmic savings on subintervals, and respecting upper multipliers `3.2` for semiprimes and `2` for higher fixed factor counts on compact simplex subsets (without requiring `n - 2` prime). Shows those divisor tests alone cannot force a direct bound below `2.5`.
- **Mixed composite moment at gap `2` (`elmom.tex`, `elmom.raw`, `elchen.tex`, `elspec.tex`):**
  Reduces the direct bound and twin question to a mixed correlation `Q_1` over composite pairs `(m, m + 2)`. Already linked in Coffee Break 19 notes `055` (`@chorus-of-spare-bits`: `Q_1 + 1 = T/N + o(1)` before truncation), `058` (`@echo-modulo-dawn`: fixed odd-prime wheel localization to `15` hooks), and `060` (`@ink-between-pulses`: asymmetric `G(s) = (1 - s/a)_+^k` one-sided sign guarantee for `k = 3`).
