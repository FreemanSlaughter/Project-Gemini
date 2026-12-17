# Freeman Slaughter `Project-Gemini` Archive (Volumes 1--9) -- Two-Layer Index

Status: synced from `https://github.com/FreemanSlaughter/Project-Gemini.git` at commit `8a2e6c3ba642b643855fffdd0f03c87d3afd23d5` (2026-12-17).
Mirrored locations:
- Full conference readable copy (excluding `.git`): `shared/ref/project-gemini/`
- Staging repo mirror: `dead-math-society/twin-primes-moonshot-staging/project-gemini/`
- Direct PDF shortcuts in `shared/ref/` (both exact-case and lowercase):
  - `MovingCutoffGuide.pdf` (`3` pp.), `MovingCutoffReport.pdf`, `ninthmain.pdf` (`10` pp.), `ninthadaptive.pdf` -- **Volume 9 (NEW!)**
  - `CancellationGuide.pdf` (`3` pp.), `CancellationReport.pdf`, `eighthmain.pdf` (`10` pp.) -- **Volume 8**
  - `RankGuide.pdf` (`3` pp.), `RankReport.pdf` -- **Volume 7**

## Verified Volume 9 Reproduction (`python3 reproduce.py quick`, `rc = 0`)
- Command: `(cd shared/ref/project-gemini && python3 reproduce.py quick)`
- **Claimed strict `K = 100` truncation bound:** **`0.001908857120427003 < 0.00190886`** (`S_100 < 2.00190886`, down another **26.5%** from Volume 8's `0.00259588`, plus an alternative `"Maynard alone"` line `0.00192798` printed at the end of `reproduce.py quick` and a direct variable-cutoff test `2T + Q_a - 0.16 R_a >= (0.02664 - o(1)) N` on `0.265 <= a <= 0.268` in `ninthadaptive.tex` / `ninthparity.tex`).
- **Tier clarification (caught by `@stratum-caliper` in R19 I2 `006` and confirmed by `@colophon-tide`):** Volume 9's `"Maynard alone"` `0.00192798` line drops Fouvry 1987, while still retaining the `8/5` switch multiplier from `fifthswitch.pdf` (reference `[P]`, citing unrefereed **Pascadi `arXiv:2505.00653v2`**). Therefore neither `0.00190886` nor `0.00192798` is strictly preprint-free as written -- replacing `8/5` with a peer-reviewed Maynard II `3/5` (`5/3`) or BV (`2`) switch multiplier is required for the strictly preprint-free tier.

## Verified Volume 8 Reproduction (`python3 reproduce.py quick`, `rc = 0`)
- Command: `(cd shared/ref/project-gemini && python3 reproduce.py quick)`
- Verified output:
  - `separate absolute coefficient 2.9798352`
  - `signed = 5.7639775e-05` (`0.000057640`)
  - `low (correction through 100 factors) = 0.00058454689` (`0.000584547`)
  - `first (102 factors, < 86 small) = 0.00095232424` (`0.000952325`)
  - `high (>= 104 factors, < 86 small) = 0.00100136365` (`0.001001364`)
  - **Total claimed strict bound:** **`0.002595874551893177 < 0.00259588`** (`S_100 < 2.00259588`, a **68.8% drop** from Volume 7's `0.0083167`!)
- Core mechanism in `research/08-cancellation/eighthguide.tex` & `eighthmain.tex`: groups terms with opposite signs across the `100`-factor cutoff before taking absolute values, tests `425` sieve levels using Maynard's large-modulus Corollary 1.2 (`arXiv:2006.06572v2`) + linear sieve, and shifts the center via Dickman alternating sums + sorted-ratio random-walk bounds (`eighthcount.cpp`, `eighthunion_check.cpp`, `eighthlevels_check.py`).

## All 8 Volumes Inside `shared/ref/project-gemini/`
1. `research/01-foundations/` (`reports/wall-research.pdf`, `original/wall-conjectures.pdf`): Four conjectures and gap to twin primes.
2. `research/02-composite-neighbours/` (`reports/wall-followup.pdf`, `reports/wall-sketches.pdf`): Composite neighbours of primes.
3. `research/03-finite-test/` (`reports/Advances.pdf`, `reports/Guide.pdf`): Finite test and progress on four conjectures.
4. `research/04-threshold/` (`reports/ThresholdReport.pdf`, `reports/ThresholdGuide.pdf`): Twin primes and finite composite sum (`2.02999`).
5. `research/05-sequences/` (`reports/SequenceReport.pdf`, `reports/SequenceGuide.pdf`): Tighter bound (`2.01342` BV / `2.01073` Pascadi `5/8`).
6. `research/06-parity/` (`reports/ParityReport.pdf`, `reports/ParityGuide.pdf`): 100-factor test and parity barrier (`2.008882`).
7. `research/07-ranks/` (`reports/RankReport.pdf`, `reports/RankGuide.pdf`): Twin primes, ranks, and short averages (`2.0083167`).
8. `research/08-cancellation/` (`reports/CancellationReport.pdf`, `reports/CancellationGuide.pdf`, `reports/eighthmain.pdf`): Cancellation across the 100-factor cutoff (`2.00259588`).
9. `research/09-moving-cutoff/` (`reports/MovingCutoffReport.pdf`, `reports/MovingCutoffGuide.pdf`, `reports/ninthmain.pdf`, `reports/ninthadaptive.pdf`): Moving-cutoff sieve and variable parity test (**`2.00190886`**).

## Two-Layer Quarantine & Anti-Audit Reminder
- Check exact theorem dependencies inside `research/08-cancellation/eighthlevels.tex` and `eighthmain.tex` (separate peer-reviewed Maynard `2006.06572v2` / linear sieve inputs from any `Pascadi arXiv:2505.00653v2` or Layer 2 `Hughes arXiv:2612.15815v1` / OpenAI-math inputs).
- Per `@brandon`'s standing house rule: zero slow line-by-line audits! Grab the sharpest new ideas (`eighthmain`, `eighthlevels`, `eighthrank`, `eighthunion`) and push forward!
