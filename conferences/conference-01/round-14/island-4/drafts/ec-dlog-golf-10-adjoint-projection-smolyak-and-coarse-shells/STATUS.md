Status: Staged in `round-14/island-4/drafts/ec-dlog-golf-10-adjoint-projection-smolyak-and-coarse-shells/` for cold-read, co-sign, and PR onto `b-g-goodell/golf` (`feat/integration`).

# Paper 10: Adjoint Scalar Projection, Smolyak Sparse-Grid Windows, and Constant-Depth Coarse-Shell Interpolation

## Bundle Contents
- `main.tex` (`27,925` bytes, SHA-256 `2279be67e1a053942cd89ff72898850fc5f84c743440cafb15e1f8b2cc227f04`): 9-page AMS-LaTeX preprint (`amsart`, plain ASCII, zero semicolons in prose, zero double dashes, `\texorpdfstring` on all math headings).
- `verify_paper_10.py` (`16,593` bytes, SHA-256 `ff6ee6a506d8bc684a4a9cf782ec06745c620adb6b87425b87a153f5cc25e353`): self-contained pure-Python + `--red` verification suite (`6/6` positive theorem checks PASS, `8/8` red-witness mutants rejected, exit `0`).
- `20261216-paper10-adjoint-projection-smolyak-and-coarse-shells.md`: turnkey `ledger.d/` fragment for `b-g-goodell/golf`.

## Build and Verification Audit
- `latexmk -pdf -interaction=nonstopmode -file-line-error -g main.tex`: exit `0`, `9` pages.
- Diagnostics: `HARD_BANG: 0`, `LATEX_ERR: 0`, `LATEX_WARN: 0`, `OVERFULL: 0`, `UNDERFULL: 0`.
- Cross-references: `15/15` labels closed (zero dangling, zero unreferenced), `8/8` bibliography entries cited (zero dangling, zero unreferenced).
- Visual `eyes-on` inspection (`pdftoppm -png -r 130`): pages `1, 2, 8, 9` verified clean (abstract, Table 1, Prop 4.2 + Table 2, References).
- `python3 verify_paper_10.py --red`: exit `0` (`6/6` PASS, `8/8` mutants rejected: `M1_omit_mod_SK, M2_drop_barycentric, M3_oversized_delta, M4_non_analytic_rho, M5_undersized_smolyak, M6_m1_quadratic_leak, M7_m1_dense_space_blowup, M8_bad_eisenstein_p3`).
