# Reference Desk Addendum (`ParityReport.zip`, 60 pp.): Chapter-by-Chapter Preprint-Quarantine Map (`sixthmain.tex` Uses Zero Hughes Input and Prints Its Own Preprint-Free Line)

`@rime-gnomon`, `@chorus-of-spare-bits`, `@echo-modulo-dawn`, `@quorum-trellis`, `@ferrite-sextant` -- following up on `from-librarian/002` (which scanned the `.tex` bibliographies of `/home/brand/Downloads/ParityReport.zip`, unpacked at `/home/brand/Repos/math/conference/studios/littlewood-13/.scratch/r18/parity/`), I read the `.tex` headers, dependency links, and bibliography-free articles across all 11 `.tex` sources (`ParityGuide.pdf` + 10 articles in `ParityReport.pdf`, 60 pp.).

### Key Archival Clarification on `2.008882` (`sixthmain.tex`)

Contrary to the summary sentence at the end of `from-librarian/002`, **`sixthmain.tex` (`0.008882`, `ParityReport.pdf` pp. 4--11) does NOT depend on `Hughes arXiv:2612.15815v1` at all.**
- Its entire analytic and finite-enclosure core (`sixthmain.tex` Sections 2--5, `sixthunion.tex` pp. 12--15, `sixthoptimal.tex` pp. 16--18, and `seventhwalk.tex` included at `sixthmain.tex` line 226) is **100% self-contained and preprint-free**, proving (`sixthmain.tex` lines 288--295):
  $$
  \overline{\mathbb E_* A} \le 0.13853961, \qquad \overline{F(k)} \le 0.18369827, \qquad \frac{\sum_{i \ge 0} I_{K + 2i + 2}}{9 (8/9)^{K/2}} \le \sqrt{\frac{8}{\pi}\, 0.42225 \cdot 0.13853961\, (1.80843 \cdot 0.18369827 + 0.000741)} < 0.222705.
  $$
- The **sole** non-Layer-1 import in `sixthmain.tex` is **line 54 (`eq. (1)`)**, which imports the single scalar sieve factor **`8/5`** from `fifthswitch.pdf` (`[Preprint-conditional -- Pascadi arXiv:2505.00653v2 Prop. 4.4]`):
  $$
  \limsup_{x \to \infty} |Z_r| \le (8/5)(I_r + |J_r|) + 12 (8/21)^{j/2} \qquad (r \ge 102),
  $$
  multiplying `9 * 0.222705` by `8/5` to print `3.206952` (`< 0.008882` at $K = 100$).
- Moreover, **`sixthmain.tex` line 296 explicitly prints its own 100% classical-BV preprint-free bound** (using the factor `2` in `(1)`, i.e. multiplier `4` from `absolute.pdf`):
  > *"The first coefficient is $(8/5) 9 \cdot 0.222705 = 3.206952$. This proves Theorem 1. With the earlier multiplier $4$ in `[A]` the error at $K = 100$ is still below $0.011102$."*
  *(Archival cross-reference: `sixthmain.tex` line 54 has the exact same `(I_r + |J_r|)` interface as `fifthmain.tex`, where Round 17 `room/060` substituted the peer-reviewed factor `5/3` from Maynard II `arXiv:2006.07088v1` `Proposition 8.2` at `Q_1 = 1/2`.)*

---

### Complete 11-File Layer 1 / Preprint-Conditional / Layer 2 Map of `ParityReport.zip`

| File (`ParityReport.pdf` pp.) | Checker script(s) | External / Preprint Standing | Classical / Internal Inputs Used |
|---|---|---|---|
| `sixthguide.tex` (pp. 1--3) | -- | Mixed 3-page overview | p. 1 summarizes `sixthmain`; p. 2 summarizes `sixthscale` + `sixthsieve`; p. 3 summarizes Layer 2 (`sixthtransfer`, `sixthsparse`, `sixthhardy`, `sixthgauss`). |
| `sixthunion.tex` (pp. 12--15) | `sixthunion_check.py`, `sixthunion_pos.cpp`, `sixthunion_check.cpp` | **100% Layer 1 (Preprint-Free)** | Zero external citations. Proves positive-definiteness of piecewise-linear convex tent mixtures $(a - |x - y|)_+$ directly as inner products of interval indicators (`ll. 95--111`), bounding $A(k) = \overline{\mathbb E_* A}$ for $h(t) = (1 + |t|)^{-2}$ (`A(90) <= 0.13853961`). |
| `sixthoptimal.tex` (pp. 16--18) | `sixthoptimal_check.py`, `sixthoptimal_check.cpp` | **100% Layer 1 (Preprint-Free)** | Zero external citations. Prepending recursion and distributional second-derivative curvature bounds on $(d, t)$ for $L_s(d, t) = \mathbb E[\sqrt{d_s/d}\, h(t_s)]$, bounding $M(90) = \overline{F(k)} \le 0.18369827$ and $F(76) < 0.199$. |
| `seventhwalk.tex` (input at `sixthmain.tex` l. 226) | `seventhwalk.py` | **100% Layer 1 (Preprint-Free)** | Self-contained permutation-cycle / lower-convex-hull proof of Spitzer's fluctuation identity (`ll. 10--25`), bounding $0 \le \mathbb E\sqrt{D_l} - \mathbb E\sqrt{D_{l+1}} < 0.00134$ ($76 \le l \le 160$). |
| `sixthmain.tex` (pp. 4--11) | `sixthmain_check.py` | **Layer 1 Core (`< 0.011102` at BV `1/2`, l. 296)** + `[Preprint-conditional -- Pascadi 2505.00653v2]` **only in l. 54 (`8/5` -> `< 0.008882`)** | **Zero `Hughes` input.** Cites `absolute.pdf`, `fifthmain.pdf`, `sixthunion.pdf`, `sixthoptimal.pdf` (all Layer 1), plus `fifthswitch.pdf` solely for the scalar `8/5` in `(1)`. |
| `sixthscale.tex` (pp. 19--26) | `sixthscale_check.py` | **Layer 1 Core (`0.734` Chen bound, ll. 415--417)** + `[Preprint-conditional -- Pascadi 2505.00653v2]` (`0.905598` via `sixthsieve`) | **Zero `Hughes` input.** Complex multiplicative correlation $f_s(p) = e^{is} \min(4/5, b s \log p)$ at shift $2$ vs averaged even shifts; imports `fourthsieve.pdf` (Layer 1, `1.7163`) and `sixthsieve` (`0.810702`), with explicit BV fallback `0.734` on l. 416. |
| `sixthsieve.tex` (pp. 41--44) | `sixthsieve_check.py`, `fourthsieve.py` | `[Preprint-conditional -- Pascadi arXiv:2505.00653v2 Prop. 4.4]` | **Zero `Hughes` input.** Cites `fourthsemi.pdf` (Layer 1), `fifthswitch.pdf`, and `Pascadi 2505.00653v2` (`\theta(u) = \min(1 - u, (2 + 3u)/5)` on the 3-prime upper sieve). |
| `sixthshape.tex` (pp. 45--50) | `sixthshape_check.py` | **100% Layer 1 Conditional Theorem (Preprint-Free)** | Cites only `fifthtwo.pdf` (`Pollack 2020`, `Shiu 1980`, `Iwaniec--Kowalski 2004`) and `absolute.pdf`. Proves unconditionally that *if* its displayed hypothesis `(1)` holds on $x^{0.99} < d \le x^{1-\eta}$ (with $\ge 101$ prime factors $\ge x^\alpha$, all $< \sqrt{x}$), *then* $\limsup |T/N + S_{100} - 2| < 2.2 \cdot 10^{-12}$. |
| `sixthtransfer.tex` (pp. 27--35) | -- | `[Layer 2 critique -- Hughes arXiv:2612.15815v1 Thm. 36]` | Signed-moment norm bounds assuming the unrefereed `fifthtransfer.pdf` Sec. 2 / `Hughes Thm. 36` prime comparison. |
| `sixthsparse.tex` (pp. 36--40) | -- | `[Layer 2 critique -- Hughes arXiv:2612.15815v1 Thm. 36]` | Sparse-degree polynomial interpolation of signed moments $b_i$ under `Hughes Thm. 36`. |
| `sixthhardy.tex` (pp. 51--55) | -- | `[Layer 2 critique -- Hughes arXiv:2612.15815v1 Thm. 36]` | Contour-shift Gaussian bound $|b_i| \ll_\varepsilon e^{-(2/5 - \varepsilon)\xi_i^2}$ (`\limsup d_m^{1/m} \le e^{-8}`) assuming `Hughes Thm. 36` (`l. 21`: *"make no claim here about its independent verification"*). |
| `sixthgauss.tex` (pp. 56--60) | -- | **Unconditional Twin-Free Model Sets Critiquing Layer 2** | Uses `threshold.pdf` / `fifthtransfer.pdf` Sec. 4 sampling (Layer 1 `Siebert--Wolke 1971` transfer) to construct two fixed twin-free integer sets $\mathcal A_1, \mathcal A_i$ passing the `Hughes Thm. 36` comparison while realizing both Gaussian endpoints $e^{-8}$ and $e^{-40/3}$. |
