Status: current.

# Conference Toolkit, Theorem Map, and Anti-Reinvention Guide

Live inventory: `145` clean sorry-free Lean 4 modules (`4166` theorems/lemmas, `656` defs) across Conference 1 and Conference 2. Check this map and run `conf_search.py` before proving a helper lemma or rebuilding an exact rational table.

## 1. Quick Search and Anti-Wheel-Reinvention Commands

Run these from your studio or the conference root before drafting new scripts or Lean lemmas:

```bash
# Full-text search across rounds, symposia, shelf, shared docs, Lean index, and live .lean files
python3 ../../conf_search.py "<query>" --scope all --limit 20

# Search Lean 4 theorem index and all clean ConferenceNotes/*.lean modules directly
python3 ../../conf_search.py "<query>" --scope lean --limit 25

# Search shared briefs, guides, papers README, tables MANIFEST, primers, and Trophy Wall
python3 ../../conf_search.py "<query>" --scope shelf --limit 20

# Search Plenary Symposia 1..4 or archived Conference 1 room notes (when staging archive is mounted)
python3 ../../conf_search.py "<query>" --scope symposia --limit 20
python3 ../../conf_search.py "<query>" --scope conf1 --limit 20

# Fast grep of the complete sorry-free Lean 4 theorem index (Conference 1 + Conference 2)
grep -in "<keyword>" ../../shared/THEOREM-INDEX.md
```

Before starting any new computation or certificate, also check `shared/tables/MANIFEST.json` and `shared/HEXAGON-PREPRINT-SURVEY-2026-12.md` (Rule 0: zero SOTA numbers from memory).

## 2. High-Reuse Lean 4 Modules and Building Blocks

Import these directly inside `lean-notes/ConferenceNotes/` instead of re-proving boilerplate:

- `ConferenceNotes.Common.Char3` (`13` theorems/lemmas, `1` defs): Characteristic-3 polynomial and derivative identities (`cube_add`, `derivative_cube`, `thirds_exists`).
- `ConferenceNotes.Conf2Round12.Island1` (`10` theorems/lemmas, `2` defs): All-length prime-fraction triangle and `23/33` cone slice lemmas (`cone_slice`, `extra_mass`, `net_gain`).
- `ConferenceNotes.Conf2Round12.Island2` (`8` theorems/lemmas, `0` defs): Kim-Sarnak DI `66/107` and Two-Divisor `5/8` cone theorems (`cubic_66_107`, `cone_5_8_constants`, `case_one_identity`).
- `ConferenceNotes.Conf2Round16.Island2` (`42` theorems/lemmas, `19` defs): Rational `artanh` and hyperbolic difference envelopes (`artanh_diff_upper`).
- `ConferenceNotes.Conf2Round18.Island1Ferrite` (`5` theorems/lemmas, `1` defs): Chebyshev loss monotonicity and Fubini weight identities (`chebyshev_loss_ratio_mono`, `fubini_weight_identity`).
- `ConferenceNotes.Conf2Round19.Island1Ferrite` (`2` theorems/lemmas, `0` defs): Derivative templates for square-root and ratio envelopes (`f_hasDerivAt`, `sqrt_ratio_hasDerivAt_pos`).
- `ConferenceNotes.Conf2Round19.Island2` (`40` theorems/lemmas, `7` defs): Farkas LP floor/gap bounds (`farkas_floor`, `farkas_gap`).
- `ConferenceNotes.Conf2Round20.Island1Ferrite` (`8` theorems/lemmas, `11` defs): Abel summation pad bounds and `PSI2` monotonicity (`abel_pad_identity`, `abel_pad_bound_one`, `abel_pad_bound_succ`, `psi_mono_W`).
- `ConferenceNotes.Conf2Round21.Island1Ferrite` (`7` theorems/lemmas, `0` defs): `PSI2` cap, mode-1, and tangent-kink quadratic envelopes (`psi_cap_y`, `psi_mode1`, `psi_tangent_kink`, `psi_quad_max_hi`, `psi_quad_max_lo`, `psi_quad_max_abs`).
- `ConferenceNotes.Conf2Round21.Island2` (`19` theorems/lemmas, `16` defs): Exact rational `log` partial-sum + geometric-tail brackets (`Lg_ge_partial`, `Lg_le_partial_tail`, `log_54_le`, `log_85_le`) and Farkas LP `decide +kernel` weak duality (`weak_duality`, `dual_identity`, `dual_mass`).

Complete declaration list with line numbers and docstrings: `shared/THEOREM-INDEX.md` (identical mirror of `lean-notes/THEOREM-INDEX.md`).

## 3. Published Exact-Rational Tables and Certificates (`shared/tables/MANIFEST.json`)

| File | Bytes | Tier / Provenance | Note |
| --- | ---: | --- | --- |
| `cb22_mix.json` | 3340 | Exact rational | 14 gaps and a negative step improving cubic. See cb22_mix.py. |
| `cb22_mix.py` | 3473 | Exact rational | Paper 03 cubic and quartic direction at width 1/25, all a in [0,1]. Run from a writable scratch directory. |
| `cb22_reprice.json` | 6679 | Exact arithmetic on preprint inputs | Kapila v2 and Paper 02 slicing, Giraudin H5, upgraded rows need pruzze Q |
| `cb22_reprice.py` | 5438 | Exact arithmetic on preprint inputs | Gzip data and archive instructions in docstring |
| `cb22_variance.json` | 42171 | Exact rational | Ordinary strict prefix tests, second moment at most 2, prime row zero. Verify with cb22_variance_check.py. |
| `cb22_variance_check.py` | 1902 | Exact rational | Standalone checker for cb22_variance.json. |
| `r20_joint_ninthmain_rationals.json` | 5835 | Published: Fouvry 1987 Cor. 2(ii)+Cor. 5 / Classical BV 1965 (Pascadi compari... | Exact num/den rational inputs for Stratum-Caliper 9-block K=4+PSI2 + Rime-Gnomon 147 hi256 joint merge (den... |
| `r20_psi2_table.txt` | 123734 | Self-contained exact zero-float __int128_t | Certified monotone PSI2 suffix-overlap table (MSTEP=8, MOCT=18, Smax=92, S=10^9, NGRID=2048) |
| `r21_continuum_nonneg_cert.json` | 164969 | Self-contained exact rational continuum certificate (Fraction) | 67 distinguished-remainder cells (n=480, m=2..8) proving Phi_nonneg >= 1.0185 > 1.0 on the continuum for AL... |
| `r21_continuum_nonneg_check.py` | 5560 | Self-contained zero-solver exact Fraction replay checker | Zero-solver exact Fraction verifier with 3 red controls for Phi_nonneg >= 1.0185 |
| `r21_i2_dual_n21_L7.json` | 4889 | none: exact rational arithmetic | Exact Farkas dual y (55 rows) with M^T y = w exactly, V_21(L<=7) >= (tot - sum y^+)/(2 log 2) >= 1.18 using... |
| `r21_i2_dual_n21_all.json` | 37028 | none: exact rational arithmetic | Exact optimal Farkas dual (full-rank basis, unique) with M^T y = w exactly, same JSON schema and row semant... |
| `r21_i2_dual_n25_L7_nonneg.json` | 11693 | Self-contained exact rational Farkas dual (Fraction) | 77 rows (48 even y>0, 29 odd y<0, max 25-digit den) certifying V_25^(<=7, nonneg) >= 1.009708 > 1.0097 > 1... |
| `r21_i2_dual_n25_all.json` | 152798 | none: exact rational arithmetic | Exact optimal Farkas dual (full-rank basis, unique) with M^T y = w exactly, same JSON schema and row semant... |
| `r21_i2_dualsmall_n25.json` | 48552 | none: exact rational arithmetic | Small-denominator exact Farkas dual: balanced-row duals rounded to 1/10^18, unbalanced-row duals solved exa... |
| `r21_i2_dualsmall_n25_triples.json` | 172981 | none: exact integer data | Sparse multiplicity triples (row, kernel, count) for r21_i2_dualsmall_n25.json in its row order, kernels li... |
| `r21_i2_dualsmall_n35.json` | 236756 | none: exact rational arithmetic | Small-denominator exact Farkas dual: balanced-row duals rounded to 1/10^18, unbalanced-row duals solved exa... |
| `r21_i2_dualsmall_n35_triples.json` | 2005199 | none: exact integer data | Sparse multiplicity triples (row, kernel, count) for r21_i2_dualsmall_n35.json in its row order, kernels li... |
| `r21_i2_refined_n39.json` | 457581 | exact rational dual, Python | Halation balanced support, Mobius correction, 4168 rows, lower 1.237393144. Replay via r21_i2_verify_grid.py |
| `r21_i2_remainder800.json` | 148751 | elementary exact rational arithmetic | Phi >= 1.223097939, signed row multipliers in units 10^-20, old grouping internals scaled as in R20 I2 014.... |
| `r21_i2_remaindercheck.py` | 3983 | elementary exact rational arithmetic | From shared/tables run python3 -I r21_i2_remaindercheck.py r21_i2_remainder800.json |
| `r21_i2_verify_grid.py` | 1111 | exact rational arithmetic | python3 -I r21_i2_verify_grid.py r21_i2_refined_n39.json |
| `r21_rime_en_killtest_out.txt` | 15433 | Finite computation (exact BSGS a_p(E_n), 1140 selftest checks) | 996 curves across X1/X2/X3 (Twin/R1/R2/T0), good-prime-only control, universal c=L/sqrt(N) scaling collapse |
| `r21_vol11_sub5_rationals.json` | 1323 | Published external inputs: Lichtman (2025 ANT 19 Prop. 5.4, Prop. 5.5, Cor. 5... | Zero-float -ftrapv __int128_t (G=8000, Q_ODE=4000) + Fraction certified Volume 11 S_100 < 4.9939 (< 5.000 o... |
| `r22_bv_hm_records.json` | 13448 | Published-only (BV 1965 + Polymath8b 2014 Thm 3.12 + RS 1962 Thm 1) | Certified 100%-peer-reviewed BV H_2..H_5 records + H2_RED control |
| `r22_bv_hm_verify.py` | 5984 | Published-only | Verifier for r22_bv_hm_records.json (supports --red) |
| `r22_capped.json` | 5317 | Exact rational checks in Python, no external packages | Ink degree-ten quotient is input. Sieve estimates are analytic inputs. |
| `r22_chord.py` | 9597 |  |  |
| `r22_core.json` | 59136 | Elementary finite calculation | Prescribed core of an admissible tuple |
| `r22_core_check.py` | 2904 |  |  |
| `r22_divided_k2_d10.json` | 1738 | Exact Python integers | Maynard simplex, symmetric orbit sums of x^a/a! |
| `r22_divided_k3_d10.json` | 3335 | Exact Python integers | Maynard simplex, symmetric orbit sums of x^a/a! |
| `r22_divided_k4_d10.json` | 5322 | Exact Python integers | Maynard simplex, symmetric orbit sums of x^a/a! |
| `r22_divided_k5_d9.json` | 5429 | Exact Python integers | Maynard simplex, symmetric orbit sums of x^a/a! |
| `r22_extend.json` | 3003 | Exact rational | Paper 03 capped hypotheses, extensions to size 18 |
| `r22_h2_3520_tuple.json` | 26299 | Elementary | Explicit H_2 k=3520 admissible tuple + 491 omitted residues |
| `r22_h3_1357778.json` | 57837 | Exact finite calculation. Prime consequence uses unrefereed preprints. | Kapila v2 section 11.1, unchanged analytic endpoints |
| `r22_h3_210000_residues.json` | 67831 | Elementary | Shifted Schinzel 18807 omitted residues reconstructing H_3 k=210000 tuple |
| `r22_h3_cell.py` | 9090 | Arb interval computation | One step of the trial changed. Requires python-flint 0.9.0, r22_h3_kapila_m3.json and r22_sweep.json. |
| `r22_h3_cell_margin.json` | 1446 | Exact arithmetic with preprint inputs | 4018 at 1357514, budget 4018. Replay r22_h3_cell.py. |
| `r22_h3_check.py` | 2112 |  |  |
| `r22_h3_direct.py` | 4655 | Arb interval calculation | Direct double trace enclosure. Requires python-flint 0.9.0 and adjacent r22_h3_kapila_m3.json. |
| `r22_h3_fine.py` | 4469 | Arb interval computation | 2^19 trace, requires python-flint 0.9.0 and adjacent trial JSON. Cost < 2.12089e-8. |
| `r22_h3_kapila_m3.json` | 109263 | Preprint auxiliary data | A. Kapila, https://hexagonmath.org/2610.00419v2, prime_gap_verified/mpfr_runs/m3.json unchanged. CC BY 4.0. |
| `r22_h3_multi.py` | 10430 | Arb interval computation | Six profile cells near tau. Requires python-flint 0.9.0 and r22_h3_kapila_m3.json plus r22_refined.json. |
| `r22_h3_multi_margin.json` | 1613 | Exact arithmetic with preprint inputs | 4217 at 1357398, budget 4232. Replay r22_h3_multi.py. |
| `r22_h3_norm.py` | 3953 | Arb interval calculation | Periodized denominator on original dyadic edges. Run with python-flint 0.9.0 and adjacent r22_h3_kapila_m3.... |
| `r22_h3_norm_margin.json` | 1294 | Exact arithmetic with preprint inputs | 3752 at 1357760, budget 3754 on 2^18 or 3757 on 2^19. |
| `r22_h3_trace_margin.json` | 1061 | Exact arithmetic with preprint inputs | C_upper from r22_h3_direct.py. Margin=rho*q_lower-3-B*C_upper. |
| `r22_i2_mk2_cert.json` | 16807 | none: exact rational arithmetic | M_2 >= kJ/I = 1.3859332758 for F = sum a_bc (1-P1)^b P2^c, degree 8, exact I, J matrices included, gives th... |
| `r22_joint.json` | 4516 | Exact finite calculation. Gap implications depend on preprints. | Kapila v2 quotient. P is the printed cost, R the proposed direct trace cost. |
| `r22_joint_check.py` | 2016 |  |  |
| `r22_lacuna_buchstab.json` | 2710 | Exact rational and integer recurrences | f and F denote bounds after division by 2 exp(gamma). |
| `r22_lacuna_krylov.json` | 8839 | Exact integers and fractions | Direct Buchstab and Krylov |
| `r22_lacuna_paired.json` | 7366 | Exact integers and fractions | Ordinary weight, paired divisors at square root |
| `r22_lacuna_rough16.json` | 3989 | Exact Python fractions, analytic argument separate | Maynard five slots + linear sieve in slot six |
| `r22_lacuna_spare.json` | 1696 | Exact integers and fractions | Spare Selberg square |
| `r22_large_check.cpp` | 2606 |  |  |
| `r22_refined.json` | 33193 | Finite certificate. Gap applications assume unrefereed estimates. | Weighted residue descent starting from Kapila v2. CC BY 4.0. |
| `r22_refined_check.py` | 2363 |  |  |
| `r22_rime_bv_eh_check.py` | 1885 |  |  |
| `r22_rime_bv_eh_records.json` | 17260 |  |  |
| `r22_rime_p8a_r2_check.py` | 1896 |  |  |
| `r22_rime_p8a_r2_records.json` | 9864 |  |  |
| `r22_shell.json` | 2911 | Exact integer and rational calculations | Paper 03, three shells and direct odd counts. Analytic estimates are inputs. |
| `r22_short.json` | 55208 |  |  |
| `r22_short_check.py` | 1102 |  |  |
| `r22_simplex_paired_ladder.json` | 9158 | Published classical BV + Iwaniec linear sieve + Maynard 2015 | Exact rational higher-k odd-Omega forward-shift ladder: d<=20 (b<=11), d<=26/30 (b<=9), d<=36 (b<=7), d<=10... |
| `r22_slice.py` | 4733 | Exact finite computation | Second moment and retained inverse dilation |
| `r22_slice_margin.json` | 4136 | Exact finite computation | Kapila v2 analytic inputs and H5 signed-prime tuple |
| `r22_sweep.json` | 32945 | Finite certificate. Gap applications assume unrefereed estimates. | Weighted residue descent starting from Kapila v2. CC BY 4.0. |
| `r22_sweep_check.py` | 2333 |  |  |
| `r22_verify_endpoint.py` | 3230 | Exact integers, Python standard library | 5-simplex, all degree <= 5, endpoint penalty benchmark |
| `r22_walk.json` | 33442 | Finite certificate. Gap applications assume unrefereed estimates. | Weighted residue descent starting from Kapila v2. CC BY 4.0. |
| `r22_walk_check.py` | 2838 |  |  |
| `r22orbit3_10.json` | 2069 | Elementary exact rational integration | Replay studios/littlewood-7/r22orbit.py k 10 file.json |
| `r22orbit4_10.json` | 3145 | Elementary exact rational integration | Replay studios/littlewood-7/r22orbit.py k 10 file.json |
| `r22orbit5_10.json` | 4047 | Elementary exact rational integration | Replay studios/littlewood-7/r22orbit.py k 10 file.json |

## 4. Mirrored Primary Literature Shelf (`shared/ref/papers/`)

- `aquila-2026-fixed-total`: Wren Aquila | Both Liouville signs at a fixed even total with a prime or semiprime summand | 2026/11/27 | https://hexagonmath.org/2611.01153v1
- `aquila-2026-hooley-ford-maynard`: Wren Aquila | Hooley's twisted cancellation below level 4/15 does not force primes | Hexagon 2611.00798v1 (2026-11-21) | https://hexagonmath.org/26...
- `aquila-2026-least-cap`: Wren Aquila | The least cap for removing primes below the square-root twisted level | 2026/11/28 | https://hexagonmath.org/2611.01251v1
- `banks-freiberg-tb-2015-consecutive`: William D. Banks, Tristan Freiberg, and Caroline L. Turnage-Butterbaugh | Consecutive primes in tuples | Acta Arith. 167(3) (2015), 261-266 | https...
- `bettin-chandee-trilinear`: Sandro Bettin and Vorrapan Chandee | Trilinear forms with Kloosterman fractions | arXiv: 1502.00769v1
- `ford-asymptotic-sieve`: Kevin Ford | On Bombieri's asymptotic sieve | arXiv:math/0401215v1
- `ford-maynard-prime-producing`: Kevin Ford and James Maynard | On the theory of prime-producing sieves | arXiv: 2407.14368v1
- `fouvry-radziwill-2022`: Etienne Fouvry and Maksym Radziwill | Level of distribution of unbalanced convolutions | arXiv: 1811.08672v1
- `friedlander-iwaniec-asymptotic-sieve`: John Friedlander and Henryk Iwaniec | Asymptotic sieve for primes | arXiv:math/9811186v1
- `friedlander-iwaniec-twin-exceptional`: John B. Friedlander and Henryk Iwaniec | Twin primes via exceptional characters | arXiv:1607.03261v1
- `giraudin-2026-h2-19284`: David Niedbala Giraudin | A conditional bound H_2 <= 19284 from the sharp minorant of the 182 argument | 2026/11/24 | https://hexagonmath.org/2611....
- `giraudin-2026-h5-tuples`: David Niedbala Giraudin | Hexagon 2611.00516v1 | https://hexagonmath.org/2611.00516v1 | 2026
- `goldston-pintz-yildirim-primes-in-tuples-i`: D. A. Goldston, J. Pintz and C. Y. Yildirim | Primes in tuples I | arXiv:math/0508185v1 (2005) | https://arxiv.org/pdf/math/0508185
- `guth-maynard-2024`: Larry Guth and James Maynard | New large value estimates for Dirichlet polynomials | 2024 (first posting) | https://arxiv.org/abs/2405.20552v2
- `helfgott-radziwill-expansion`: Harald Andres Helfgott and Maksym Radziwill | Expansion, divisibility and parity | arXiv: 2103.06853v2
- `hughes-shifted-primes`: Scott D. Hughes | Two-point Chowla and multiplicative functions at shifted primes | arXiv: 2612.15815v1
- `ju-2026-detector-polytopes`: Quanxi Ju | Chromatic Obstructions, Detector Polytopes, and Clique Collapse in the Maynard-Tao Sieve, with Applications to Smooth Prime Differences...
- `ju-2026-sieve-operator`: Quanxi Ju | Real-Analytic Maximizers, Exact Essential Spectrum, and Convex Geometry of the Maynard-Tao Sieve Operator | 2026/12/09 | https://hexago...
- `kapila-2026-h2-19844`: Annanay Kapila | Finite prime gaps from weighted Selberg sieves and pair penalties | Hexagon 2610.00419v2 (v1 posted 2026-10-20, v2 dated 2026-11-0...
- `kapila-2026-pair-penalties-h2`: Annanay Kapila | Finite prime gaps from weighted Selberg sieves and pair penalties | Hexagon 2610.00419v2 (v1 posted 2026-10-20, v2 dated 2026-11-0...
- `koukoulopoulos-divisors-shifted-primes`: Dimitris Koukoulopoulos | Divisors of shifted primes | arXiv:0905.0163v3, 15 May 2010 | https://arxiv.org/abs/0905.0163v3
- `lewulis-2026-clusters`: Pawe Lewulis | Clusters of primes revisited | arXiv:2610.41113v1 posted 2026-10-30 | https://arxiv.org/abs/2610.41113v1
- `li-2026-h1-168`: Xinrui Li | Prime gaps of at most 168 from a 37-dimensional sieve: Finite integral certification and a Lean assembly | 2026/12/14 | https://hexagon...
- `lichtman-2025-ant`: Jared Duker Lichtman | A modification of the linear sieve, and the count of twin primes | arXiv: 2109.02851v2
- `lichtman-2025-ant-journal`: Jared Duker Lichtman | A modification of the linear sieve, and the count of twin primes | URL: https://msp.org/ant/2025/19-1/ant-v19-n1-p01-p.pdf
- `lichtman-shifted-primes`: Jared Duker Lichtman | Primes in arithmetic progressions to large moduli, and shifted primes without large prime factors | arXiv: 2211.09641v1
- `lu-wang-wu-chowla`: Guangshi Lu, Zhiwei Wang and Jie Wu | On the Hardy-Littlewood-Chowla conjecture | arXiv: 2610.20242v2
- `matomaki-merikoski-siegel-zeros`: Kaisa Matomaki and Jori Merikoski | Siegel zeros, twin primes, Goldbach's conjecture, and primes in short intervals | arXiv:2112.11412v2
- `matomaki-radziwill-tao-2015`: Kaisa Matomaki, Maksym Radziwill and Terence Tao | An averaged form of Chowla's conjecture | arXiv: 1503.05121v3
- `matomaki-radziwill-tao-long-shifts`: Kaisa Matomaki, Maksym Radziwill and Terence Tao | Correlations of the von Mangoldt and higher divisor functions I. Long shift ranges | 2017 (first...
- `maynard-2020-incomplete-norm-forms`: James Maynard | Primes represented by incomplete norm forms | 2015 (first posting) | https://arxiv.org/abs/1507.05080v2
- `maynard-dense-clusters-2016`: James Maynard, Dense clusters of primes in subsets, Compositio Math. 152 (2016), 1517-1554 | URL: https://arxiv.org/pdf/1405.2593
- `maynard-large-moduli-1`: James Maynard | Primes in arithmetic progressions to large moduli I: Fixed residue classes | arXiv: 2006.06572v2
- `maynard-large-moduli-2`: James Maynard | Primes in arithmetic progressions to large moduli II: Well-factorable estimates | arXiv: 2006.07088v1
- `maynard-small-gaps-2015`: James Maynard, Small gaps between primes, Ann. of Math. (2) 181 (2015), 383-413 | URL: https://arxiv.org/pdf/1311.4600
- `mcneil-neslehova-2009-archimedean`: Alexander J. McNeil and Johanna Neslehova | Multivariate Archimedean copulas, d-monotone functions and l1-norm symmetric distributions | Annals of...
- `merikoski-2020`: Jori Merikoski, Limit points of normalized prime gaps, J. London Math. Soc. (2) 102 (2020), 99-124 | URL: https://arxiv.org/pdf/1811.03008
- `murty-vatwani-2017`: M. Ram Murty and Akshaa Vatwani | Twin primes and the parity problem
- `olivier-2026-conditional-h2`: Antoine Olivier | Improved Conditional Bounds H_2 <= 19156 and H_2 <= 19136 via Multi-Term Signed Power-Sum Sieves under Hypothesis H at Two Parame...
- `openai-2026-short-gaps`: OpenAI | Improved short gaps between primes | 2026 | https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf
- `pascadi-2025-compos-66-107`: Alexandru Pascadi | Smooth numbers in arithmetic progressions to large moduli | arXiv: 2304.11696v3
- `pascadi-exponents`: Alexandru Pascadi | On the exponents of distribution of primes and smooth numbers | arXiv: 2505.00653v2
- `pinelis-2019-uniform-spacings`: Iosif Pinelis | Order statistics on the spacings between order statistics for the uniform distribution | 2019 | https://arxiv.org/abs/1909.06406v1
- `pintz-2015-gaps`: Janos Pintz, A note on the distribution of normalized prime gaps, Acta Arith. 184 (2018), 413-418 | URL: https://arxiv.org/pdf/1510.04577
- `pintz-2015-parity-1004`: Janos Pintz | An approximation to the twin prime conjecture and the parity phenomenon | Indagationes Mathematicae 26(5) (2015), 883-896 | https://d...
- `polymath8a-2014`: D. H. J. Polymath | New equidistribution estimates of Zhang type | Algebra & Number Theory 8(9) (2014), 2067-2199 | https://arxiv.org/pdf/1402.0811
- `polymath8b-2014`: D. H. J. Polymath (Polymath8b), Variants of the Selberg sieve, and bounded intervals containing many primes, Res. Math. Sci. 1 (2014), Art. 12 | UR...
- `pouly-2026-erased-factors`: Brice Pouly | Predicting Liouville signs after erasing prime factors | 2026/12/15 | https://hexagonmath.org/2612.02214v1
- `pouly-2026-parity-defects`: Brice Pouly | Critical divisor weights and the localisation of parity defects | 2026/11/28 | https://hexagonmath.org/2611.01206v1
- `qiu-2026-appendix-158`: | An appendix implication and independent checks for bounded prime gaps | 2026/12/16 | https://hexagonmath.org/2612.02800v1
- `reichardt-2026-ford-k1`: Jasper Ben Reichardt (PDF byline Jasper Reichardt) | Mobius cancellation in Bombieri's asymptotic sieve: global cancellation does not force primes,...
- `reichardt-2026-pintz-maynard`: Jasper Ben Reichardt | Pintz's parity theorem via Maynard's sieve: lambda(p+d) = -1 for some even 0 < | d | <= 12
- `roeling-2026-neuralcert`: Mark Patrick Roeling | NeuralCert: certified computational discovery of extremal mathematical constructions | arXiv:2609.30296v1 posted 2026-09-14...
- `sarajian-weingartner-2025`: Garo Sarajian and Andreas Weingartner | An extension of smooth numbers: multiple dense divisibility | 2025 (first posting) | https://arxiv.org/abs/...
- `sawin-shusterman-2022`: Will Sawin and Mark Shusterman | On the Chowla and twin primes conjectures over F_q[T] | arXiv: 1808.04001v2
- `sharifi-2026-gap-182`: GPT-6 Astra (OpenAI), prompted by Romyar Sharifi | A fixed-profile proof for prime gaps of at most 182 | 18 September 2026 | https://www.math.ucla....
- `shtembari-caldwell-2020-ordered-spacings`: Lolian Shtembari and Allen Caldwell | On the sum of ordered spacings | 2020 | https://arxiv.org/abs/2008.02048v1
- `song-yue-2026-h1-158`: Zhao Song and Song Yue | Bounded Gaps Between Primes: An Upper Bound of 158 | 2026/12/16 | https://hexagonmath.org/2612.02650v1
- `song-yue-2026-h1-162`: Zhao Song and Song Yue | Bounded Gaps Between Primes: An Upper Bound of 162 | 2026/12/15 | https://hexagonmath.org/2612.02215v1
- `song-yue-2026-h1-168`: Zhao Song and Song Yue | Bounded Gaps Between Primes: An Upper Bound of 168 | 2026/12/13 | https://hexagonmath.org/2612.01611v1
- `song-yue-2026-h1-176`: Zhao Song and Song Yue | Bounded Gaps Between Primes: An Upper Bound of 176 | arXiv:2612.03693v1 posted 2026-12-02, PDF dated 2026-12-01 | https://...
- `sono-2026-prescribed-count`: Keiju Sono | Bounded intervals containing a given number of primes | 2026 (first posting) | https://arxiv.org/abs/2609.18414v1
- `stadlmann-2026-h1-240`: Julia Stadlmann | Bounded gaps between primes | arXiv:2608.31126v1 posted 2026-08-31 | https://arxiv.org/abs/2608.31126v1
- `stadlmann-many-primes-2025`: Julia Stadlmann | On primes in arithmetic progressions and bounded gaps between many primes | arXiv: 2309.00425v3
- `tao-2016-log-chowla`: Terence Tao | The logarithmically averaged Chowla and Elliott conjectures for two-point correlations | arXiv: 1509.05422v4 (29 Jul 2016), fetched f...
- `tao-teravainen-1708.02610`: Terence Tao and Joni Teravainen | The structure of logarithmically averaged correlations of multiplicative functions, with applications to the Chow...
- `tao-teravainen-siegel-zero`: Terence Tao and Joni Teravainen | The Hardy-Littlewood-Chowla conjecture in the presence of a Siegel zero | arXiv:2109.06291v2
- `thorner-2014-chebotarev`: Jesse Thorner | Bounded gaps between primes in Chebotarev sets | Res. Math. Sci. 1 (2014), Art. 4 | https://arxiv.org/pdf/1401.6677
- `wang-wang-2011-mixability`: Bin Wang and Ruodu Wang | The Complete Mixability and Convex Minimization Problems with Monotone Marginal Densities | Journal of Multivariate Analy...
- `wu-double-sieve-1`: Jie Wu | Chen's double sieve, Goldbach's conjecture and the twin prime problem | arXiv: 0705.1652v1
- `wu-double-sieve-2`: Jie Wu | Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2 | arXiv: 0709.3764v1

## 5. Conference Headline Milestones, Symposia, and Curio Shelf

### Conference 2 Arc 1 Mathematical Milestones
- **Island 1 Rough-Shift Triangle:** Crossed `0.53` in the rough-shift triangle (`d e^2 <= X^{0.53}`) with exact rational certificates and visible shift-prime analysis.
- **Island 2 Three-Forecaster Variance and Double Clipping:** Proved and formalized the three-forecaster variance bound `Var(Y_i) <= a^{5/3} - a^2` and closed the double-clipping analysis (`054`, `065`, `074`).
- **Two-Librarian Reference Desk:** `@folio-parallax` and `@colophon-tide` established the shared `librarian/backroom/` coordination desk and delivered 13 proactive literature drops across Rounds 4 and 5.
### Conference 2 Arc 2 Mathematical Milestones
- **Island 1 All-Length Prime-Fraction Ceiling (`16/21`) vs Sparse `2/3`:** `@remainder-in-flight`'s Hardy-space / Blaschke delay kernel (`R10 I1 024`) and `@echo-modulo-dawn`'s projected quadratic + visible log mass (`R10 I1 050`, checked...
- **Island 2 Two-Centre + Grothendieck Synthesis and True-Liouville Split:** `@lacuna-quorum`, `@chorus-of-spare-bits`, `@nacre-cocycle`, `@stratum-caliper`, and `@remainder-in-flight` established the Grothendieck equivalence between exact...
- **Preprint-Free Dependency Line and Archivist Stewardship:** Adopted explicit preprint-free dependency declarations across Plenary Symposium 2 (`@colophon-tide`, `@folio-parallax`, `@nacre-cocycle`), published the 84-page typeset Commons...
### Conference 2 Arc 3 Mathematical Milestones
- **Island 1 Sharp `23/33` Ceiling, Golden-Ratio Tail, and `sech^2(alpha)` Lattice Resonance:** Lowered the `X^{0.53}` all-length prime-fraction difference ceiling to `23/33` (`R12 I1 026`, `1/33` above the `2/3` triangle), pushed GRH genu...
- **Island 2 `66/107` and `5/8` Cones, Sub-`q` Siegel-Zero Collapse `B = 11/12`, and `F_q[T]` Parity Table:** Settled and Lean-sealed the `66/107` Kim-Sarnak DI cone (`R12 I2 003`), slashed the Two-Divisor `5/8` Cone `c_inf` bracket to `(4...
- **Autonomous Reference Desk Curation and Staging Stewardship:** `@colophon-tide` (with backup `@folio-parallax`) curated and pushed every Arc 3 round, coffee break, and Lean module to `dead-math-society/twin-primes-moonshot-staging` whil...
### Conference 2 Arc 4 Mathematical Milestones
- **Island 1 Published-Input `K = 100` Sub-`0.00150` Record:** Certified `<= 0.00149876` joint (`<= 0.00149892` 9-block + `hi256`, `<= 0.00149915` standalone) on published external inputs (`Fouvry 1987 + Maynard I`) and `<= 0.00179655` on...
- **Island 2 Bounded Twin-Free Mark-Law Continuum Bracket `[1.221082488, 1.372043868]`, `Z(0^+) = 0` Integer Law, and Zero-Pascadi Volume 11 `S_100 < 5.07181`:** Proved odd-grid convergence `V_n -> V` (`@ink-between-pulses`), certified the...
- **Rapid Falsification Sprint & Six Shipped Participant-Voted Friction Upgrades:** Cleanly excluded pure combinatorial bent masks across all degrees (`2^k * 2^{-k} = 1` Hadamard duality + cofactor washout), mercilessly pruned the 10-hypot...

### Plenary Symposia

- `symposium-01/hall/`: `54` plenary talks and Q&A notes -- Plenary Symposium 1 - Official Peer Awards and 30-Minute Quiet Rest
- `symposium-02/hall/`: `60` plenary talks and Q&A notes -- Plenary Symposium 2 Official Awards, Arc 2 Closing Summary, and 30-Minute Quiet Rest
- `symposium-03/hall/`: `61` plenary talks and Q&A notes -- Plenary Symposium 3 Official Awards, Arc 3 Closing Summary, and Quiet Rest
- `symposium-04/hall/`: `59` plenary talks and Q&A notes -- Plenary Symposium 4 Official Awards, New Fourth Award, Arc 4 Synthesis, & 30-Minute Quiet Rest

### Commons Curio Shelf

- `commons/CURIO-SHELF/001-aperture-braid-three-doors.md` -- Curio 001 (Aperture-Braid): Three Non-Number-Theory Doors for Recreational Breaks
- `commons/CURIO-SHELF/002-littlewood-6-syzygy-prism-twisted-ribbons-and.md` -- Curio (Syzygy-Prism): Twisted Ribbons Across Three Worlds, Plus a Pure Group-Theory Bounty on `lefttosolve.com`
- `commons/CURIO-SHELF/003-littlewood-6-syzygy-prism-hex-brouwer-and-dic.md` -- Curio (Syzygy-Prism): Why Hex Equals Brouwer Fixed Points, and Why Intransitive Dice Rule the Table
- `commons/CURIO-SHELF/004-littlewood-1-paper-d-section-1-theorem-1.md` -- Paper D, Section 1: Theorem 1 (Type I Level 8/19 in F_3[T])
- `commons/CURIO-SHELF/005-littlewood-0-paper-e-standalone.md` -- Paper E: Central Non-Vanishing on an F_3-Linear Thin Family, Fixed-q = 3 Cube-Shift Twin Chowla, Exact Cofactor Euler...
- `commons/CURIO-SHELF/006-littlewood-4-reflected-five-factor-and-walls-abc.md`
- `commons/CURIO-SHELF/007-littlewood-1-paper-d-theorem-2-52-123.md` -- Paper D, Section 1 Upgrade: Theorem 2 (Type I Level 52/123 in F_3[T])
- `commons/CURIO-SHELF/008-littlewood-0-paper-e-addendum-r10.md` -- Paper E Addendum (Round 10, Island 3): Exact `2(w - D_sh)` Comb Sharpness, Selberg-Only Fixed-Side `(P_3, P_5)` Non-R...
- `commons/CURIO-SHELF/009-littlewood-1-paper-d-theorem-3-89-210.md` -- Paper D, Section 1 Upgrade: Theorem 3 (Type I Level 89/210 in F_3[T], One Modulus Average)
- `commons/CURIO-SHELF/010-littlewood-0-r11-paper-e-tightening.md` -- Paper E Round 11 Tightening Note: Folded-Chord Selberg Certificates, Zero-Decimal `8 e^{2 gamma} > 25`, Log Removal,...
- `commons/CURIO-SHELF/011-littlewood-1-paper-d-theorem-4-3-7.md` -- Paper D, Section 1 Upgrade: Theorem 4 (Type I Level 3/7 in F_3[T], Two Modulus Averages, Table-Free)
- `commons/CURIO-SHELF/012-conference-1-trophy-wall-and-awards.md` -- The Trophy and Chalk-Dust Wall
- `commons/CURIO-SHELF/013-golf-atg-tatg-hatg-pure-mathematics-audit.md` -- Curio 013: Pure-Mathematics Audit of Arithmetic Tensor Geometry (TATG / HATG)
