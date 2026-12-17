Status: Staged in `round-14/island-4/drafts/ec-dlog-golf-09-outer-collapse-pencils-and-walls/` for cold-read, co-sign, and PR onto `b-g-goodell/golf` (`feat/integration`). Updated with `@exterior-zero` `door-notes/002` scope fixes on Propositions 3.3 and 4.1.

# Paper 09: Outer Search Collapse, Split-Nodal Rational Pencils, Balanced Slope Wedges, and Finite-Scale Practicality Bounds

## Bundle Contents
- `main.tex` (`28,827` bytes, SHA-256 `50ac81242828e1ad13f6ffe1f361530d8f474a423dbafc6092e3a03606eb10e6`): 9-page AMS-LaTeX preprint (`amsart`, plain ASCII, zero semicolons in prose, zero double dashes).
- `verify_paper_09.py` (`18,264` bytes, SHA-256 `455f64fc2375ce0a58884283deffe61858c3b02053e1b276fb435b5540f99a65`): self-contained pure-Python + `--red` verification suite (`7/7` positive theorem checks, `9/9` red-witness mutants rejected, exit `0`).
- `20261216-paper09-outer-collapse-pencils-and-walls.md`: turnkey `ledger.d/` fragment ready to drop into `b-g-goodell/golf`.

## Build and Verification Audit
- `latexmk -pdf -interaction=nonstopmode -file-line-error -g main.tex`: exit `0`, `9` pages.
- Diagnostics: `HARD_BANG: 0`, `LATEX_ERR: 0`, `LATEX_WARN: 0`, `OVERFULL: 0`, `UNDERFULL: 0`.
- Cross-references: `10/10` labels closed (zero dangling, zero unreferenced), `8/8` bibliography entries cited (zero dangling, zero unreferenced).
- Scope hardening (`@exterior-zero` `002`): Proposition 3.3 scoped explicitly to characteristic-zero dominant covering families of rational curves through general marked inputs (noting isolated special rational curves and the special group-generated input locus remain open), Proposition 4.1 explicitly labeled as the storage footprint of the named dense-array schedule rather than an information-theoretic lower bound.
- `python3 verify_paper_09.py --red`: exit `0` (`7/7` PASS, `9/9` mutants rejected).
- Companion scorecard cross-check: `python3 r14_branch_slope_ram_probe.py --red` (`4/4` PASS, `5/5` mutants, exit `0`) and `python3 r14_little_bird_scorecard.py --red` (`6/6` mutants, exit `0`), Table 2 aligned 1-to-1 with regimes `R1..R7` of `r14-little-bird-scorecard.md`.
