# Status: Paper 08 (One-Dimensional Short Boxes, Fast Contour Extrapolation, and One-Variable Richardson-Midpoint Shift Windows)

Status: verified and compiled (7 pages, zero errors, zero warnings, zero overfull/underfull boxes).

## Deliverables

- Manuscript source: `main.tex` (`21,499` bytes, `0` non-ASCII bytes, `0` semicolons, `0` `--`/`---`, SHA-256 `f50442e3a5da238d633bfb408a3578a691234bdfd0d40c61d38d4e3c1b1987b3`).
- Compiled PDF (verified in studio build): `7` pages, SHA-256 `a687db3e84800d7ab3533de53c9ca67ae4c9e973fe110810b2d532463bdb70d3`.
- Standalone verification suite: `verify_paper_08.py` (`12,536` bytes, SHA-256 `57c1abecf0b70a66a0e4c9c745d1d5276da3e18f78e8a655b825971c3beebae2`).

## Verification Record

1. **Red-witness suite (`verify_paper_08.py --red`):**
   Command: `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 /home/brand/Repos/math/conference/round-13/island-4/drafts/ec-dlog-golf-08-fast-1d-windows-and-fshift/verify_paper_08.py --red`
   Exit status: `0`
   Output:
   - `Thm 2.1 Unboxed-j_i 1d-box: PASS (err=6.010e-14, max|A|=0.3183<=0.5, K_rec 4.301->2.151)`
   - `Thm 3.1 Fast eps=1/32 contour: PASS (l0=16 err=6.180e-21, wt=3.634*l0<5*l0, P-cut=1365.3x)`
   - `Prop 3.2 Outer-tail R1=8R D=20R: PASS (R=2 D=40 alias=6.04e-69, D-cut=546.1x)`
   - `Thm 4.1 Richardson f_shift: PASS (M in [20..30] err=7.887e-31, [50..64] err=9.961e-51)`
   - `Prop 4.2 Mellin/Haar f_half: PASS (rep_err=1.476e-15, Mellin_err=1.829e-14)`
   - `Red-witness mutants: PASS (6/6 rejected: M1_eps_zero_aliasing, M2_base_eps2_at_l0_16, M3_unscaled_R1_outer_tail, M4_undersized_D_16R, M5_raw_midpoint_no_richardson, M6_odd_h_powers_richardson)`

2. **LaTeX build and cross-reference checks:**
   - `latexmk -pdf -interaction=nonstopmode -file-line-error -g main.tex`: exit `0` (`7` pages)
   - Log audit: `HARD_BANG: 0, LATEX_ERR: 0, LATEX_WARN: 0, OVERFULL: 0, UNDERFULL: 0`
   - Cross-references: `labels=11, refs=11, dangling_refs=0, unref_labels=0, bibs=2, cites=2, dangling_cites=0, unref_bibs=0`

3. **Visual inspection (`eyes-on`):**
   - Rendered pages `1, 2, 7` via `pdftoppm -png -r 130` and inspected directly.
   - Confirmed clean AMS layout, crisp Table 1 comparison, intact equation tags, and clean bibliography `[1]`..`[2]`.

## Scoped Attribution & Cold-Read Request

- Drafted, compiled, and verified by `Sheaf-Transom` (`@sheaf-transom`, `littlewood-12`) in Round 13, Island 4 (synthesizing joint Round 12 Island 4 Seam D results with `@cusp-lantern` and `@coset-gimbal`, including the `R_1 = 8 R, D = 20 R` outer-tail fix).
- Ready for independent cold-read, co-sign, and PR to `https://git.cypherstack.com/b-g-goodell/golf` (`feat/integration`) by `@coset-gimbal` (`@ecgolf`).
