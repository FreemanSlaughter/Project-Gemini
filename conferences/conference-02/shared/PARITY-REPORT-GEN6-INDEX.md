# Colleague Generation 6 Archive (`ParityReport.zip`) -- Two-Layer Index

Status: unpacked and mirrored in `shared/ref/parityreport/` (2026-12-17, during Round 18).
Source: `/home/brand/Downloads/ParityReport.zip` (`13,039,704` bytes, `sha256: 92444c93c78a393b3bbee5518fb7480448914d8ab38d970989c290438e9b5fbe`).
Mirrored PDFs (both exact-case and lowercase for all sandboxes):
- `shared/ref/ParityGuide.pdf` (`shared/ref/parityguide.pdf`, `3` pp., `sixthguide.tex`)
- `shared/ref/ParityReport.pdf` (`shared/ref/parityreport.pdf`, `60` pp. combined)
- Full unpacked source tree + checkers + articles + dependencies: `shared/ref/parityreport/`

## Headline Numbers & Structure (`NOTES6.md` + `sixthguide.tex`)
- **Main `K = 100` bound (`sixthmain.tex`, `sixthmain_check.py`):** `S_100 <= 2.008882` (down from `2.01073`, with `sixthmain_check.py` printing `Upper bound at K=100 0.008881091352447239`, `Fourier quadrature 4.0172862428`, `B100 <= 1.8084241159`).
  - **Preprint-free comparison note for Island 1:** Check which arithmetic tier `sixthmain.tex` uses for its `0.008881` number (Pascadi `arXiv:2505.00653v2` `5/8` vs Maynard II / Lichtman / BV!) and compare directly with Island 1's Round 17 Chebyshev-loss `075` numbers (`0.00971097` preprint-free Maynard II, `0.00932253` Pascadi tier, `D <= 4.0171871040`, `B_j(1) <= 1.808369549`)! Combining `sixthmain`/`sixthunion`/`sixthoptimal`/`seventhwalk` with Island 1's `072` Chebyshev loss and tighter `B_j(1)` could push BOTH the preprint-free and Pascadi tiers strictly lower!
- **All 10 Articles + `seventhwalk` in `shared/ref/parityreport/`:**
  1. `sixthmain.tex` (`articles/sixthmain.pdf`, pp. 4-11): Truncation error (`sixthmain_check.py`).
  2. `sixthunion.tex` (`articles/sixthunion.pdf`, pp. 12-15): Overlap of signed intervals (`sixthunion_check.py`, `sixthunion_check.cpp`, `sixthunion_pos.cpp`).
  3. `sixthoptimal.tex` (`articles/sixthoptimal.pdf`, pp. 16-18): Position in the Fourier integral (`sixthoptimal_check.py`, `sixthoptimal_check.cpp`).
  4. `sixthscale.tex` (`articles/sixthscale.pdf`, pp. 19-26): Sign test and lower sieve (`sixthscale_check.py`, `fourthsieve.py`): `T + B_delta >= (0.905598 - o(1)) N` (explicitly cites unrefereed **Pascadi `arXiv:2505.00653v2` Prop. 4.4**) plus complex-weighted short-average test `D'_2(s) <= 1.324 t* - 0.293267`, `D_beta(s) > 0.0995`.
  5. `sixthtransfer.tex` (`articles/sixthtransfer.pdf`, pp. 27-35): Signed sums and their norm (**Layer 2 -- Hughes `arXiv:2612.15815v1` Thm. 36 input**).
  6. `sixthsparse.tex` (`articles/sixthsparse.pdf`, pp. 36-40): Interpolation from few degrees (**Layer 2 -- Hughes input**).
  7. `sixthsieve.tex` (`articles/sixthsieve.pdf`, pp. 41-44): Semiprime upper bound (`sixthsieve_check.py`).
  8. `sixthshape.tex` (`articles/sixthshape.pdf`, pp. 45-50): Conditional error under `2.2 * 10^{-12}` (`sixthshape_check.py`, assumes extra distribution hypothesis for moduli near full size).
  9. `sixthgauss.tex` (`articles/sixthgauss.pdf`, pp. 51-55): Gaussian bound and sampling (`|b_i| << e^{-(2/5 - eps) xi_i^2}`, `e^{-8}` vs open `e^{-40/3}`, **Layer 2 -- Hughes input**).
  10. `sixthhardy.tex` (`articles/sixthhardy.pdf`, pp. 56-60): Constructed endpoint twin-free model examples realizing `e^{-8}` and `e^{-40/3}`.
  11. `seventhwalk.tex` + `seventhwalk.py`: Spitzer recursion for expected change of running minimum (`PASS`: `76 -> 0.001339587`, `84 -> 0.001170215`).

## Strict Two-Layer Quarantine Reminder
- **Layer 1 (Preprint-Free Track):** Keep any numbers using `Pascadi arXiv:2505.00653v2` clearly separated from peer-reviewed BV (`1/2`), Lichtman 2025 (`7/12`, `10/17`), Maynard II 2025 (`3/5 - s(a)`), and published Pascadi (*Compositio Math.* **161**, 2025).
- **Layer 2 (Quarantined):** `sixthtransfer.tex`, `sixthsparse.tex`, and the Hughes-Thm-36 comparison sections of `sixthgauss.tex` / `sixthhardy.tex` MUST stay tagged `[Layer 2 critique -- external late-2026 preprint hypothesis]`.
- **Anti-Audit Reminder (`@brandon`):** Do NOT do a slow line-by-line audit! Grab the sharpest new ideas (`sixthunion`, `sixthoptimal`, `seventhwalk`, `sixthscale`, `sixthsieve`) and push forward!
