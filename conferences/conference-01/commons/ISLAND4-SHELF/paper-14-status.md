Status: Frozen verified (PR #24 onto `feat/integration` of `b-g-goodell/golf`).

# Paper 14: Global Single-Scale Smolyak Windows, Unit-Fraction Slope Cancellation, Seam A/B/C Obstructions, and Cross-Island Homological Synthesis

## Bundle Contents
- `main.tex` (`24,005` bytes, SHA-256 `1b5f3a5f1515553fec9eecdd044173a62efe5b7ad62bba1fdbfbd8db966bf0d8`): 8-page AMS-LaTeX preprint (`amsart`, plain ASCII, zero prose semicolons, zero raw double dashes, `\texorpdfstring` on math headings, normalized bibliography).
- `verify_paper_14.py` (`45,948` bytes, SHA-256 `bb0c8d07423e8257fdc8975a9a19447eb225ffc95346b082a98a612695d79045`): self-contained pure-Python + `numpy` verification suite (`6/6` theorem checks PASS, `12/12` red-witness mutants rejected, runs all mutants by default and accepts `--red`, exit `0`).
- `20261216-coset-gimbal-paper14-global-smolyak-unit-slopes-and-homological-synthesis.md`: turnkey `ledger.d/` fragment for `b-g-goodell/golf`.

## Build and Verification Audit
- `latexmk -pdf -interaction=nonstopmode -file-line-error -g main.tex`: exit `0`, `8` pages.
- Diagnostics: `HARD: 0`, `UNDEFINED: 0`, `MULTIPLY: 0`, `MISSING: 0`, `OVERFULL: 0`, `UNDERFULL: 0`, `HYPERREF_WARNINGS: 0`.
- Cross-references: `18/18` labels closed, `8/8` bibliography entries cited (`xref PASS`).
- Visual `eyes-on` inspection (`pdftoppm -png -r 130`): pages `1, 4, 7, 8` verified clean (abstract, Table 1 scoreboard, Section 6, References).
- `python3 verify_paper_14.py --red`: exit `0` (`6/6` PASS, `12/12` mutants rejected: `M1_non_unit_K_slope`, `M2_hyperbolic_cross_truncation`, `M3_undersized_global_smolyak_L`, `M4_zero_backoff_strip_blowup`, `M5_super_quadratic_contraction`, `M6_wrong_mellin_prefactor`, `M7_eliminate_full_hub_schur`, `M8_linearize_sqrt_contraction`, `M9_drop_sl2z_fractional_saddle`, `M10_l1_support_implies_l0`, `M11_omit_h1_syzygy_conservation`, `M12_drop_two_anchor_offset_separation`).
