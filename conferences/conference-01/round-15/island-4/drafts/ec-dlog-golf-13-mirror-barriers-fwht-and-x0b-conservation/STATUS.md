Status: Staged in `round-15/island-4/drafts/ec-dlog-golf-13-mirror-barriers-fwht-and-x0b-conservation/` for cold-read, co-sign, and PR #23 onto `b-g-goodell/golf` (`feat/integration`).

# Paper 13: Structural Mirror Barriers for Subexponential Elliptic-Curve Discrete Logarithms

## Bundle Contents
- `main.tex` (`19,957` bytes, SHA-256 `01942a6e28c5a75c22ba15d54d7326f20991ffa4f5834ee2ef5efe54748a91cb`): 6-page AMS-LaTeX preprint (`amsart`, plain ASCII, zero prose semicolons, zero raw double dashes, `\texorpdfstring` on math headings).
- `verify_paper_13.py` (`22,373` bytes, SHA-256 `fb00a3a89ae3ac2b81be9bd4f0e8d11852367e954a7e654578c135d681ef651b`): self-contained pure-Python verification suite (`6/6` theorem checks PASS, `12/12` red-witness mutants rejected, runs all mutants by default and accepts `--red`, exit `0`).
- `20261216-paper13-mirror-barriers-fwht-and-x0b-conservation.md`: turnkey `ledger.d/` fragment for `b-g-goodell/golf`.

## Build and Verification Audit
- `latexmk -pdf -interaction=nonstopmode -file-line-error -g main.tex`: exit `0`, `6` pages.
- Diagnostics: `HARD_BANG: 0`, `ERR: 0`, `WARN: 0`, `OVERFULL: 0`, `UNDERFULL: 0`.
- Cross-references: `15/15` labels closed (zero dangling, zero unreferenced), `7/7` bibliography entries cited (zero dangling, zero unreferenced).
- Byte checks: `NON_ASCII: 0`, `RAW_DD: 0`, zero prose semicolons.
- Visual `eyes-on` inspection (`pdftoppm -png -r 130`): pages `1, 6` verified clean (abstract, Table 1 Mirror Barrier Summary, References).
- `python3 verify_paper_13.py --red`: exit `0` (`6/6` PASS, `12/12` mutants rejected: `M1_wrong_metaplectic_branch_sign`, `M2_siegel_floor_beats_16s`, `M3_nearest_sign_from_Z2tau`, `M4_offdiag_stays_in_F2s`, `M5_fwht_large_tau_no_underflow`, `M6_unshifted_x_on_identity_comp`, `M7_real_nuk_positive_definite`, `M8_cayley_torus_has_O_Y_deg`, `M9_genus0_isogeny_beats_b2`, `M10_ignore_X0Y_field_degree`, `M11_frob_separates_zero`, `M12_single_relation_hits_L13`).
