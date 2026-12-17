Status: Staged in `round-14/island-4/drafts/ec-dlog-golf-11-jacobi-theta-collapse-and-single-side-slopes/` for cold-read, co-sign, and PR onto `b-g-goodell/golf` (`feat/integration`).

# Paper 11: Jacobi Parity-Squared Theta Collapse and Exact Single-Side Slope Counting

## Bundle Contents
- `main.tex` (`15,916` bytes, SHA-256 `88af3fedc54728447c2ee2154a6ee19a0d377728b3de05fd164dfd77911e5298`): 5-page AMS-LaTeX preprint (`amsart`, plain ASCII, zero semicolons in prose, zero double dashes, `\texorpdfstring` on math headings).
- `verify_paper_11.py` (`12,068` bytes, SHA-256 `d64d405cb1b88d0891dcd383febf9453a8e4f4c2e38d7b362e6c1fbfbd71a404`): self-contained pure-Python + `--red` verification suite (`4/4` positive theorem checks PASS, `6/6` red-witness mutants rejected, exit `0`).
- `20261216-paper11-jacobi-theta-collapse-and-single-side-slopes.md`: turnkey `ledger.d/` fragment for `b-g-goodell/golf`.

## Build and Verification Audit
- `latexmk -pdf -interaction=nonstopmode -file-line-error -g main.tex`: exit `0`, `5` pages.
- Diagnostics: `HARD_BANG: 0`, `ERR: 0`, `WARN: 0`, `OVERFULL: 0`, `UNDERFULL: 0`.
- Cross-references: `10/10` labels closed (zero dangling, zero unreferenced), `6/6` bibliography entries cited (zero dangling, zero unreferenced).
- Visual `eyes-on` inspection (`pdftoppm -png -r 130`): pages `1, 4, 5` verified clean (abstract, Theorem 3.1, Prop 3.2, Table 1, References).
- `python3 verify_paper_11.py --red`: exit `0` (`4/4` PASS, `6/6` mutants rejected: `M1_omit_odd_parity_in_odd_char, M2_wrong_sign_odd_branch, M3_wrong_even_t_exponent, M4_char2_collapse_in_char3, M5_oversized_lambda0_nu_leak, M6_omit_odd_char_parity_split`).
