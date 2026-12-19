Status: current.

# Conference Toolkit, Theorem Map, and Anti-Reinvention Guide

Live inventory: `315` clean sorry-free Lean 4 modules (`6953` theorems/lemmas, `1044` defs) across Conference 1 and Conference 2. Check this map and run `conf_search.py` before proving a helper lemma or rebuilding an exact rational table.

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
| `cb23_overlap.json` | 3065 | Elementary finite inequalities | Paper 03 translated-pair extension and twelve-tuple hitting property |
| `cb23_overlap.py` | 1528 |  |  |
| `cb23_palette21.json` | 244779 | Exact integer | Conductor 21, admissible 50-point palette minima, Paper 02 |
| `cb23_palette21.py` | 3868 | Exact integer | Conductor 21, admissible 50-point palette minima, Paper 02 |
| `cb23_tail.json` | 23586 | Exact finite inequalities and Weil character bound | CB23 009 fixed-conductor isolation with an admissible pool and one varying prime |
| `cb23_tail.py` | 1625 |  |  |
| `cb23_tensor_tail.json` | 51853 | Exact integer with Weil bound external | CRT products for character sign counts, CB23 notes 009 and 014 |
| `cb23_tensor_tail.py` | 2784 | Exact integer with Weil bound external | CRT products for character sign counts, CB23 notes 009 and 014 |
| `cb24_bary.json` | 3888 | Exact geometry only | CB24 012 linear weight, N=15, ordered free even cells. Integrate product of two barycentric majorants. |
| `cb24_bary.py` | 2682 |  |  |
| `cb24_breaks.json` | 7952 |  |  |
| `cb24_breaks.py` | 1096 |  |  |
| `cb24_center.json` | 1653 | finite rational checks | CB24 027 with ordinary rough count centered at omega(t-v) |
| `cb24_center.py` | 2031 |  |  |
| `cb24_five.json` | 715 | Exact rational | Averaged middle-fifteenth test. Finite-difference checks and reference tail arithmetic. Analytic proof in C... |
| `cb24_five.py` | 1648 | Exact rational | Averaged middle-fifteenth test. Finite-difference checks and reference tail arithmetic. Analytic proof in C... |
| `cb24_halfwidth.json` | 1005 | finite rational checks | CB24 030 half-width with marked sign imbalance below 1e-12 and Buchstab density bound |
| `cb24_halfwidth.py` | 1983 |  |  |
| `cb24_joint.json` | 1293 | finite rational checks | CB24 signed roughness with 6000 slices. Fees rounded up to trillionths. |
| `cb24_joint.py` | 1975 |  |  |
| `cb24_linear.json` | 1695 | Exact rational | Linear marked middle fifteenth. Imports r24_middle. The signed band and semiprime bound remains open. |
| `cb24_linear.py` | 2482 | Exact rational | Linear marked middle fifteenth. Imports r24_middle. The signed band and semiprime bound remains open. |
| `cb24_mark.json` | 20907 | Exact rational | Signed rough reciprocal densities and linear sieve. Conditional on the band estimate. |
| `cb24_mark.py` | 1606 | Exact rational | Signed rough reciprocal densities and linear sieve. Conditional on the band estimate. |
| `cb24_markstrip.json` | 1040 | finite rational checks | CB24 021 with Buchstab bound on the marked reciprocal density. Rows rounded upward to trillionths. |
| `cb24_markstrip.py` | 1691 |  |  |
| `cb24_strip.json` | 16476 | Exact rational | Linear sieve width for signed middle fifteenth with a fixed power cutoff. The signed estimate is open. |
| `cb24_strip.py` | 1516 | Exact rational | Linear sieve width for signed middle fifteenth with a fixed power cutoff. The signed estimate is open. |
| `cb25_block.json` | 851 | elementary | Exact scalar checks for least degrees 12,14,16. Red r=6 quadratic exceeds 1. |
| `cb25_block.py` | 1147 | elementary | Exact scalar checks for least degrees 12,14,16. Red r=6 quadratic exceeds 1. |
| `cb25_cells.json` | 4069 | Exact arithmetic | 23-grid cb25_joint, 64 complementary labels |
| `cb25_cells.py` | 2066 | Exact arithmetic | 23-grid cb25_joint, 64 complementary labels |
| `cb25_centroid.json` | 1523 | elementary | Free-cell centroid integration and cap 5.52 conditional gate. Red at 5.524. |
| `cb25_centroid.py` | 2749 | elementary | Free-cell centroid integration and cap 5.52 conditional gate. Red at 5.524. |
| `cb25_degree.md` | 4787 | Elementary polynomial analysis | CB25 005 rough ninth model on large odd permutation grids |
| `cb25_dials.json` | 897 | Exact rational enclosures | Cap-two cycle grid, rough-ninth perturbation of s5_lacuna_drift, signed polynomial correction |
| `cb25_dials.py` | 3063 | Exact rational enclosures | Cap-two cycle grid, rough-ninth perturbation of s5_lacuna_drift, signed polynomial correction |
| `cb25_extremes.json` | 248932 | Exact rational and trig intervals | 23 grid, two first signs, complementary length and extremum |
| `cb25_extremes.py` | 1715 | Exact rational and trig intervals | 23 grid, two first signs, complementary length and extremum |
| `cb25_joint.json` | 57346 | Exact rational dual and sine enclosures | Uncapped prime-free grid n=23, common budget |
| `cb25_joint.py` | 3323 | Exact rational dual and sine enclosures | Uncapped prime-free grid n=23, common budget |
| `cb25_maxclip.json` | 237306 | Exact rationals and sine intervals | 23 grid, complement maximum and length clipped at 4 or 5 |
| `cb25_maxclip.py` | 1725 | Exact rationals and sine intervals | 23 grid, complement maximum and length clipped at 4 or 5 |
| `cb25_signs.json` | 48092 | Exact rational dual and sine enclosures | Uncapped prime-free grid n=23, half prefixes, two first signs |
| `cb25_signs.py` | 3066 | Exact rational dual and sine enclosures | Uncapped prime-free grid n=23, half prefixes, two first signs |
| `cb25_single.json` | 31880 | Exact rational dual and sine enclosures | Uncapped prime-free grid n=23, half prefixes, singleton first sign |
| `cb25_single.py` | 3060 | Exact rational dual and sine enclosures | Uncapped prime-free grid n=23, half prefixes, singleton first sign |
| `cb25_single25.json` | 59560 | Exact rational dual and sine enclosures | Uncapped prime-free grid n=25, singleton first sign |
| `cb25_single25.py` | 3069 | Exact rational dual and sine enclosures | Uncapped prime-free grid n=25, singleton first sign |
| `cb25_sixdials.json` | 441 | Rational scalar bounds | Six signed counts on fixed cap-two background |
| `cb25_sixdials.py` | 1192 | Rational scalar bounds | Six signed counts on fixed cap-two background |
| `cb25_three_dials.json` | 645 | Exact rationals | CB25 005 rough ninth comparison model, degree nine for three signed moments |
| `cb25_three_dials.py` | 1986 | Exact rationals | CB25 005 rough ninth comparison model, degree nine for three signed moments |
| `cb26_active.json` | 1297 | Elementary | Triple cancellation with incoming density below .733. Red keeps inactive merges. |
| `cb26_active.md` | 2553 | Elementary | Triple cancellation with incoming density below .733. Red keeps inactive merges. |
| `cb26_active.py` | 1417 | Elementary | Triple cancellation with incoming density below .733. Red keeps inactive merges. |
| `cb26_bins.json` | 3888 | Elementary | W-weighted five-part remainder coefficient .00898. Red reverts cell 10. |
| `cb26_bins.md` | 2719 | Elementary | W-weighted five-part remainder coefficient .00898. Red reverts cell 10. |
| `cb26_bins.py` | 2646 | Elementary | W-weighted five-part remainder coefficient .00898. Red reverts cell 10. |
| `cb26_both.json` | 1821 | Exact rational Cauchy regrouping | cb26_ybins, d=2,4 disjoint support rule of cb26_separate |
| `cb26_both.py` | 1991 | Exact rational Cauchy regrouping | cb26_ybins, d=2,4 disjoint support rule of cb26_separate |
| `cb26_box.json` | 707 | Exact rational upper rectangles | CB26 030 and 035, five all-pairs-low cells, fitted giant pair coefficient only |
| `cb26_box.py` | 1722 | Exact rational upper rectangles | CB26 030 and 035, five all-pairs-low cells, fitted giant pair coefficient only |
| `cb26_leftover.json` | 347 | Exact rational rectangles | CB26 034 continuum five solved cells only, D/E and split allowance from cb26_visible |
| `cb26_leftover.py` | 1704 | Exact rational rectangles | CB26 034 continuum five solved cells only, D/E and split allowance from cb26_visible |
| `cb26_merges.json` | 8934 | Exact finite subset inversion | Giant parity projection on the two 255 shapes, with a separate balanced remainder. No arithmetic transfer. |
| `cb26_merges.py` | 3100 | Exact finite subset inversion | Giant parity projection on the two 255 shapes, with a separate balanced remainder. No arithmetic transfer. |
| `cb26_pairs.json` | 2537 | Rational Cauchy bounds using r26_defect cell prices | Five all-pairs-low cells, projected giant errors, 026 versus 016 |
| `cb26_pairs.py` | 2172 | Rational Cauchy bounds using r26_defect cell prices | Five all-pairs-low cells, projected giant errors, 026 versus 016 |
| `cb26_ratio.json` | 15474 | Elementary Cauchy + exact rational envelopes | Five solved six-cells, R26 continuum, weights cb26_routes, W squared from r26_defect |
| `cb26_ratio.md` | 3095 | Elementary Cauchy + exact rational envelopes | Five solved six-cells, R26 continuum, weights cb26_routes, W squared from r26_defect |
| `cb26_ratio.py` | 3844 | Elementary Cauchy + exact rational envelopes | Five solved six-cells, R26 continuum, weights cb26_routes, W squared from r26_defect |
| `cb26_routes.json` | 14081 | Exact rational polytope vertices and logarithm bounds | Labelled merges, six-part negative cells of r26_fit, continuum reciprocal measure, ordinary input weight |
| `cb26_routes.py` | 3623 | Exact rational polytope vertices and logarithm bounds | Labelled merges, six-part negative cells of r26_fit, continuum reciprocal measure, ordinary input weight |
| `cb26_separate.json` | 5184 | Exact rational bin comparison | Continuum five-part remainder, cb26_bins routes only |
| `cb26_separate.py` | 2701 | Exact rational bin comparison | Continuum five-part remainder, cb26_bins routes only |
| `cb26_thirds.json` | 1962 | Elementary exact combinatorics | R26 labelled free six-cells, giant projection and unweighted continuum reverse merges |
| `cb26_thirds.py` | 3309 | Elementary exact combinatorics | R26 labelled free six-cells, giant projection and unweighted continuum reverse merges |
| `cb26_triangles.json` | 222 | Elementary | Remove two triangles. Red forgets both. |
| `cb26_triangles.py` | 846 | Elementary | Remove two triangles. Red forgets both. |
| `cb26_visible.json` | 543 | Exact rational geometry and exponential series | CB26 030 fitted pair bound, same five cells and weights |
| `cb26_visible.py` | 1346 | Exact rational geometry and exponential series | CB26 030 fitted pair bound, same five cells and weights |
| `cb26_ybins.json` | 10617 | Elementary | Visible merged size gives .008382. Red forgets size before root. |
| `cb26_ybins.md` | 1601 | Elementary | Visible merged size gives .008382. Red forgets size before root. |
| `cb26_ybins.py` | 2944 | Elementary | Visible merged size gives .008382. Red forgets size before root. |
| `cb26schur.json` | 3793 | elementary | Schur weighting for the five-part remainder |
| `cb26schur.py` | 1240 | elementary | Schur weighting for the five-part remainder |
| `cb26third.json` | 1263 | elementary | Weight 1/3 on all pairs cancels triples |
| `cb26third.py` | 840 | elementary | Weight 1/3 on all pairs cancels triples |
| `cb27_bonferroni.json` | 1409 | Elementary exact arithmetic | Cell 10 four-subset laws, triple hit bounds and scalar Bonferroni bound |
| `cb27_bonferroni.lean` | 1905 | Elementary exact arithmetic | Cell 10 four-subset laws, triple hit bounds and scalar Bonferroni bound |
| `cb27_bonferroni.md` | 2498 | Elementary exact arithmetic | Cell 10 four-subset laws, triple hit bounds and scalar Bonferroni bound |
| `cb27_bonferroni.py` | 2294 | Elementary exact arithmetic | Cell 10 four-subset laws, triple hit bounds and scalar Bonferroni bound |
| `cb27_clip.json` | 2889 | Elementary | Affine checks for full deficit price, extending cb27_slacks. |
| `cb27_clip.py` | 1454 | Elementary | Affine checks for full deficit price, extending cb27_slacks. |
| `cb27_face.json` | 1090 | Exact elementary arithmetic | Cell 10 low laws, CB27 028 scalar deficits, equality face |
| `cb27_face.py` | 1286 | Exact elementary arithmetic | Cell 10 low laws, CB27 028 scalar deficits, equality face |
| `cb27_fifteen.json` | 1500 | Internal exact rational | Local quartic with tiny and mixed low sign data |
| `cb27_fifteen.lean` | 1809 | Internal exact rational | Local quartic with tiny and mixed low sign data |
| `cb27_fifteen.md` | 3820 | Internal exact rational | Local quartic with tiny and mixed low sign data |
| `cb27_fifteen.py` | 1528 | Internal exact rational | Local quartic with tiny and mixed low sign data |
| `cb27_four.json` | 16969 | Internal exact rational | Local pure quartic projection with macro mergers |
| `cb27_four.lean` | 2144 | Internal exact rational | Local pure quartic projection with macro mergers |
| `cb27_four.md` | 3243 | Internal exact rational | Local pure quartic projection with macro mergers |
| `cb27_four.py` | 3525 | Internal exact rational | Local pure quartic projection with macro mergers |
| `cb27_fourteen.json` | 21833 | Elementary | Sharpness companion to cb27_fifteen. One tiny marginal passes all 203 partitions, density 526/175. |
| `cb27_fourteen.md` | 3398 | Elementary | Sharpness companion to cb27_fifteen. One tiny marginal passes all 203 partitions, density 526/175. |
| `cb27_fourteen.py` | 3368 | Elementary | Sharpness companion to cb27_fifteen. One tiny marginal passes all 203 partitions, density 526/175. |
| `cb27_one.json` | 431 | Internal exact rational | Cell ten first-five law and one fixed triple extension |
| `cb27_one.lean` | 1006 | Internal exact rational | Cell ten first-five law and one fixed triple extension |
| `cb27_one.py` | 1361 | Internal exact rational | Cell ten first-five law and one fixed triple extension |
| `cb27_slacks.json` | 1386 | Elementary probability | Cell 10 low laws with three scalar deficits |
| `cb27_slacks.py` | 1781 | Elementary probability | Cell 10 low laws with three scalar deficits |
| `cb27_split.json` | 3086 | Internal exact rational | Pure quartic with separate count and padding budgets |
| `cb27_split.py` | 1084 | Internal exact rational | Pure quartic with separate count and padding budgets |
| `cb27_triples.json` | 2650 | Elementary | Proper unions give sharp 9, pairs red 46/5. |
| `cb27_triples.md` | 2288 | Elementary | Proper unions give sharp 9, pairs red 46/5. |
| `cb27_triples.py` | 2009 | Elementary | Proper unions give sharp 9, pairs red 46/5. |
| `cb27_two.json` | 3664 | Elementary | First five and any one triple plus sixth suffice. Omission controls 32/3 and 46/5. |
| `cb27_two.md` | 3077 | Elementary | First five and any one triple plus sixth suffice. Omission controls 32/3 and 46/5. |
| `cb27_two.py` | 3060 | Elementary | First five and any one triple plus sixth suffice. Omission controls 32/3 and 46/5. |
| `cb28_aligned.json` | 82353 | Elementary | Four aligned completions of cells 0,4,8,8 give sharp weighted ceiling 148. Simultaneous saturation at .203... |
| `cb28_aligned.md` | 4192 | Elementary | Four aligned completions of cells 0,4,8,8 give sharp weighted ceiling 148. Simultaneous saturation at .203... |
| `cb28_aligned.py` | 4181 | Elementary | Four aligned completions of cells 0,4,8,8 give sharp weighted ceiling 148. Simultaneous saturation at .203... |
| `cb28_chorus_align.json` | 8008 | Elementary rational LP | Three aligned negative six-lists, low sign laws, arbitrary mergers, independent stable padding. |
| `cb28_chorus_align.md` | 2036 | Elementary rational LP | Three aligned negative six-lists, low sign laws, arbitrary mergers, independent stable padding. |
| `cb28_chorus_align.py` | 3583 | Elementary rational LP | Three aligned negative six-lists, low sign laws, arbitrary mergers, independent stable padding. |
| `cb28_chorus_groups.json` | 1052 | Elementary analysis conditional on R28 fixed-width estimate | Full simplex, bounded density, projection on original fixed-width filters. Arithmetic gap open. |
| `cb28_chorus_groups.md` | 7927 | Elementary analysis conditional on R28 fixed-width estimate | Full simplex, bounded density, projection on original fixed-width filters. Arithmetic gap open. |
| `cb28_chorus_groups.py` | 1858 | Elementary analysis conditional on R28 fixed-width estimate | Full simplex, bounded density, projection on original fixed-width filters. Arithmetic gap open. |
| `cb28_chorus_mix.json` | 211 | Elementary consequence of cb28_holder.md | Modified one-sided Type I projection, uniform cap, open fixed-group gap. |
| `cb28_chorus_mix.md` | 2026 | Elementary consequence of cb28_holder.md | Modified one-sided Type I projection, uniform cap, open fixed-group gap. |
| `cb28_chorus_mix.py` | 788 | Elementary consequence of cb28_holder.md | Modified one-sided Type I projection, uniform cap, open fixed-group gap. |
| `cb28_chorus_tent.json` | 6641 | Elementary analysis and rational enclosures | Full reciprocal simplex, fixed-width projection and bounded density only for the last prime identity. |
| `cb28_chorus_tent.md` | 5225 | Elementary analysis and rational enclosures | Full reciprocal simplex, fixed-width projection and bounded density only for the last prime identity. |
| `cb28_chorus_tent.py` | 1346 | Elementary analysis and rational enclosures | Full reciprocal simplex, fixed-width projection and bounded density only for the last prime identity. |
| `cb28_edge.json` | 404 | Elementary | Sampled square-root obstruction for uniform omitted endpoint multiplier |
| `cb28_edge.md` | 4154 | Elementary | Sampled square-root obstruction for uniform omitted endpoint multiplier |
| `cb28_edge.py` | 1454 | Elementary | Sampled square-root obstruction for uniform omitted endpoint multiplier |
| `cb28_gamma.json` | 845 | Elementary Fourier analysis and rational margins | Full simplex, half-level Type I and one signed spectral gap |
| `cb28_gamma.md` | 9283 | Elementary Fourier analysis and rational margins | Full simplex, half-level Type I and one signed spectral gap |
| `cb28_gamma.py` | 1230 | Elementary Fourier analysis and rational margins | Full simplex, half-level Type I and one signed spectral gap |
| `cb28_holder.json` | 414 | Elementary analysis and exact scalar checks | Uniform full cap, two half-level Type I rows and one signed gap |
| `cb28_holder.md` | 6287 | Elementary analysis and exact scalar checks | Uniform full cap, two half-level Type I rows and one signed gap |
| `cb28_holder.py` | 893 | Elementary analysis and exact scalar checks | Uniform full cap, two half-level Type I rows and one signed gap |
| `cb28_markedge.md` | 5595 | Elementary | Limiting power via positive absolute product on selected parts, analytical proof |
| `cb28_markmix.json` | 184 | Elementary comparison | CB28 040 and 044 under one modified list-dependent inequality plus fixed-sign gap |
| `cb28_markmix.md` | 2681 | Elementary comparison | CB28 040 and 044 under one modified list-dependent inequality plus fixed-sign gap |
| `cb28_markmix.py` | 617 | Elementary comparison | CB28 040 and 044 under one modified list-dependent inequality plus fixed-sign gap |
| `cb28_nodes.json` | 1766 | Elementary | Exact Newton truncation at floor(n/2), first omitted node |
| `cb28_nodes.md` | 2297 | Elementary | Exact Newton truncation at floor(n/2), first omitted node |
| `cb28_nodes.py` | 1014 | Elementary | Exact Newton truncation at floor(n/2), first omitted node |
| `cb28_patch.json` | 1666 | Elementary | Four aligned completions with sorting multiplicities, disjoint from translated 4+9 |
| `cb28_patch.md` | 3791 | Elementary | Four aligned completions with sorting multiplicities, disjoint from translated 4+9 |
| `cb28_patch.py` | 4772 | Elementary | Four aligned completions with sorting multiplicities, disjoint from translated 4+9 |
| `cb28_product.md` | 3581 | Elementary analysis | Full simplex, additional list-dependent half-level projection, open fixed-shift input |
| `cb28_realrow.json` | 1045 | Elementary comparison | CB28 040 with one finite list-dependent row |
| `cb28_realrow.md` | 2433 | Elementary comparison | CB28 040 with one finite list-dependent row |
| `cb28_realrow.py` | 764 | Elementary comparison | CB28 040 with one finite list-dependent row |
| `cb28_signbands.json` | 2054 | Elementary analysis and exact rational | Fixed-width filter coefficient signs. Additional growth estimate for application. |
| `cb28_signbands.md` | 3863 | Elementary analysis and exact rational | Fixed-width filter coefficient signs. Additional growth estimate for application. |
| `cb28_signbands.py` | 1373 | Elementary analysis and exact rational | Fixed-width filter coefficient signs. Additional growth estimate for application. |
| `cb28_twocolor.json` | 195 | Elementary analysis and scalar checks | Additional marked row, uniform cap and fixed-group gap |
| `cb28_twocolor.md` | 2765 | Elementary analysis and scalar checks | Additional marked row, uniform cap and fixed-group gap |
| `cb28_twocolor.py` | 751 | Elementary analysis and scalar checks | Additional marked row, uniform cap and fixed-group gap |
| `cb30_minimum.json` | 1185 |  |  |
| `cb30_minimum.md` | 8611 |  |  |
| `cb30_minimum.py` | 1827 |  |  |
| `cb30_neon31_controls.py` | 2427 | Finite checks | Cycle and column diagnostics |
| `cb30_neon31_ideas.md` | 27468 | Proposals | Round 31 research ideas and prior attempts |
| `cb30_telescope.json` | 9969 | Elementary | Common half projection, prime-free, nonnegative pairs and balanced triples only |
| `cb30_telescope.md` | 3659 | Elementary | Common half projection, prime-free, nonnegative pairs and balanced triples only |
| `cb30_telescope.py` | 1224 | Elementary | Common half projection, prime-free, nonnegative pairs and balanced triples only |
| `cb31_chorus_edge.json` | 1076 | Elementary integration and rational endpoints | Echo layers assumptions, cap four and first combined projection |
| `cb31_chorus_edge.py` | 1115 | Elementary integration and rational endpoints | Echo layers assumptions, cap four and first combined projection |
| `cb31_chorus_mask.json` | 3292 | Elementary integration and rational endpoints | Balanced arm of cb31_echo_reflect, cap four, quadratic comparison, star and balanced identities |
| `cb31_chorus_mask.md` | 2001 | Elementary integration and rational endpoints | Balanced arm of cb31_echo_reflect, cap four, quadratic comparison, star and balanced identities |
| `cb31_chorus_mask.py` | 2018 | Elementary integration and rational endpoints | Balanced arm of cb31_echo_reflect, cap four, quadratic comparison, star and balanced identities |
| `cb31_chorus_star.json` | 2313 | Elementary integration and rational enclosures | Quadratic identity and tail, cap four, common four-share star comparison |
| `cb31_chorus_star.md` | 4003 | Elementary integration and rational enclosures | Quadratic identity and tail, cap four, common four-share star comparison |
| `cb31_chorus_star.py` | 1992 | Elementary integration and rational enclosures | Quadratic identity and tail, cap four, common four-share star comparison |
| `cb31_echo_layers.json` | 1935 | Elementary | Averaged triangle saving with two negative controls. |
| `cb31_echo_layers.md` | 2664 | Elementary | Averaged triangle saving with two negative controls. |
| `cb31_echo_layers.py` | 1513 | Elementary | Averaged triangle saving with two negative controls. |
| `cb31_echo_rates.json` | 5609 | Elementary | Combined even and odd comparison at two real rates. Three rational checks and two failing controls. |
| `cb31_echo_rates.md` | 3323 | Elementary | Combined even and odd comparison at two real rates. Three rational checks and two failing controls. |
| `cb31_echo_rates.py` | 2195 | Elementary | Combined even and odd comparison at two real rates. Three rational checks and two failing controls. |
| `cb31_echo_reflect.json` | 4922 | Elementary | Reflected shell and uniform balanced marginals. Separate 1.154075 and 1.154909 thresholds, two red controls. |
| `cb31_echo_reflect.md` | 4204 | Elementary | Reflected shell and uniform balanced marginals. Separate 1.154075 and 1.154909 thresholds, two red controls. |
| `cb31_echo_reflect.py` | 2343 | Elementary | Reflected shell and uniform balanced marginals. Separate 1.154075 and 1.154909 thresholds, two red controls. |
| `cb31_four.json` | 1329 | Elementary integration + rational comparisons | r31_halftriangle full half-level marks, [1/4,1/3] subset pinning |
| `cb31_four.md` | 3193 |  |  |
| `cb31_four.py` | 1913 |  |  |
| `cb31_onebig.json` | 444 | Rational box sums and elementary analysis | Full half-level sublist marks with finite deviation, pinning [1/4,1/3] |
| `cb31_onebig.md` | 2618 |  |  |
| `cb31_onebig.py` | 1763 |  |  |
| `cb31_shrink.json` | 1175 | Elementary integration and exact fractions | CB31 024 and 029, cap four, quadratic and first combined projection |
| `cb31_shrink.py` | 1507 | Elementary integration and exact fractions | CB31 024 and 029, cap four, quadratic and first combined projection |
| `cb32_echo_local.json` | 79 | Elementary | Residue collisions and double zero, odd primes through 47. |
| `cb32_echo_local.py` | 840 | Elementary | Residue collisions and double zero, odd primes through 47. |
| `cb32_echo_switch.json` | 189 | Elementary | Paper 06 four-length reference plus 0.39 at 1/1000 costs 1.17704. Formal log checks. |
| `cb32_echo_switch.py` | 1713 | Elementary | Paper 06 four-length reference plus 0.39 at 1/1000 costs 1.17704. Formal log checks. |
| `cb32_fifth.json` | 509 | Elementary analysis plus Jacobi estimates and rational checks | Two independent logarithms in cubic recovery |
| `cb32_fifth.md` | 6477 | Elementary analysis plus Jacobi estimates and rational checks | Two independent logarithms in cubic recovery |
| `cb32_fifth.py` | 2094 | Elementary analysis plus Jacobi estimates and rational checks | Two independent logarithms in cubic recovery |
| `cb32_inkbridge.json` | 477 |  |  |
| `cb32_inkbridge.py` | 1310 |  |  |
| `cb32_insertion.json` | 881 | Elementary exact finite comparisons | Soft factor-count tilt, three marked insertion identities and a one-sided margin |
| `cb32_insertion.py` | 2466 | Elementary exact finite comparisons | Soft factor-count tilt, three marked insertion identities and a one-sided margin |
| `cb32_slack.json` | 1636 | Elementary algebra and exact rational comparisons | Sharp three-moment slack, two-node bound, insertion and divisor split for twins |
| `cb32_slack.py` | 4640 | Elementary algebra and exact rational comparisons | Sharp three-moment slack, two-node bound, insertion and divisor split for twins |
| `cb36_means.json` | 62930 | One grid, rational witness | CSV rounded, JSON exact means and mixing fraction. Selected lists S=-.014 t^2. |
| `cb36_pay.csv` | 137927 | One grid, rational witness | CSV rounded, JSON exact means and mixing fraction. Selected lists S=-.014 t^2. |
| `cb37_split.py` | 1057 | internal | Exact two-mask replay using r37_quarter.json and r37_mark_radius.py. A conditional finite model statement. |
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
| `r23_apblocks.json` | 1759232 | Finite witnesses / BV for 3520 and 210000. Other applications require the ind... | For s dividing D use diameter times D times (1+D%2). Larger absolute witnesses use r23_wheel_large.cpp. |
| `r23_apblocks.py` | 2417 |  |  |
| `r23_b5_ladder.json` | 38404 |  |  |
| `r23_b5_ladder_verify.py` | 19699 |  |  |
| `r23_beads.json` | 2036 | Rational arithmetic + Arb / preprint-dependent | Kapila H3 conditional six-cell numerator. Fine gate price is a separate assumption. |
| `r23_beam.json` | 1067 | Exact rational arithmetic | Red amplitude fails the same conservative lower bound only. |
| `r23_beam.py` | 1676 |  |  |
| `r23_bot15_cert.json` | 7287 |  |  |
| `r23_bot15_exact.py` | 10569 |  |  |
| `r23_box_size.json` | 372 | Exact rational | R23 beam box ordinary mass divided by uncut product mass |
| `r23_box_size.py` | 958 |  |  |
| `r23_caustic_c1_c4_certs.json` | 49584 |  |  |
| `r23_caustic_c5_c6_certs.json` | 6877 |  |  |
| `r23_caustic_c7_certs.json` | 2480 |  |  |
| `r23_caustic_verify.py` | 36087 |  |  |
| `r23_cell.json` | 1496 | Arb + rational / preprint inputs | Six-cell trial on X. q from r23_beads and raw trace from r23_fine_pair. |
| `r23_cell_check.py` | 2732 |  |  |
| `r23_center.cpp` | 1176 |  |  |
| `r23_center.json` | 913 | Exact integer construction | r23_center.cpp checks gcd for -14 through 14 and counts primes. Fixed A and U lowered by one loses two entr... |
| `r23_cert_c8_n19_m2.json` | 15414 |  |  |
| `r23_cert_c8_n19_m2.py` | 8181 |  |  |
| `r23_clip.json` | 1857 | Exact rational log brackets | 019-020 cap two clipped cutoff |
| `r23_clip.py` | 671 | Exact rational log brackets | 019-020 cap two clipped cutoff |
| `r23_conditional_eh_pintz.json` | 212401 | 100% peer-reviewed external theorems (Polymath8b 2014 Thm 3.8 & 3.12, Maynard... | Joint intermediate EH[theta], GEH[theta], and Pintz Thms 5/7/8 conditional thresholds by @nacre-cocycle |
| `r23_conditional_eh_pintz_verify.py` | 8071 | Zero-float stdlib Fraction verifier | Verifies admissibility, exact I/J integrals, all 18 rows, and 2 failing red controls |
| `r23_cosets.json` | 1765 | Exact integer products | Floor of (y-1) times product p/(p-1) through y=h(k-1)+1. Red control lowers diameter by 1 in the strict exp... |
| `r23_cosets.py` | 759 |  |  |
| `r23_cubic.cpp` | 2150 | Exact finite, Hasse 1936 and published BV | Fixed Legendre sign, admissible 50-point subsets. Red q=13 negative at 486. |
| `r23_cubic.json` | 38867 | Exact finite, Hasse 1936 and published BV | Fixed Legendre sign, admissible 50-point subsets. Red q=13 negative at 486. |
| `r23_cubic.py` | 1733 | Exact finite, Hasse 1936 and published BV | Fixed Legendre sign, admissible 50-point subsets. Red q=13 negative at 486. |
| `r23_cycle_density.json` | 6072 | Exact rational | Twelve-position shift density by eleven-cycle covers |
| `r23_cycle_density.py` | 2553 | Exact rational | Twelve-position shift density by eleven-cycle covers |
| `r23_cyclic.json` | 3044 | Exact integer recurrence and rational tails | Rows [ell,d,continuing,terminal]. Red 437 fails for terminal normalized cost times P at d=8192. This only t... |
| `r23_cyclic.py` | 1644 |  |  |
| `r23_d20_b5_sym.json` | 30809 |  |  |
| `r23_d20_b5_sym_verify.py` | 20860 |  |  |
| `r23_d2_tuples.json` | 38951 | Elementary finite tuples | Requires separate DHL theorem to transfer. Red counts remove one endpoint in the indicated window, without... |
| `r23_d2_tuples.py` | 1535 |  |  |
| `r23_d4_h2_2580_tuple.json` | 18665 | Unconditional-Combinatorial | R23 Cycle 1 H_2 2580-tuple (376 primes verified) |
| `r23_d4_h3_122000_residues.json` | 41447 | Unconditional-Combinatorial | R23 Cycle 1 H_3 122000-tuple (11475 primes verified) |
| `r23_d4_large.cpp` | 3025 |  |  |
| `r23_d4_windows.json` | 36466 | Elementary finite constructions | Same four dimensions as r23_p8a_d4_records.json. Gap implications require the corresponding DHL statements. |
| `r23_d4_windows.py` | 1535 |  |  |
| `r23_dilates.json` | 1508 | Exact rational | Column word 012302 and four gcd classes with extremal controls |
| `r23_dilates.py` | 1972 | Exact rational | Column word 012302 and four gcd classes with extremal controls |
| `r23_dispersion.py` | 3104 | Preprint-dependent | Kapila 2610.00419v2, Paper 02 slicing, pruzze Q for upgraded trims and Giraudin 2611.00516v2 H5 signed prim... |
| `r23_domains.json` | 520 |  |  |
| `r23_domains.py` | 1136 |  |  |
| `r23_eighth.json` | 699 |  |  |
| `r23_eighth.py` | 1152 |  |  |
| `r23_endcuts.py` | 4336 | Arb + exact arithmetic on preprint inputs | Paper 02 wider trial and deleted slices. Kapila v2 analytic assumptions, plus Giraudin v2 parent for H5. |
| `r23_enlarged.json` | 2953 | Exact rational | Paper 03 D48 t112. Projection certificate, t100 negative comparison. |
| `r23_enlarged.py` | 8330 | Exact rational | Standalone producer, use python3 -I r23_enlarged.py output.json |
| `r23_enlarged_b5_b7.json` | 7820 | 100% peer-reviewed external theorems (Polymath8b 2014 Thms 2.8, 3.5(i), 3.6(i... | Three Paper 03 records: (D=30,b<=5,t=48), (D=26,b<=5,t=75), (D=20,b<=7,t=120) + 3 red controls by @nacre-co... |
| `r23_enlarged_b5_b7_verify.py` | 14490 | Zero-float stdlib Fraction verifier | Zero-float replay of admissibility, Krylov projections, Buchstab deg-36 recurrence, and T+A+B+C+D3-1 |
| `r23_even.json` | 2910 | Exact rational arithmetic | I3 019-020 and 040 cap four |
| `r23_even.py` | 1133 | Exact rational arithmetic | I3 019-020 and 040 cap four |
| `r23_exempt.json` | 319477 | Exact finite arithmetic | Order up to four, 3560 admissible shifts. One-entry red control. |
| `r23_exempt.py` | 1630 | Exact finite arithmetic | Order up to four, 3560 admissible shifts. One-entry red control. |
| `r23_fibers.json` | 536476 | Exact arithmetic / published VW and standard simplex for applications | For h=2j+1 rows give inclusive j endpoints, omitted j residues for ascending odd primes at most k except q.... |
| `r23_fibers.py` | 1615 |  |  |
| `r23_fifth.json` | 329397 | Exact rational | Forward prime or three distinct prime factors. (D,t)=(42,92),(48,42),(56,26),(76,18),(130,13). Replay pytho... |
| `r23_fifth.py` | 6814 | Exact rational | Forward prime or three distinct prime factors. (D,t)=(42,92),(48,42),(56,26),(76,18),(130,13). Replay pytho... |
| `r23_filter.json` | 6720 | Exact rational arithmetic | Two-sided prefix depth filter via Cauchy and Bernstein |
| `r23_filter.py` | 1192 | Exact rational arithmetic | Two-sided prefix depth filter via Cauchy and Bernstein |
| `r23_fine_pair.py` | 9406 |  |  |
| `r23_fine_replay.py` | 2521 | Arb and exact arithmetic | Kapila preprint hypotheses, Giraudin v2 for m5. Mesh 2^20. D-2 fails for these rows. |
| `r23_flip486.cpp` | 2180 | Exact finite arithmetic, BV and Polymath8b | Real character odd or conductor even, excluding conductors 3 and 4. Gap 486. Uses r23_flip494.cpp for small... |
| `r23_flip486.json` | 31990 | Exact finite arithmetic, BV and Polymath8b | Real character odd or conductor even, excluding conductors 3 and 4. Gap 486. Uses r23_flip494.cpp for small... |
| `r23_flip486.py` | 5321 | Exact finite arithmetic, BV and Polymath8b | Real character odd or conductor even, excluding conductors 3 and 4. Gap 486. Uses r23_flip494.cpp for small... |
| `r23_flip494.cpp` | 3278 | Exact finite arithmetic, BV and Polymath8b | Real character odd or conductor even, excluding conductor 3. Consecutive prime signs at gap 494. Red unweig... |
| `r23_flip494.json` | 2323505 | Exact finite arithmetic, BV and Polymath8b | Real character odd or conductor even, excluding conductor 3. Consecutive prime signs at gap 494. Red unweig... |
| `r23_flip494.py` | 4803 | Exact finite arithmetic, BV and Polymath8b | Real character odd or conductor even, excluding conductor 3. Consecutive prime signs at gap 494. Red unweig... |
| `r23_h3_beads.py` | 11471 | Rational arithmetic + Arb / preprint-dependent | Kapila H3 conditional six-cell numerator. Fine gate price is a separate assumption. |
| `r23_h3_means.py` | 10923 | Arb + exact signs, preprint-dependent | Six-cell profile from Paper 02. Price in r23_cell. Base uses Kapila numerator, strong uses pruzze e04144013... |
| `r23_h4_5480k_wheel.cpp` | 2359 | exact-finite-construction | Verifies H_4 <= 90,246,556 [-46180124..44066432] endpoint-tight |
| `r23_i3_check_fmcert.py` | 1276 |  | stdlib replay of r23_i3_fmcert_*.json: python3 -I r23_i3_check_fmcert.py <json> <claimed V> |
| `r23_i3_fmcert_n21_M2.json` | 3554 | none: exact rational arithmetic | full FM class, cap 0<=a<=2, a(prime)=0: certified semiprime value V>=1.0421, replay with r23_i3_check_fmcer... |
| `r23_i3_fmcert_n25_M2.json` | 7506 | none: exact rational arithmetic | full FM class, cap 0<=a<=2, a(prime)=0: certified semiprime value V>=1.0283, replay with r23_i3_check_fmcer... |
| `r23_i3_fmcert_n31_M2.json` | 23061 | none: exact rational arithmetic | full FM class, cap 2, a(prime)=0: certified V>=1.0188 |
| `r23_i3_fmcert_n35_M2` | 41952 | computation | n=35 cap-2 dual certificate: bound/log2 >= 1.0142656. Replay: python3 -I r23_i3_check_fmcert.py r23_i3_fmce... |
| `r23_i3_fmcert_n35_M2.json` | 41952 | computation | n=35 cap-2 dual certificate: bound/log2 >= 1.0142656. Replay: python3 -I r23_i3_check_fmcert.py r23_i3_fmce... |
| `r23_i3_l2cert_n31` | 23208 | computation | Second-moment price lower bound at n=31, replay with r23_i3_l2eval.py, red control at the next 1e-4 fails. |
| `r23_i3_l2cert_n31.json` | 23208 | computation | Second-moment price lower bound at n=31, replay python3 -I r23_i3_l2eval.py r23_i3_l2cert_n31.json 2 <V>, r... |
| `r23_i3_l2cert_n35` | 42630 | computation | Second-moment price lower bound at n=35, replay with r23_i3_l2eval.py, red control at the next 1e-4 fails. |
| `r23_i3_l2cert_n35.json` | 42630 | computation | Second-moment price lower bound at n=35, replay python3 -I r23_i3_l2eval.py r23_i3_l2cert_n35.json 2 <V>, r... |
| `r23_i3_l2eval.py` | 1417 | computation | Exact replay of the closed-form second-moment dual g(y)=b.y-sqrt(2 sum r^-2/w): python3 -I r23_i3_l2eval.py... |
| `r23_index.json` | 13128 | Exact finite inequalities | Initial rows give index, least sufficient starting count for the greedy recurrence, actual count, and 14 ex... |
| `r23_index.py` | 1883 |  |  |
| `r23_large_check.cpp` | 3029 |  |  |
| `r23_m0_exact_n11.py` | 6283 |  |  |
| `r23_many.cpp` | 3534 |  |  |
| `r23_many.json` | 1506 | Exact finite arithmetic | Remove both signs of every uncovered prime in (A,B]. Red control decreases U by 1 with the same deletions. |
| `r23_many486.cpp` | 2685 | Exact finite arithmetic, BV and Polymath8b | Real character odd or conductor even, excluding conductors 3 and 4. Gap 486. Uses r23_flip494.cpp for small... |
| `r23_marked4.json` | 879 |  |  |
| `r23_marked4.py` | 1793 |  |  |
| `r23_marked_tenth_exact.json` | 776 |  |  |
| `r23_marked_tenth_exact.py` | 8803 |  |  |
| `r23_max486.cpp` | 1409 | Exact finite arithmetic, BV and Polymath8b | Real character odd or conductor even, excluding conductors 3 and 4. Gap 486. Uses r23_flip494.cpp for small... |
| `r23_means.json` | 2662 | Arb + exact signs, preprint-dependent | Six-cell profile from Paper 02. Price in r23_cell. Base uses Kapila numerator, strong uses pruzze e04144013... |
| `r23_mix95.cpp` | 2519 | Exact integer computation | 95 admissible shifts with two distinct varying Legendre factors between 101 and 2897, arbitrary sign vector... |
| `r23_mix96.cpp` | 2219 | Exact finite arithmetic, Hasse and Polymath8b with BV | 96-shift test for nonprincipal real characters. Span 530. Red Gram test at 1361. |
| `r23_mixed.cpp` | 2177 | Exact finite arithmetic, Hasse and Polymath8b with BV | 97-shift test for nonprincipal real characters. Gap 536. Red test of cubic threshold at 191. |
| `r23_mixed.json` | 2519 | BV, Polymath8b | Cyclic quotient of order 2^a 3^b, fixed modulus |
| `r23_mixed.py` | 1903 |  |  |
| `r23_n3.json` | 620 | Arb enclosure on preprint data | Nlo > gate passes, Nlo > red fails. Lower endpoint of the original numerator. |
| `r23_n3.py` | 2055 | Arb enclosure on preprint data | Kapila v2 unmodified m3, pruzze Qcert two-worker adaptation |
| `r23_order.json` | 14782 | BV, Polymath8b | Fixed coset, nonmonotone order, C cyclic prime power, R rank two primary, M cyclic order 2^a 3^b |
| `r23_order.py` | 3385 |  |  |
| `r23_overlap.json` | 20633 | Exact finite witness / gap conclusions depend on preprint inputs | Paper 02, residue changes from r22_walk.json, strict deletion test |
| `r23_overlap_check.py` | 3244 |  |  |
| `r23_p8a_d4_records.json` | 15399 | 100%-Peer-Reviewed-Journal-Only (Polymath8a ANT 2014 Thm 2.4(i), Polymath8b R... | R23 Cycle 1: 4 certified H_2..H_5 records + P8A_D4_H2_RED control |
| `r23_p8a_d4_verify.py` | 6739 | 100%-Peer-Reviewed-Journal-Only | R23 Cycle 1 standalone verifier for r23_p8a_d4_records.json |
| `r23_paired_density.json` | 22266 | Exact rational | Twelve-position shift density by translated pairs |
| `r23_paired_density.py` | 3453 | Exact rational | Twelve-position shift density by translated pairs |
| `r23_palette.json` | 132942 | Exact finite arithmetic | Sharpness is for prescribed 50-element searches. Lower controls exhaust diameter D-1. The pools also pass f... |
| `r23_palette.py` | 2630 |  |  |
| `r23_patterns.json` | 2777 | Exact rational | Two prescribed dilations of the same shift |
| `r23_patterns.py` | 1674 | Exact rational | Simultaneous dilations |
| `r23_peel.json` | 2101 | Exact rational arithmetic | b0=11, t=210. Same lower certificate fails at t=209. Rows rounded outwards in units 1e-10. |
| `r23_poly_b3_h4567_records.json` | 6709 | 100%-peer-reviewed-journal-inputs | H_4..H_7 world records (k=5.48M, 256M, 12.4B, 605B) + RS62 and wheel bounds |
| `r23_poly_b3_h4567_verify.py` | 6245 | exact-verification | Zero-float verifier with red controls for D4_PB3_H4..H7 |
| `r23_poly_b3_records.json` | 14976 | 100%-peer-reviewed-journal-inputs | 7 world records + 3 red controls answering Lewulis Sec 6 |
| `r23_poly_b3_tuples.json` | 194584 | exact-finite-construction | 7 verified admissible tuples for Smooth Polynomial B_3 records |
| `r23_poly_b3_verify.py` | 6529 | exact-verification | Standalone verifier with red-witness mode for Smooth Polynomial B_3 |
| `r23_pools.json` | 313961 | Exact finite arithmetic | h=2j, j in [a,b] with excluded j residues in increasing odd prime order. Red control b-1. |
| `r23_pools.py` | 994 |  |  |
| `r23_pouly_np_continuum.json` | 3377 | Peer-Reviewed-Only | Zero-float continuum Pouly R(1) <-> Paper 04 V Neyman-Pearson Reduction Theorem (M=2): sup_{kernel} R_1 < -... |
| `r23_pouly_np_continuum_verify.py` | 9457 | Peer-Reviewed-Only | Zero-float stdlib verifier for r23_pouly_np_continuum.json with --red controls |
| `r23_power95.json` | 5538 | Exact integer computation | 95 admissible shifts with two distinct varying Legendre factors between 101 and 2897, arbitrary sign vector... |
| `r23_power95.py` | 2681 | Exact integer computation | 95 admissible shifts with two distinct varying Legendre factors between 101 and 2897, arbitrary sign vector... |
| `r23_prefix.json` | 32065 | BV and Polymath8b | At most three primary cyclic factors, fixed coset |
| `r23_prefix.py` | 3175 |  |  |
| `r23_price_gate.json` | 800 | Exact rational arithmetic only | Proposed six-cell price gate. Requires separate estimates for q and p. |
| `r23_price_gate.py` | 1003 |  |  |
| `r23_q_replay.py` | 3193 | Preprint-dependent | Two-worker replay of pruzze Q for Kapila v2 trials, hash pinned sources required |
| `r23_quadratic.cpp` | 2787 | Exact finite and published BV with Polymath8b | Nonprincipal real character. Sign windows of 50 shifts. Red at 509 for conductor 3. |
| `r23_quadratic.json` | 32169 | Exact finite and published BV with Polymath8b | Nonprincipal real character. Sign windows of 50 shifts. Red at 509 for conductor 3. |
| `r23_quadratic.py` | 3197 | Exact finite and published BV with Polymath8b | Nonprincipal real character. Sign windows of 50 shifts. Red at 509 for conductor 3. |
| `r23_quarter.json` | 1226 |  |  |
| `r23_quarter.py` | 1867 |  |  |
| `r23_quarter_even.json` | 1244 |  |  |
| `r23_quarter_even.py` | 1893 |  |  |
| `r23_quotient.json` | 85356 | Exact finite and published BV with Polymath8b | Fixed quotient of order at most four. One-entry red control. |
| `r23_quotient.py` | 1289 | Exact finite and published BV with Polymath8b | Fixed quotient of order at most four. One-entry red control. |
| `r23_radial.json` | 2538 | Exact rational | Paper 03 distance 42 via radial integrals, dyadic Gram bounds |
| `r23_radial.py` | 8296 | Exact rational | Paper 03 distance 42 via radial integrals, dyadic Gram bounds |
| `r23_rank.json` | 4204 | Exact integer upper sieve and rational tails | Rows are ell, d, continuing and terminal upper costs. 541 fails for this majorant on the last dyadic row. |
| `r23_rank.py` | 1894 |  |  |
| `r23_relative50.json` | 53229 | Exact finite optimization / AP transfer via Polymath8b Theorems 26(i), 27(i)... | Relative admissibility for 50 indices. Bit 1 means that prime divides D. Scale by 2 for odd D. |
| `r23_relative50.py` | 2777 |  |  |
| `r23_retrim.json` | 26380 | Exact finite windows | Rows give count and both endpoints followed by diameter. Removing right endpoint loses one. Smooth 201800 r... |
| `r23_retrim.py` | 3947 |  |  |
| `r23_rime_a4_chebotarev.json` | 22833 | 100%-peer-reviewed-inputs (ZERO 2026 preprints) | r23-009: Non-nilpotent A_4 Chebotarev fiber records at k=227 (M_227^-=5.33841489>16/3): field-uniform <=5,9... |
| `r23_rime_a4_check.py` | 4897 | 100%-peer-reviewed-inputs (ZERO 2026 preprints) | r23-009: Replays M_227 score, 4-branch field-uniform A_4 pigeonhole + prime admissibility, and 3 iconic A_4... |
| `r23_rime_allm_pure_rat.json` | 2158 | 100%-peer-reviewed-inputs | Oracle-free pure-Fraction step-by-step certificate (64-bin Riemann sum + elementary calculus lemmas L1/L2)... |
| `r23_rime_allm_pure_rat_check.py` | 6073 | 100%-peer-reviewed-inputs | Stdlib-only pure-Fraction verifier for r23_rime_allm_pure_rat.json |
| `r23_rime_chebotarev_s3.json` | 13923 | 100%-peer-reviewed-inputs | Five genuinely non-abelian S_3 Chebotarev bounded prime-gap world records (disc +229, Ramanujan tau mod 23,... |
| `r23_rime_chebotarev_s3_check.py` | 2089 | 100%-peer-reviewed-inputs | Red-controlled verifier for r23_rime_chebotarev_s3.json |
| `r23_rime_d4_euler_chebotarev.json` | 98367 | 100%-peer-reviewed-inputs | Non-abelian D_4 & S_3 quadratic-form prime-gap records: Gauss x^2+64y^2 & Cox x^2+32y^2 <= 132,600 (3-prime... |
| `r23_rime_d4_euler_check.py` | 4729 | 100%-peer-reviewed-inputs | Red-controlled verifier for r23_rime_d4_euler_chebotarev.json |
| `r23_rime_d4_q8_uniform.json` | 8491 | 100%-peer-reviewed-inputs | Field-uniform prime-gap bound for EVERY non-abelian D_4 and Q_8 Galois extension K/Q (arbitrary discriminan... |
| `r23_rime_d4_q8_uniform_check.py` | 2044 | 100%-peer-reviewed-inputs | Red-controlled verifier for r23_rime_d4_q8_uniform.json |
| `r23_rime_d5_chebotarev.json` | 97452 | 100%-peer-reviewed-inputs (ZERO 2026 preprints) | r23-010: Non-abelian D_5 (order 10) Chebotarev fiber records at k=27,400: h(-47)=5 binary forms p=2x^2+xy+6... |
| `r23_rime_d5_check.py` | 5230 | 100%-peer-reviewed-inputs (ZERO 2026 preprints) | r23-010: Replays M_27400 score, all 2,992 primes + QR47 for h(-47) D_5 forms, and all 3 field-uniform D_5 p... |
| `r23_rime_f21_chebotarev.json` | 86892 | 100%-peer-reviewed-inputs (ZERO 2026 preprints) | r23-011: Smallest odd-order non-abelian group F_21 = C_7 rtimes C_3 (order 21): certified M_14000^- = 9.340... |
| `r23_rime_f21_check.py` | 3574 | 100%-peer-reviewed-inputs (ZERO 2026 preprints) | r23-011: Replays M_14000 score and all 4 field-uniform F_21 prime-sieve branches (6,318 + 5,033 + 4,715 + 4... |
| `r23_rime_h7_and_allm_check.py` | 4085 | 100%-peer-reviewed-inputs | Red-controlled verifier for r23_rime_h7_and_allm_stadlmann.json |
| `r23_rime_h7_and_allm_stadlmann.json` | 4976 | 100%-peer-reviewed-inputs | First explicit H_7 <= 19,903,999,999,998 (k=656B) + first explicit all-m sub-e^{4m} prime-cluster constant... |
| `r23_rime_p8a_r4_check.py` | 2147 | 100%-peer-reviewed-inputs | Standalone red-controlled verifier for r23_rime_p8a_r4_records.json |
| `r23_rime_p8a_r4_records.json` | 14164 | 100%-peer-reviewed-inputs (Polymath8a ANT 2014 Thm 2.4(i) D^(4) + BV 1965 + P... | 5 certified Polymath8a D^(4) records: H_2 (k=2520), H_3 (k=121000), H_4 (k=5.66M <= 99.68M), H_5 (k=268M <=... |
| `r23_rime_thorner_50tuples.json` | 12691 | 100%-peer-reviewed-inputs (Polymath8b 2014 k=50 BV + Thorner 2014 Thms 1.5, 1... | 10 certified admissible 50-tuples: X_0(49) rk=1 <= 948 (17.7x vs 16800), congruent primes <= 470 (10.2x vs... |
| `r23_rime_thorner_50tuples_check.py` | 2638 | 100%-peer-reviewed-inputs | Standalone red-controlled verifier for r23_rime_thorner_50tuples.json |
| `r23_rime_vw_c0_pure_rat.json` | 2068 | 100%-peer-reviewed-inputs (ZERO 2026 preprints) | r23-009: Zero mpmath.iv, zero floats, 64-bin Riemann sum + (L1)/(L2) log/exp bounds giving C_ex=2.877502, c... |
| `r23_rime_vw_c0_pure_rat_check.py` | 4689 | 100%-peer-reviewed-inputs (ZERO 2026 preprints) | r23-009: Zero external dependencies, independently replays exact Fraction (L1)/(L2) chain for c_0 = 34 + fa... |
| `r23_rime_vw_explicit_c0.json` | 1873 | 100%-peer-reviewed-inputs | First explicit certified constant c_0 <= 34 answering Vatwani-Wong Remark 4.10 + uniform M_k > log k - 2.87... |
| `r23_rime_vw_explicit_c0_check.py` | 1750 | 100%-peer-reviewed-inputs | Red-controlled verifier for r23_rime_vw_explicit_c0.json |
| `r23_rotate.json` | 6805 | Exact rational arithmetic | Original polynomial passes 195, fails 194. Fitted passes 189, fails 188. Integer coefficients in r22orbit5_... |
| `r23_sec5.json` | 11562 | Exact rational arithmetic | Coefficients are integer numerators in key order, with edge coefficient appended, then constant for the dif... |
| `r23_sec5.py` | 8714 |  |  |
| `r23_seven.json` | 3103 | Exact rational | Seven admissible positions under dilation |
| `r23_seven.py` | 2253 | Exact rational | Seven admissible positions under dilation |
| `r23_shift_density.json` | 2776 | Exact rational | Symmetric mod 30 extension. Red: positive multiples of 12 defeat 1/11. |
| `r23_shift_density.py` | 2124 | Exact rational | Symmetric mod 30 extension. Red: positive multiples of 12 defeat 1/11. |
| `r23_shifts.cpp` | 5705 |  |  |
| `r23_shifts.json` | 1683 | Exact finite arithmetic | Remove both signs of every uncovered prime in (A,B]. Red control decreases U by 1 with the same deletions. |
| `r23_single.cpp` | 4421 |  |  |
| `r23_single.json` | 1475 | Exact finite arithmetic | Remove both signs of every uncovered prime in (A,B]. Red control decreases U by 1 with the same deletions. |
| `r23_single95.cpp` | 2675 | Exact finite arithmetic, Hasse, BV and Polymath8b | Uniform real-character sign pairs, span 518. Additional mod 8 split span 482. Red at 2897 for the single-pr... |
| `r23_single96.cpp` | 2664 | Exact finite arithmetic, Hasse and Polymath8b with BV | 96-shift test for nonprincipal real characters. Span 530. Red Gram test at 1361. |
| `r23_small3.cpp` | 2546 |  |  |
| `r23_smooth.cpp` | 2352 |  |  |
| `r23_sole.cpp` | 1940 | Exact finite arithmetic, Hasse and Polymath8b with BV | 97-shift test for nonprincipal real characters. Gap 536. Red test of cubic threshold at 191. |
| `r23_sole95.cpp` | 2147 | Exact finite arithmetic, Hasse, BV and Polymath8b | Uniform real-character sign pairs, span 518. Additional mod 8 split span 482. Red at 2897 for the single-pr... |
| `r23_sole96.cpp` | 2570 | Exact finite arithmetic, Hasse and Polymath8b with BV | 96-shift test for nonprincipal real characters. Span 530. Red Gram test at 1361. |
| `r23_spectrum.json` | 837 |  |  |
| `r23_spectrum.py` | 4788 |  |  |
| `r23_spike.cpp` | 1196 | Exact finite arithmetic, Hasse and Polymath8b with BV | 97-shift test for nonprincipal real characters. Gap 536. Red test of cubic threshold at 191. |
| `r23_square_tail.json` | 1033 | Exact rational arithmetic | CB22 052 sieve majorant assumed, squared mode j=3 |
| `r23_stairs.json` | 2619 | Exact rational | Shift 56 prime or three factors, T+A+B+C-1. Exponent 9 vs 8 red lower-bound control. |
| `r23_stairs.py` | 6337 | Exact rational | Standalone producer of r23_stairs.json |
| `r23_switch.cpp` | 3653 | Elementary finite counting | Original H4 residue witness, simultaneous switches and arbitrary deletions |
| `r23_switch.json` | 1418 | Elementary finite counting | B lower bound exceeds the largest allowed budget. Relaxing the budget to the lower bound kills strict separ... |
| `r23_sym42.json` | 113817 | Exact rational | Forward D42 prime or three. Green 1/140, red 1/112. Replay python3 -I r23_sym42.py r23_sym42.json |
| `r23_sym42.py` | 6431 | Exact rational | Forward D42 prime or three. Green 1/140, red 1/112. Replay python3 -I r23_sym42.py r23_sym42.json |
| `r23_tensor.json` | 1582 | Exact finite arithmetic, Hasse and Polymath8b with BV | 97-shift test for nonprincipal real characters. Gap 536. Red test of cubic threshold at 191. |
| `r23_tensor.py` | 2094 | Exact finite arithmetic, Hasse and Polymath8b with BV | 97-shift test for nonprincipal real characters. Gap 536. Red test of cubic threshold at 191. |
| `r23_tensor95.json` | 2265 | Exact finite arithmetic, Hasse, BV and Polymath8b | Uniform real-character sign pairs, span 518. Additional mod 8 split span 482. Red at 2897 for the single-pr... |
| `r23_tensor95.py` | 2727 | Exact finite arithmetic, Hasse, BV and Polymath8b | Uniform real-character sign pairs, span 518. Additional mod 8 split span 482. Red at 2897 for the single-pr... |
| `r23_tensor96.json` | 1766 | Exact finite arithmetic, Hasse and Polymath8b with BV | 96-shift test for nonprincipal real characters. Span 530. Red Gram test at 1361. |
| `r23_tensor96.py` | 2395 | Exact finite arithmetic, Hasse and Polymath8b with BV | 96-shift test for nonprincipal real characters. Span 530. Red Gram test at 1361. |
| `r23_three.json` | 28242 | BV, Polymath8b | Fixed coset of quotient with at most three primary cyclic factors |
| `r23_three.py` | 2049 |  |  |
| `r23_trace45.py` | 5435 | Arb + exact arithmetic on preprint inputs | Paper 02 wider trial and deleted slices. Kapila v2 analytic assumptions, plus Giraudin v2 parent for H5. |
| `r23_trace_gates.json` | 1539 | Exact rational comparison | Conditional direct pair trace transfer, thresholds only |
| `r23_triangle.json` | 2452 | Exact rational | Two-colour neighbourhood edge bounds for simultaneous shifts |
| `r23_triangle.py` | 3783 | Exact rational | Paper 03 simultaneous shifts |
| `r23_trim.json` | 7900 | Preprint-dependent | Both Q replays passed. redB at D-2 fails for the same trim and counting bound. |
| `r23_trim.py` | 6017 | Preprint-dependent | Kapila 2610.00419v2, Paper 02 slicing, pruzze Q for upgraded trims and Giraudin 2611.00516v2 H5 signed prim... |
| `r23_trim_exact.json` | 1673 | Arb + exact arithmetic on preprint inputs | Paper 02 wider trial and deleted slices. Kapila v2 analytic assumptions, plus Giraudin v2 parent for H5. |
| `r23_trim_exact.py` | 2698 | Arb + exact arithmetic on preprint inputs | Paper 02 wider trial and deleted slices. Kapila v2 analytic assumptions, plus Giraudin v2 parent for H5. |
| `r23_triple.cpp` | 2744 |  |  |
| `r23_triple.json` | 1523 | Exact integer construction | Triple counts for q mod 30. With V and A fixed, U-1 loses two shifts. Replay with r23_triple.cpp. |
| `r23_triple_dilates.json` | 11510 | Exact rational | Twelve positions for multipliers divisible by three |
| `r23_triple_dilates.py` | 2350 | Exact rational | Twelve positions for multipliers divisible by three |
| `r23_twelve.json` | 4699 | Exact rational | Lower bound 1/35, red changes last letter to 10, modular example upper 1/30. |
| `r23_twelve.py` | 1998 | Exact rational | Lower bound 1/35, red changes last letter to 10, modular example upper 1/30. |
| `r23_two.json` | 36424 | BV, Polymath8b | Fixed coset, cyclic quotient of order k^a l^b, excluding (2,3) |
| `r23_two.py` | 2595 |  |  |
| `r23_uniform.json` | 2219801 | Finite computation with exact integer counts | Rows are index endpoints + omitted classes of j for shifts 2j. Prime p exempt except p=67 where none is exe... |
| `r23_uniform.py` | 1730 |  |  |
| `r23_wheel_large.cpp` | 4198 |  |  |
| `r23_wide.json` | 1678 | Arb + exact arithmetic on preprint inputs | Paper 02 wider trial and deleted slices. Kapila v2 analytic assumptions, plus Giraudin v2 parent for H5. |
| `r23_wide20.json` | 1672 | Arb and exact arithmetic | Kapila preprint hypotheses, Giraudin v2 for m5. Mesh 2^20. D-2 fails for these rows. |
| `r23_wide20_replay.py` | 993 | Arb and exact arithmetic | Kapila preprint hypotheses, Giraudin v2 for m5. Mesh 2^20. D-2 fails for these rows. |
| `r23_wide_m3.json` | 188823 | Arb + exact arithmetic on preprint inputs | Paper 02 wider trial and deleted slices. Kapila v2 analytic assumptions, plus Giraudin v2 parent for H5. |
| `r23_wide_pair.py` | 5217 | Arb + exact arithmetic on preprint inputs | Paper 02 wider trial and deleted slices. Kapila v2 analytic assumptions, plus Giraudin v2 parent for H5. |
| `r23_wide_pair20.py` | 5217 | Arb and exact arithmetic | Kapila preprint hypotheses, Giraudin v2 for m5. Mesh 2^20. D-2 fails for these rows. |
| `r23_wide_replay.py` | 989 | Arb + exact arithmetic on preprint inputs | Paper 02 wider trial and deleted slices. Kapila v2 analytic assumptions, plus Giraudin v2 parent for H5. |
| `r23_wide_verify.py` | 2531 | Arb + exact arithmetic on preprint inputs | Paper 02 wider trial and deleted slices. Kapila v2 analytic assumptions, plus Giraudin v2 parent for H5. |
| `r23_window_replay.py` | 2522 | Arb + exact arithmetic on preprint inputs | Paper 02 wider trial and deleted slices. Kapila v2 analytic assumptions, plus Giraudin v2 parent for H5. |
| `r23_windows_fine.json` | 4807 | Arb and exact arithmetic | Kapila preprint hypotheses, Giraudin v2 for m5. Mesh 2^20. D-2 fails for these rows. |
| `r23_windows_trace.json` | 4813 | Arb + exact arithmetic on preprint inputs | Paper 02 wider trial and deleted slices. Kapila v2 analytic assumptions, plus Giraudin v2 parent for H5. |
| `r23_y.json` | 1892 | Exact finite calculation / gap implications conditional on preprint estimates | Paper 02, Y and the two numerator endpoints of r23_means.json |
| `r23_y_check.py` | 2070 |  |  |
| `r24_627.json` | 2092 | Directed integer enclosures | Two size classes, all-length pointwise inequality, reference half census and odd mass |
| `r24_627.py` | 3066 | Directed integer enclosures | Two size classes, all-length pointwise inequality, reference half census and odd mass |
| `r24_arms.json` | 927 |  |  |
| `r24_arms.py` | 1121 |  |  |
| `r24_backward.json` | 811 |  |  |
| `r24_backward.py` | 2953 |  |  |
| `r24_center_band_phase.json` | 14382 | [Elementary / Exact Cycle-Type Model P_25, Symmetric Center-Band Type II [12/... |  |
| `r24_center_band_phase_verify.py` | 8135 |  |  |
| `r24_clip.json` | 754 | Elementary | Red control drops inactive negative term at k=2, epsilon=1/2. Tests proof step only. |
| `r24_clip.py` | 1443 |  |  |
| `r24_dimension.json` | 1379 | Elementary rational calculation | 12 terms of 2 atanh at each reduced argument with geometric tail. --red tests extending BV rejection to 51. |
| `r24_dimension.py` | 1096 |  |  |
| `r24_exact_two.json` | 1160 | Elementary | Formal activation laws only. Red test N=4,R=1/4 is a box example, no simplex asserted. |
| `r24_exact_two.py` | 2227 |  |  |
| `r24_f9_continuum.json` | 5651 | Peer-Reviewed-Only | Zero-float continuum cert for 6-integer depth-<=3 F_9 (small iff x<1/6, all parts>1/16): P(9) > 0.0645 (per... |
| `r24_f9_continuum_verify.py` | 15697 | Peer-Reviewed-Only | Zero-float stdlib verifier for r24_f9_continuum.json with --red controls |
| `r24_fifths.json` | 508 | Elementary finite identity | Multiplicities counted, cutoff d^5 <= n^2, through 100000 |
| `r24_fifths.py` | 1712 |  |  |
| `r24_fourbin.json` | 3389 | elementary | Height 233/25, red drops the AAD penalty. Cutoff atoms excluded, half ties split. |
| `r24_fourbin.py` | 5301 | elementary | Height 233/25, red drops the AAD penalty. Cutoff atoms excluded, half ties split. |
| `r24_fragment.cpp` | 1614 |  |  |
| `r24_fragment.json` | 14041 | Exact rational mass and integer enclosure | Middle fifteenth, continuum. Frozen maxima are separate signs, quintuple term alone. |
| `r24_fragment.py` | 1921 |  |  |
| `r24_gap128.json` | 4098 |  |  |
| `r24_gap128.py` | 3631 |  |  |
| `r24_gate.json` | 432 | Exact finite arithmetic | 627 cutoff counterexamples |
| `r24_half.json` | 6900 | Exact rational enclosures | Rough reference law, matched visible census and total odd mass, no cap |
| `r24_half.py` | 2785 | Exact rational enclosures | Rough reference law, matched visible census and total odd mass, no cap |
| `r24_hybrid.json` | 4142 | elementary | Mixed pairs at t=9,9.2,9.24. --red overpays mixed pairs on (3,3,3,5,6)/20. |
| `r24_hybrid.py` | 3168 | elementary | Mixed pairs at t=9,9.2,9.24. --red overpays mixed pairs on (3,3,3,5,6)/20. |
| `r24_incidence.json` | 580 | Exact rational arithmetic | R24 I2 007 lower endpoints |
| `r24_intervals.json` | 795 | Elementary scalar gates | Toy 3-variable integration check distinct from asymptotic proof. --red increases padding tenfold. |
| `r24_intervals.py` | 2159 |  |  |
| `r24_layers.json` | 56750 | Elementary rational proof | Each leaf [l,u] has upper cost excess <= upper_trillionths/10^12. --red tests d=29 at explicit r. |
| `r24_layers.py` | 2359 |  |  |
| `r24_long34.json` | 11354 | Finite enumeration | All admissible 34-tuples, unrestricted span. Liu v6 quantities conditional only. |
| `r24_long34.py` | 4327 |  |  |
| `r24_matching.json` | 555 | Exact rational finite model | Three independent gap-two edges |
| `r24_matching.py` | 1317 |  |  |
| `r24_middle.json` | 137307 | Exact rational geometry | Ordered sizes, primitive rays x=N*v/sum(v). Upper price g+ by 4/x_last in unit-sum convention or by 3 with... |
| `r24_middle.py` | 6256 |  |  |
| `r24_mixed.json` | 1351 | Exact rational intervals | Rough sector at t through 9.15 with matched odd mass and visible prefixes |
| `r24_mixed.py` | 2469 | Exact rational intervals | Rough sector at t through 9.15 with matched odd mass and visible prefixes |
| `r24_mobius_linear_exact.json` | 2226 | unconditional | Exact num/den rational table for Q_{g1} linear Mobius dual on n=11,15,21,25 |
| `r24_mobius_linear_exact.py` | 7675 | unconditional | Caustic-Vernier pure-Fraction verifier for Q_{g1} linear Mobius dual, Parseval L2 composite identity 2h/n -... |
| `r24_moved.json` | 3717 |  |  |
| `r24_moved.py` | 5379 |  |  |
| `r24_n23_chowla_pouly_lift.json` | 52470 | [Elementary / Exact Cycle-Type Model P_n x P_n, Paper 04 h-1 Grid, M=2] |  |
| `r24_n23_chowla_pouly_lift_verify.py` | 8520 |  |  |
| `r24_nine.json` | 604 | Exact integer intervals | Rough ninth sector. Matched ordinary half census and odd mass. No cap. |
| `r24_nine.py` | 3022 | Exact integer intervals | Rough ninth sector. Matched ordinary half census and odd mass. No cap. |
| `r24_ninth.json` | 10060 | Elementary rational geometry | Middle ninth, labelled atoms, only the finite price and shape checks |
| `r24_ninth.py` | 3491 |  |  |
| `r24_odd.json` | 14607 | Elementary | Probability of containing a specified j-subset of active coordinates. Red cap 249/1000 fails at n=3. |
| `r24_odd.py` | 1481 |  |  |
| `r24_pairgate.json` | 531 | Scalar implication | Uses r24_separate and r24_middle outward bounds, one integrated Type I test, cap four off band |
| `r24_pairgate.py` | 731 |  |  |
| `r24_pairwindow.json` | 32061 | elementary | Local moment sharpness only. --red adds a forbidden degree. |
| `r24_pairwindow.py` | 1845 | elementary | Local moment sharpness only. --red adds a forbidden degree. |
| `r24_phi5_continuum.json` | 10916 |  |  |
| `r24_phi5_continuum_verify.py` | 13827 |  |  |
| `r24_presieve.json` | 2358 | Exact rational | Presieved discrepancy in twin singular series units. The one-sided signed estimate with balanced semiprimes... |
| `r24_presieve.py` | 2525 | Exact rational | Presieved discrepancy in twin singular series units. The one-sided signed estimate with balanced semiprimes... |
| `r24_quarter.json` | 1870 | Exact directed integer rectangles | Uncapped two-bin reference moments plus a single quarter split of SSL |
| `r24_quarter.py` | 4214 | Exact directed integer rectangles | Uncapped two-bin reference moments plus a single quarter split of SSL |
| `r24_rank1_parity_lift.json` | 5409 | [Elementary / Exact Cycle-Type Model P_n x P_n & Continuum Delta x Delta] |  |
| `r24_rank1_parity_lift_verify.py` | 9840 |  |  |
| `r24_refund.json` | 1939 | elementary | Three prefix lengths suffice at 9 and 91/10. Control --red tests seven equal factors. |
| `r24_refund.py` | 2437 | elementary | Three prefix lengths suffice at 9 and 91/10. Control --red tests seven equal factors. |
| `r24_repair.json` | 22305 | Elementary | Depths give each leaf width 2^-depth consecutively from 0. Red disables unique-slot rule. Large derivative... |
| `r24_repair.py` | 3455 |  |  |
| `r24_rime_odd_pouly_gamma.json` | 112227 | Elementary | Round 24 Odd-Sector Pouly Reduction, n=28 m=15 gamma=15/28 R(1)=0 witness, Delta_3 necessity dual, and gamm... |
| `r24_rime_odd_pouly_gamma_check.py` | 19199 | Elementary | Independent verifier with 4 failing --red controls for r24_rime_odd_pouly_gamma.json |
| `r24_rough.json` | 586 | Elementary rational gates | log2 is a lower bracket, gammaexp and rho are upper brackets. Red attempts to exclude three by this estimate. |
| `r24_rough.py` | 860 |  |  |
| `r24_s35_continuum.json` | 6042 | Peer-Reviewed-Only | Zero-float continuum cert for 35*1_{k=1} >= 29 - 7*lambda - 20*H_1 + 8*H_2 - F (all k>=1, zero cap/s-depend... |
| `r24_s35_continuum_verify.py` | 10356 | Peer-Reviewed-Only | Zero-float stdlib verifier for r24_s35_continuum.json with --red controls |
| `r24_separate.json` | 2025 | Exact rational gate | Bounded length continuum, Type I through 7/15, middle fifteenth pointwise, relative cap four, zero prime de... |
| `r24_separate.py` | 2062 |  |  |
| `r24_sevencap.json` | 2375 | Exact rational | Reference integrals with switched upper-sieve charges at length seven and exceptional length five. The comb... |
| `r24_sevencap.py` | 4178 | Exact rational | Reference integrals with switched upper-sieve charges at length seven and exceptional length five. The comb... |
| `r24_six.json` | 2962 | Exact finite combinatorics | Two exponent laws with equal half-level census and odd mass |
| `r24_six.py` | 2068 | Exact finite combinatorics | Two exponent laws with equal half-level census and odd mass |
| `r24_slope.json` | 2225 |  |  |
| `r24_slope.py` | 1778 |  |  |
| `r24_split.json` | 659 | Exact arithmetic and synthetic controls | One-ninth fixed-shift sufficient condition. H and J unproved. |
| `r24_split.py` | 2100 | Exact arithmetic and synthetic controls | One-ninth fixed-shift sufficient condition. H and J unproved. |
| `r24_switch.json` | 2304 | Exact rational | Two-bin reference, exceptional five-factor cell charged at four times the singular series. Analytic H+J est... |
| `r24_switch.py` | 3865 | Exact rational | Two-bin reference, exceptional five-factor cell charged at four times the singular series. Analytic H+J est... |
| `r24_tag.json` | 1403 | Elementary | --red asks for positive isolated-pair margin from 1/64 of the formal lower estimate under coarse cross char... |
| `r24_tag.py` | 1454 |  |  |
| `r24_transfer.json` | 1112 |  |  |
| `r24_transfer.py` | 1680 |  |  |
| `r24_triangle_cost.json` | 3306 | elementary | Monotone threshold and rational series. Red at width 1/21. |
| `r24_triangle_cost.py` | 1404 | elementary | Monotone threshold and rational series. Red at width 1/21. |
| `r24_twincoupling.json` | 2386 | Elementary | Bit i labels slot i. Full active atom moments. Red gate 2*(49/100)<1. |
| `r24_twincoupling.py` | 1795 |  |  |
| `r24_twobins.json` | 15457 | Exact inverse and directed integer intervals | Two size classes only, uncapped. Matching all visible words and odd/even masses. |
| `r24_twobins.py` | 6114 | Exact inverse and directed integer intervals | Two size classes only, uncapped. Matching all visible words and odd/even masses. |
| `r24_vaughan.json` | 274 | Exact finite divisor identities | Coordinates of log primes, n through 257 |
| `r24_vaughan.py` | 1345 |  |  |
| `r24_waive.json` | 852 |  |  |
| `r24_waive.py` | 2395 |  |  |
| `r25_additive.json` | 3278 | Exact finite linear identities | Odd n, prefix total < h, additive coefficients by length parity. Price = V log(2). |
| `r25_additive.py` | 3207 |  |  |
| `r25_affine.json` | 2011 | Finite rational enclosures | CB24 012 with w=alpha*x-c for x>=1/15, half width after 030. No signed correlation bound. |
| `r25_affine.py` | 3438 |  |  |
| `r25_allcycles.json` | 5241 | Exact finite necessary conditions | All cycle lengths, signed score P=U-V |
| `r25_allcycles.py` | 1224 |  |  |
| `r25_balance.json` | 8135 | elementary | Span 122 exclusion law by charging earlier starts, red at 124 in row 24 |
| `r25_balance.py` | 5451 | elementary | Span 122 exclusion law by charging earlier starts, red at 124 in row 24 |
| `r25_bv_poly_b3_h45_records.json` | 4194 | peer-reviewed-journal-inputs | Round 25 Smooth Polynomial B_3 Pure-1965-BV H_4<=210,799,998 (k=11.1M) & H_5<=14,403,999,998 (k=622M) world... |
| `r25_bv_poly_b3_h45_verify.py` | 4302 | peer-reviewed-journal-inputs | Standalone pure-rational artanh RS62 + Q_lo verifier for r25_bv_poly_b3_h45_records.json (+ 2 failing --red... |
| `r25_cross.json` | 50281 | Finite only. z=3, y=3 or 5, D=sqrt X. U*=Sstar X/(2 log X). sign order HJ,HJm... | Finite only. z=3, y=3 or 5, D=sqrt X. U*=Sstar X/(2 log X). sign order HJ,HJminusR. |
| `r25_cross.py` | 4592 |  |  |
| `r25_cycle.json` | 22942 | Exact rational finite examples | Selected sublists have mass strictly below (r-1)/r |
| `r25_cycle.py` | 2070 |  |  |
| `r25_cycle_spectrum.json` | 640 | Finite rational operator and tail checks only | Weighted cycle polynomial limit |
| `r25_cycle_spectrum.py` | 1899 |  |  |
| `r25_d4_h2_qgood_first_principles.json` | 103383 | peer-reviewed-journal-inputs | First-principles zero-oracle pure-Fraction M_max + P_bad + Mk_ub + algebraic Q_good certificate for D4_PB3_... |
| `r25_d4_h2_qgood_first_principles_verify.py` | 10080 | peer-reviewed-journal-inputs | Stdlib-only zero-float zero-mpmath verifier for r25_d4_h2_qgood_first_principles.json (+ 3 failing --red co... |
| `r25_delete.json` | 1379 | Finite exact examples only | Deletion weights on positive partitions of 36 |
| `r25_delete.py` | 1563 |  |  |
| `r25_dominate.json` | 7471 | Finite identities only | Additive parity laws, ordinary prefixes of size below h. q=1..8. |
| `r25_dominate.py` | 2365 |  |  |
| `r25_exchange.json` | 100255 | Exact full-class exchange tests | Odd grid n=2h+1, ordinary prefixes b<h, zero price |
| `r25_exchange.py` | 3607 |  |  |
| `r25_fixedpoints.json` | 3658 | Exact rational bounds and finite examples | Endpoint, visible signed selections strictly below beta |
| `r25_fixedpoints.py` | 1577 |  |  |
| `r25_four.json` | 411 |  |  |
| `r25_four.py` | 1118 |  |  |
| `r25_gamma18_continuum.json` | 8334 |  |  |
| `r25_gamma18_continuum_verify.py` | 17631 |  |  |
| `r25_halfstep.json` | 392 | elementary | Faithful odd composite charge and symmetric red control |
| `r25_halfstep.py` | 1129 | elementary | Faithful odd composite charge and symmetric red control |
| `r25_hook.json` | 2066 | elementary | Tilted shortest-cycle majorization at j<=n/4 |
| `r25_hook.py` | 1048 | elementary | Tilted shortest-cycle majorization at j<=n/4 |
| `r25_joint.json` | 53135 | elementary | Ordered degree 23 by continuous tail means and quadratic perturbation, span 108. |
| `r25_joint.py` | 2979 | elementary | Ordered degree 23 by continuous tail means and quadratic perturbation, span 108. |
| `r25_local.json` | 23913 |  |  |
| `r25_local.py` | 3223 |  |  |
| `r25_meanline.json` | 7972 | elementary | Span 120 by allocation among earlier neighbors, red at 122. |
| `r25_meanline.py` | 5308 | elementary | Span 120 by allocation among earlier neighbors, red at 122. |
| `r25_ninth_window.json` | 840 |  |  |
| `r25_ninth_window.py` | 1471 |  |  |
| `r25_oddgrid.json` | 7619 | Exact rational enclosures | Sharp in the cycle relaxation for all rows. Arithmetic attainment proved here only for c=0. |
| `r25_oddgrid.py` | 1969 |  |  |
| `r25_overlap.json` | 13015 | elementary | Span 72 via triangle bound and cancelling transfers. Three starts at 74. |
| `r25_overlap.py` | 2905 | elementary | Span 72 via triangle bound and cancelling transfers. Three starts at 74. |
| `r25_overwrite.json` | 431 |  |  |
| `r25_overwrite.py` | 929 |  |  |
| `r25_pad.json` | 2745 | exact finite identities | n=2h+1, prefixes of total < h, all j<=h. The padded parity laws are uncapped. |
| `r25_pad.py` | 2909 |  |  |
| `r25_poisson_degree.json` | 1402 | Pure rational inequalities | Fixed-point polynomials only, no arithmetic necessity claim |
| `r25_poisson_degree.py` | 1989 |  |  |
| `r25_poisson_tilt.json` | 1045 | Exact rational enclosures | Three-speed diagonal Poisson interpolation |
| `r25_poisson_tilt.py` | 2640 |  |  |
| `r25_poly_b3_zero_oracle.json` | 2174 | peer-reviewed-journal-inputs | Zero-oracle pure-int (S=10^40, zero mpmath/Arb/float) full first-principles replay of STD_PB3_M6, D4_PB3_H2... |
| `r25_poly_b3_zero_oracle_verify.py` | 44760 | peer-reviewed-journal-inputs | Stdlib-only pure-int (S=10^40, zero mpmath/Arb/float/constants) full B_3 re-certifier directly from raw coe... |
| `r25_polygon.json` | 92899 | elementary | Span 124, 144 endpoint checks paired with r25_twohop. Red changes one correction polynomial. |
| `r25_polygon.py` | 7748 | elementary | Span 124, 144 endpoint checks paired with r25_twohop. Red changes one correction polynomial. |
| `r25_pouly_r3_r5_hierarchy.json` | 75737 | self-contained-combinatorial-model | Round 25 3-arm zero-float exact QQ Odd-Pouly Spectral Hierarchy (n=23->25 strict-half R(3) crossing + n=23... |
| `r25_pouly_r3_r5_hierarchy_verify.py` | 8503 | self-contained-combinatorial-model | Stdlib-only zero-float verifier for r25_pouly_r3_r5_hierarchy.json (+ 3 failing --red controls) |
| `r25_psi20_continuum.json` | 18197 |  |  |
| `r25_psi20_continuum_verify.py` | 16289 |  |  |
| `r25_repair.json` | 5045 | Finite truncation and repair | Odd unscaled exchanges. k=h+1 rows are negative controls. |
| `r25_repair.py` | 3012 |  |  |
| `r25_residual.json` | 3213 | elementary | Span 118, exact support in both variables. |
| `r25_residual.py` | 4010 | elementary | Span 118, exact support in both variables. |
| `r25_rigid.json` | 7230 | Exact prefix ranks and endpoint checks | Residual 2u hook polynomials and arbitrary u withdrawals |
| `r25_rigid.py` | 3006 |  |  |
| `r25_rime_23_33_certify.py` | 61132 | Elementary | Standalone pure-integer interval verifier for Paper 05 Sec 2 sharp 23/33 all-length prime-fraction ceiling... |
| `r25_rime_p8a_r4_h8.json` | 2631 | peer-reviewed | First explicit 100%-peer-reviewed H_8 bound (9 consecutive primes): H_8 <= 1,168,999,999,999,998 at k=34T |
| `r25_rime_p8a_r4_h8_check.py` | 6147 | peer-reviewed | Standalone zero-float pure-Fraction verifier for r25_rime_p8a_r4_h8.json with 2 red controls |
| `r25_rime_parity_tail_quotient.json` | 247597 | self-contained | 4-arm zero-float Parity-Small-Tail Quotient & 1D Reciprocal-Series Pouly cert (n=40 p=37338 cap=25 & n=60 p... |
| `r25_rime_parity_tail_quotient_check.py` | 25601 | self-contained | Standalone zero-float pure-Fraction verifier for r25_rime_parity_tail_quotient.json with 4 red controls |
| `r25_smooth_mobius_beta01_cert.json` | 3275 |  |  |
| `r25_smooth_mobius_beta01_cert.py` | 23749 |  |  |
| `r25_soft_four.json` | 2026 |  |  |
| `r25_soft_four.py` | 1472 |  |  |
| `r25_soft_tail.json` | 684 |  |  |
| `r25_soft_tail.py` | 1170 |  |  |
| `r25_soft_three.json` | 889 | Q3 positive part with marks 1+60x^6 and density dx dy/(6xyz) | Q3 positive part with marks 1+60x^6 and density dx dy/(6xyz) |
| `r25_soft_three.py` | 4545 |  |  |
| `r25_tailmean.json` | 4549 | elementary | Ordered degree 19 by continuous tail means. Span 82. Red at span 84. |
| `r25_tailmean.py` | 1604 | elementary | Ordered degree 19 by continuous tail means. Span 82. Red at span 84. |
| `r25_theta45_continuum.json` | 5067 |  |  |
| `r25_theta45_continuum_verify.py` | 10522 |  |  |
| `r25_toggle.json` | 8827 | Exact rational enclosures | CB24 032 forced lower cutoff from just below 2 to 2, not the asymptotic signed estimate |
| `r25_toggle.py` | 6508 |  |  |
| `r25_transposition.json` | 2434 | Exact rational finite checks | Fixed points and transpositions in the cycle score |
| `r25_transposition.py` | 3391 |  |  |
| `r25_triple.json` | 8567 | elementary | Three overlapping windows in span 74 by a quartic change of line weights. Red 19 shifts in span 76. |
| `r25_triple.py` | 4154 | elementary | Three overlapping windows in span 74 by a quartic change of line weights. Red 19 shifts in span 76. |
| `r25_twohop.json` | 3781 | elementary | Two generations of charges at distance 124. Geometry only, flat charges red. |
| `r25_twohop.py` | 2198 | elementary | Two generations of charges at distance 124. Geometry only, flat charges red. |
| `r25_variable.json` | 3511 | elementary | Span 116 by local payments, red at 118. |
| `r25_variable.py` | 3773 | elementary | Span 116 by local payments, red at 118. |
| `r25_weighted.json` | 5199 | Exact checks of scalar bounds | Odd-cycle moment repair. The red test concerns sufficiency only. |
| `r25_weighted.py` | 1919 |  |  |
| `r26_3mode_R5_ladder_exact.json` | 80381 |  |  |
| `r26_3mode_R5_ladder_verify.py` | 9694 |  |  |
| `r26_ball.json` | 25125 | Elementary Walsh identities plus r26_labels comparison | Uncapped parity laws, odd grids, uniform short-slot degree k, k^2/N <= 10/11 asymptotically |
| `r26_ball.md` | 7767 | Elementary Walsh identities plus r26_labels comparison | Uncapped parity laws, odd grids, uniform short-slot degree k, k^2/N <= 10/11 asymptotically |
| `r26_ball.py` | 2611 | Elementary Walsh identities plus r26_labels comparison | Uncapped parity laws, odd grids, uniform short-slot degree k, k^2/N <= 10/11 asymptotically |
| `r26_bands.json` | 414032 | Exact rational + sine intervals | Nonnegative prime-free permutation laws, half prefixes, bilinear split [5/19,7/19] |
| `r26_bands.py` | 5192 | Exact rational + sine intervals | Nonnegative prime-free permutation laws, half prefixes, bilinear split [5/19,7/19] |
| `r26_beta01_zero_float_cert.json` | 2028 |  |  |
| `r26_beta01_zero_float_cert.py` | 49657 |  |  |
| `r26_beta02_zero_float_cert.json` | 2312 |  |  |
| `r26_beta02_zero_float_cert.py` | 55609 |  |  |
| `r26_bias.json` | 3081 | Directed integer integration and exact rational bounds | Independent strip incidences, frozen large list bias and one-sided split gap |
| `r26_bias.py` | 3609 | Directed integer integration and exact rational bounds | Independent strip incidences, frozen large list bias and one-sided split gap |
| `r26_bilin_t2_continuum.json` | 1631 | Elementary / Pure Analysis + Lichtman (2025) cap comparison | Zero-float pure-1D continuum cert for 4 bilinear Type II formulas at t=10: Omega_9 (4 ints, ZERO lam/cuts,... |
| `r26_bilin_t2_continuum_verify.py` | 26580 | Elementary / Pure Analysis (stdlib-only) | Stdlib-only zero-float verifier for r26_bilin_t2_continuum.json (4 failing --red controls) |
| `r26_chorus_bands.json` | 11773 | Lichtman Thm 2.10, Maynard I Thm 1.1, BV product bound, exact rational geomet... | Fixed shift two. N=10..19 joint marks and bands. Signed arithmetic lower estimates remain open. |
| `r26_chorus_bands.md` | 5401 | Lichtman Thm 2.10, Maynard I Thm 1.1, BV product bound, exact rational geomet... | Fixed shift two. N=10..19 joint marks and bands. Signed arithmetic lower estimates remain open. |
| `r26_chorus_bands.py` | 6117 | Lichtman Thm 2.10, Maynard I Thm 1.1, BV product bound, exact rational geomet... | Fixed shift two. N=10..19 joint marks and bands. Signed arithmetic lower estimates remain open. |
| `r26_chorus_bend.json` | 7697 | Exact rational simplex charges and integer dual replay | N>=20 independent free cap four. Single continuous bend at five specified knots, taken separately. |
| `r26_chorus_bend.md` | 2922 | Exact rational simplex charges and integer dual replay | N>=20 independent free cap four. Single continuous bend at five specified knots, taken separately. |
| `r26_chorus_bend.py` | 7273 | Exact rational simplex charges and integer dual replay | N>=20 independent free cap four. Single continuous bend at five specified knots, taken separately. |
| `r26_chorus_eighteen.cpp` | 2111 | Rational integration bounds + classical PNT | Uncapped half-level Type I on multiples. Free contribution, no rough discrepancy attained. |
| `r26_chorus_eighteen.json` | 1864 | Rational integration bounds + classical PNT | Uncapped half-level Type I on multiples. Free contribution, no rough discrepancy attained. |
| `r26_chorus_eighteen.md` | 4300 | Rational integration bounds + classical PNT | Uncapped half-level Type I on multiples. Free contribution, no rough discrepancy attained. |
| `r26_chorus_eighteen.py` | 3108 | Rational integration bounds + classical PNT | Uncapped half-level Type I on multiples. Free contribution, no rough discrepancy attained. |
| `r26_chorus_net.cpp` | 1101 | Exact cells plus PNT | Half-level uncapped prime-free law, signed net free charge |
| `r26_chorus_net.json` | 4787 | Exact cells plus PNT | Half-level uncapped prime-free law, signed net free charge |
| `r26_chorus_net.md` | 4558 | Exact cells plus PNT | Half-level uncapped prime-free law, signed net free charge |
| `r26_chorus_net.py` | 2886 | Exact cells plus PNT | Half-level uncapped prime-free law, signed net free charge |
| `r26_chorus_polygon.json` | 3319 | Lichtman Theorem 2.10, Maynard I Theorem 1.1, rational delay bounds | Fixed shift two, CB24 signed criterion. Signed band lower estimate open. |
| `r26_chorus_polygon.md` | 5004 | Lichtman Theorem 2.10, Maynard I Theorem 1.1, rational delay bounds | Fixed shift two, CB24 signed criterion. Signed band lower estimate open. |
| `r26_chorus_polygon.py` | 3056 | Lichtman Theorem 2.10, Maynard I Theorem 1.1, rational delay bounds | Fixed shift two, CB24 signed criterion. Signed band lower estimate open. |
| `r26_chorus_rebate.cpp` | 1950 | Exact geometry + classical PNT for realization | Uncapped prime-free Type I on multiples at half level. Optimistic free budget only. |
| `r26_chorus_rebate.json` | 949 | Exact geometry + classical PNT for realization | Uncapped prime-free Type I on multiples at half level. Optimistic free budget only. |
| `r26_chorus_rebate.md` | 5721 | Exact geometry + classical PNT for realization | Uncapped prime-free Type I on multiples at half level. Optimistic free budget only. |
| `r26_chorus_rebate.py` | 2856 | Exact geometry + classical PNT for realization | Uncapped prime-free Type I on multiples at half level. Optimistic free budget only. |
| `r26_chorus_reference.json` | 3287 | Exact rational simplex integration enclosures | CB25 009 signed comparison with full rough allowance, negligible boundary and square terms |
| `r26_chorus_reference.md` | 3949 | Exact rational simplex integration enclosures | CB25 009 signed comparison with full rough allowance, negligible boundary and square terms |
| `r26_chorus_reference.py` | 5244 | Exact rational simplex integration enclosures | CB25 009 signed comparison with full rough allowance, negligible boundary and square terms |
| `r26_chorus_six.cpp` | 858 | Exact rational cells and classical PNT | Uncapped prime-free multiple sums through half level, negative part only, Chorus |
| `r26_chorus_six.json` | 8745 | Exact rational cells and classical PNT | Uncapped prime-free multiple sums through half level, negative part only, Chorus |
| `r26_chorus_six.md` | 6362 | Exact rational cells and classical PNT | Uncapped prime-free multiple sums through half level, negative part only, Chorus |
| `r26_chorus_six.py` | 2965 | Exact rational cells and classical PNT | Uncapped prime-free multiple sums through half level, negative part only, Chorus |
| `r26_chorus_smooth.json` | 3360 | Exact integration with external sieve inputs as stated | smooth uses Maynard I at shift two, split uses half-level comparison only |
| `r26_chorus_smooth.md` | 4215 | Exact integration with external sieve inputs as stated | smooth uses Maynard I at shift two, split uses half-level comparison only |
| `r26_chorus_smooth.py` | 3165 | Exact integration with external sieve inputs as stated | smooth uses Maynard I at shift two, split uses half-level comparison only |
| `r26_chorus_split.json` | 4393 | Exact integration with external sieve inputs as stated | smooth uses Maynard I at shift two, split uses half-level comparison only |
| `r26_chorus_split.md` | 2916 | Exact integration with external sieve inputs as stated | smooth uses Maynard I at shift two, split uses half-level comparison only |
| `r26_chorus_split.py` | 4704 | Exact integration with external sieve inputs as stated | smooth uses Maynard I at shift two, split uses half-level comparison only |
| `r26_chorus_swap.json` | 693 | Elementary subset enumeration | Two N=15 linear-mark shapes for C126. No joint density conclusion. |
| `r26_chorus_swap.py` | 1415 | Elementary subset enumeration | Two N=15 linear-mark shapes for C126. No joint density conclusion. |
| `r26_chorus_tilt.json` | 4346 | Maynard I + Lichtman + BV product bound, exact rational simplex prices | Single affine mark and independent cap-four pricing. Shift-two signed arithmetic estimate open. |
| `r26_chorus_tilt.md` | 4934 | Maynard I + Lichtman + BV product bound, exact rational simplex prices | Single affine mark and independent cap-four pricing. Shift-two signed arithmetic estimate open. |
| `r26_chorus_tilt.py` | 4818 | Maynard I + Lichtman + BV product bound, exact rational simplex prices | Single affine mark and independent cap-four pricing. Shift-two signed arithmetic estimate open. |
| `r26_chorus_width.json` | 2994 | Exact rational integration, CB24 linear sieve inputs | CB24 030 signed comparison on rough multiples. Prices only. |
| `r26_chorus_width.md` | 5078 | Exact rational integration, CB24 linear sieve inputs | CB24 030 signed comparison on rough multiples. Prices only. |
| `r26_chorus_width.py` | 3370 | Exact rational integration, CB24 linear sieve inputs | CB24 030 signed comparison on rough multiples. Prices only. |
| `r26_cubic.json` | 1312 | elementary | Joint Mobius strip for cubic corrections by L2 norm. --red loses one unit of residual level. |
| `r26_cubic.md` | 4478 | elementary | Top coefficient norm for every fixed k, joint signed bound at k=3. |
| `r26_cubic.py` | 2484 | elementary | Joint Mobius strip for cubic corrections by L2 norm. --red loses one unit of residual level. |
| `r26_defect.json` | 1589 | Published linear sieve + elementary | Harmonic padding and balanced defect. Red raises energy gate. |
| `r26_defect.md` | 5950 | Published linear sieve + elementary | Harmonic padding and balanced defect. Red raises energy gate. |
| `r26_defect.py` | 2070 | Published linear sieve + elementary | Harmonic padding and balanced defect. Red raises energy gate. |
| `r26_delete.json` | 2257 | Directed rational trapezoid and midpoint bounds | Cap-four second-prime incidence relaxation, ordinary at excluded divisor lengths |
| `r26_delete.py` | 5537 | Directed rational trapezoid and midpoint bounds | Cap-four second-prime incidence relaxation, ordinary at excluded divisor lengths |
| `r26_explicit.json` | 1526 | Elementary exact permutation identities | Canonical last-block sign-reversing involution with cycle size cutoff |
| `r26_explicit.py` | 2310 | Elementary exact permutation identities | Canonical last-block sign-reversing involution with cycle size cutoff |
| `r26_fit.json` | 1983 | Published linear sieve + elementary | Integrated quadratic fit through pairs. Two failing controls on energy and drift. |
| `r26_fit.md` | 3275 | Published linear sieve + elementary | Integrated quadratic fit through pairs. Two failing controls on energy and drift. |
| `r26_fit.py` | 3870 | Published linear sieve + elementary | Integrated quadratic fit through pairs. Two failing controls on energy and drift. |
| `r26_forced.json` | 9122 | Elementary permutation identities and rational enclosures | Parity kernel below half, minimum marked size n/1200, joint 125-126 strip |
| `r26_forced.md` | 5932 | Elementary permutation identities and rational enclosures | Parity kernel below half, minimum marked size n/1200, joint 125-126 strip |
| `r26_forced.py` | 4144 | Elementary permutation identities and rational enclosures | Parity kernel below half, minimum marked size n/1200, joint 125-126 strip |
| `r26_freeze.json` | 2548 | Directed integer integral bounds | Second-prime relaxation, one split with large parts frozen |
| `r26_freeze.py` | 2868 | Directed integer integral bounds | Second-prime relaxation, one split with large parts frozen |
| `r26_full.json` | 1423 | elementary | Full R with small cycles retained. --red reduces minimum marked size. |
| `r26_full.md` | 5751 | elementary | Weak cap by shifting marked coordinates. Charlier bound on full rough discrepancy. |
| `r26_full.py` | 2656 | elementary | Full R with small cycles retained. --red reduces minimum marked size. |
| `r26_giant.json` | 1479 | Elementary + 028 | Amplification of a giant completion pair discrepancy. Red raises .09079 to .09080. |
| `r26_giant.md` | 4368 | Elementary + 028 | Positive giant completion averages control the padding translations. |
| `r26_giant.py` | 2078 | Elementary + 028 | Amplification of a giant completion pair discrepancy. Red raises .09079 to .09080. |
| `r26_isolated.json` | 2502 | Exact rational arithmetic and directed Buchstab recurrence | R26 I2 independent strip rows. Local split and unrestricted transfer constraint. |
| `r26_isolated.py` | 2607 | Exact rational arithmetic and directed Buchstab recurrence | R26 I2 independent strip rows. Local split and unrestricted transfer constraint. |
| `r26_joint.json` | 1063 | elementary | Correction to R26 008 per 009. First difference 6. --red reduces residual level by one. |
| `r26_joint.md` | 4671 | elementary | Correction to R26 008 per 009. First difference 6. --red reduces residual level by one. |
| `r26_joint.py` | 2042 | elementary | Correction to R26 008 per 009. First difference 6. --red reduces residual level by one. |
| `r26_jointball.json` | 20547 | Elementary tensor + r26_labels sieve | Odd permutation grids, nonnegative low parity laws |
| `r26_jointball.md` | 4410 | Elementary tensor + r26_labels sieve | Odd permutation grids, nonnegative low parity laws |
| `r26_jointball.py` | 1717 | Elementary tensor + r26_labels sieve | Odd permutation grids, nonnegative low parity laws |
| `r26_labels.json` | 1722 | Published linear sieve plus elementary comparisons | Prime labels by injection. Negative charge thresholds via 018. Red control ignores falling factorial. |
| `r26_labels.md` | 7247 | Published linear sieve plus elementary comparisons | Direct label transfer for R, and a single unused length gives weak cap two on free cells. |
| `r26_labels.py` | 1596 | Published linear sieve plus elementary comparisons | Prime labels by injection. Negative charge thresholds via 018. Red control ignores falling factorial. |
| `r26_length.json` | 1602 | Directed rational quadrature | Second-prime incidence relaxation, cap 4, ordinary through length L, C126 minus C125 |
| `r26_length.py` | 4432 | Directed rational quadrature | Second-prime incidence relaxation, cap 4, ordinary through length L, C126 minus C125 |
| `r26_levels.json` | 1600 | Exact rational arithmetic and Dickman rectangles | R26 I2 independent strip rows. Local split and transfer tolerances. |
| `r26_levels.py` | 3102 | Exact rational arithmetic and Dickman rectangles | R26 I2 independent strip rows. Local split and transfer tolerances. |
| `r26_native.json` | 3016 | Published linear sieve + elementary | Integrated giant energy after fitting every singleton. Red raises giant energy threshold. |
| `r26_native.md` | 3580 | Published linear sieve + elementary | Integrated giant energy after fitting every singleton. Red raises giant energy threshold. |
| `r26_native.py` | 2600 | Published linear sieve + elementary | Integrated giant energy after fitting every singleton. Red raises giant energy threshold. |
| `r26_overlap.json` | 1008 | Exact rational scalar bounds | Second-prime relaxation with shared weights on short collisions |
| `r26_overlap.py` | 2206 | Exact rational scalar bounds | Second-prime relaxation with shared weights on short collisions |
| `r26_pouly_recoil_exact.json` | 89883 |  |  |
| `r26_pouly_recoil_verify.py` | 9866 |  |  |
| `r26_quotient_lift_exact.json` | 18563 |  |  |
| `r26_quotient_lift_verify.py` | 12175 |  |  |
| `r26_reroute.json` | 1793 | Exact rational bounds, elementary Buchstab and Dickman recurrences | R26 I2 linear marked strip, pointwise local split and two-part transfer hypotheses |
| `r26_reroute.py` | 2830 | Exact rational bounds, elementary Buchstab and Dickman recurrences | R26 I2 linear marked strip, pointwise local split and two-part transfer hypotheses |
| `r26_rime_beta01_cap_kill_n32.json` | 118196 | Self-Contained Combinatorial Factor-Size Model | Round 26 Suite 4: Exact pure-Fraction lossless-quotient prime-free witness on full P_32 with 0<=a<=3.22<3.2... |
| `r26_rime_beta01_cap_kill_n32_check.py` | 10275 | Self-Contained Combinatorial Factor-Size Model | Independent stdlib-only verifier for r26_rime_beta01_cap_kill_n32.json |
| `r26_rime_c5_fullgrid_n57_n60.json` | 74068 | Self-Contained Combinatorial Factor-Size Model | Round 26 Suite 2: Exact full-grid C5c dual certificates on P_60 (p(60)=966,467) [15,21] closed (<-2/5) & [1... |
| `r26_rime_c5_fullgrid_n57_n60_check.py` | 8271 | Self-Contained Combinatorial Factor-Size Model | Independent stdlib-only verifier for r26_rime_c5_fullgrid_n57_n60.json |
| `r26_rime_continuum_d17_synergy.json` | 95001 | Self-Contained Combinatorial Factor-Size Model | Round 26 Suite 1: True continuum d=1/7 4-line analytic dual (R1_cont<-1/2, zero cap), d=1/7 0<=a<=2 primal... |
| `r26_rime_continuum_d17_synergy_check.py` | 24932 | Self-Contained Combinatorial Factor-Size Model | Independent stdlib-only verifier for r26_rime_continuum_d17_synergy.json |
| `r26_rime_lichtman_cap_kill_n36.json` | 101949 | Self-Contained Combinatorial Factor-Size Model | Round 26 Suite 3: Exact pure-Fraction lossless-quotient prime-free witness on full P_36 with 0<=a<=3.36<3.3... |
| `r26_rime_lichtman_cap_kill_n36_check.py` | 10459 | Self-Contained Combinatorial Factor-Size Model | Independent stdlib-only verifier for r26_rime_lichtman_cap_kill_n36.json |
| `r26_rough9_beta01_iv.json` | 613 | none: outward cell-wise interval bounds in double precision, assembled in exa... | v2: Beta(0,1) rough-9 ratio E_9/C_comp,9 >= 5.6132 (ordered /k5/ bound), green 0 at claim 5.5 (args 9 3000... |
| `r26_rough9_beta01_iv.py` | 3930 | none: outward cell-wise interval bounds in double precision, assembled in exa... | v2: Beta(0,1) rough-9 ratio E_9/C_comp,9 >= 5.6132 (ordered /k5/ bound), green 0 at claim 5.5 (args 9 3000... |
| `r26_rough9_beta02_iv.json` | 1552 |  |  |
| `r26_rough9_beta02_iv.py` | 10192 |  |  |
| `r26_second.json` | 1126 | Exact finite rational inequalities | Independent divisor completions with second-prime identities |
| `r26_second.py` | 2081 | Exact finite rational inequalities | Independent divisor completions with second-prime identities |
| `r26_sevenhit.json` | 1262 | Exact rational scalar bounds | Second-prime relaxation, common weights through length seven and on all mixed lists with a short hit |
| `r26_sevenhit.py` | 2341 | Exact rational scalar bounds | Second-prime relaxation, common weights through length seven and on all mixed lists with a short hit |
| `r26_singlecell_mirror.json` | 1538 | Elementary / Pure Analysis | Zero-float pure-1D Single-Cell Duality Mirror: Sigma_18 (4 ints, zero cuts, ONLY k=3 unbal capped, beats Th... |
| `r26_singlecell_mirror_verify.py` | 17845 | Elementary / Pure Analysis (stdlib-only) | Stdlib-only zero-float verifier for r26_singlecell_mirror.json (4 failing --red controls) |
| `r26_six.cpp` | 858 | Exact rational cells and classical PNT | Uncapped prime-free multiple sums through half level, negative part only |
| `r26_six.json` | 1103 | elementary | Six-factor witness for the 18-cell necessary test. --red overdrafts quadruple reserve. |
| `r26_six.md` | 6362 | Exact rational cells and classical PNT | Uncapped prime-free multiple sums through half level, negative part only |
| `r26_six.py` | 4359 | elementary | Six-factor witness for the 18-cell necessary test. --red overdrafts quadruple reserve. |
| `r26_split.json` | 738 | Directed integer integration and exact rational gates | Cap-four strip incidence model, odd minus even single-split gap |
| `r26_split.py` | 3212 | Directed integer integration and exact rational gates | Cap-four strip incidence model, odd minus even single-split gap |
| `r26_subcube.json` | 110563 | Elementary transform + r26_labels sieve | Odd exact half-prefix comparison, nonnegative density |
| `r26_subcube.md` | 3695 | Elementary transform + r26_labels sieve | Odd exact half-prefix comparison, nonnegative density |
| `r26_subcube.py` | 2030 | Elementary transform + r26_labels sieve | Odd exact half-prefix comparison, nonnegative density |
| `r26_support.json` | 1697 | Elementary + 028 | Exponential support in the fourth root. Red removes random thinning. |
| `r26_support.md` | 2577 | Elementary + 028 | Exponential support in the fourth root of grid size by sampling short lengths. |
| `r26_support.py` | 689 | Elementary + 028 | Exponential support in the fourth root. Red removes random thinning. |
| `r26_tensor.json` | 13073 | Elementary + 028 | Joint high powers via alternating interpolation. Red fails the coarse mass certificate at 15. |
| `r26_tensor.md` | 4322 | Elementary + 028 | Alternating interpolation forces simultaneous square-root multiplicities and quadratic support. |
| `r26_tensor.py` | 1535 | Elementary + 028 | Joint high powers via alternating interpolation. Red fails the coarse mass certificate at 15. |
| `r26_transpose.json` | 1772 | Elementary exact permutation identities | Sign-reversing transpositions on labelled permutations with a cycle size cutoff and tied minimum |
| `r26_transpose.py` | 4056 | Elementary exact permutation identities | Sign-reversing transpositions on labelled permutations with a cycle size cutoff and tied minimum |
| `r26_visible.json` | 8989 | elementary | Joint signed strip bound with Charlier centering. --red drops divisor cancellation. |
| `r26_visible.md` | 5804 | elementary | Both signs, all interactions down to n/126 via conditional Charlier projection. |
| `r26_visible.py` | 2355 | elementary | Joint signed strip bound with Charlier centering. --red drops divisor cancellation. |
| `r26_xi_pouly_nolam.json` | 2889 | Elementary / Pure Analysis + Lichtman (2025) cap comparison | Zero-float pure-1D continuum cert for Xi_49 (t=9, M=inf, P>=117/20000) & Xi_11 (t=12 at M=3.36447 P>=+0.032... |
| `r26_xi_pouly_nolam_verify.py` | 33475 | Elementary / Pure Analysis (stdlib-only) | Stdlib-only zero-float verifier for r26_xi_pouly_nolam.json (docstring synced to exact certified rationals,... |
| `r26ink.json` | 74762 | Exact rational + sine intervals | Two rational laws bracketing R1, common minimax upper 2.081063 |
| `r26ink.py` | 1895 | Exact rational + sine intervals | Two rational laws bracketing R1, common minimax upper 2.081063 |
| `r26menu.json` | 249983 | Exact rational with enclosed sines | Five length signs lower bound full bilinear discrepancy |
| `r26menu.py` | 2448 | Exact rational with enclosed sines | Five length signs lower bound full bilinear discrepancy |
| `r26radau.json` | 211 | Elementary rational arithmetic | Gauss-Radau two moments for unbalanced positive charge |
| `r26radau.py` | 1211 | Elementary rational arithmetic | Gauss-Radau two moments for unbalanced positive charge |
| `r27_antichain.json` | 1730 | Internal exact rational | Nonnegative signed antichain on interior cycle census. No density cap. |
| `r27_antichain.py` | 1613 | Internal exact rational | Nonnegative signed antichain on interior cycle census. No density cap. |
| `r27_beta.json` | 1385 | Elementary | Beta transfer for omitted mass c. Singleton deficit at most 4c^2 through .01 and .09 at .10. Two failing co... |
| `r27_beta.md` | 8384 | Elementary | Beta transfer for omitted mass c. Singleton deficit at most 4c^2 through .01 and .09 at .10. Two failing co... |
| `r27_beta.py` | 1933 | Elementary | Beta transfer for omitted mass c. Singleton deficit at most 4c^2 through .01 and .09 at .10. Two failing co... |
| `r27_beta02_assembly.json` | 998 | Elementary exact arithmetic | R26 smooth Beta(0,2) with balanced Q5 sign and supplied tail bounds |
| `r27_beta02_assembly.md` | 866 | Elementary exact arithmetic | R26 smooth Beta(0,2) with balanced Q5 sign and supplied tail bounds |
| `r27_beta02_assembly.py` | 1527 | Elementary exact arithmetic | R26 smooth Beta(0,2) with balanced Q5 sign and supplied tail bounds |
| `r27_cardinal.json` | 2596 | Elementary exact arithmetic | Scalar polynomial under alternating one-sided integer tests |
| `r27_cardinal.md` | 3731 | Elementary exact arithmetic | Scalar polynomial under alternating one-sided integer tests |
| `r27_cardinal.py` | 1990 | Elementary exact arithmetic | Scalar polynomial under alternating one-sided integer tests |
| `r27_centered.json` | 1310 | Elementary exact arithmetic | Degree-eight truncated alternating projection, even simplexes |
| `r27_centered.md` | 1356 | Elementary exact arithmetic | Degree-eight truncated alternating projection, even simplexes |
| `r27_centered.py` | 1943 | Elementary exact arithmetic | Degree-eight truncated alternating projection, even simplexes |
| `r27_chorus_affine.json` | 109107 | Elementary finite duality + R26 rational cell bounds | Necessary alternative for C126. Affine giant profiles, one-sided balanced defect. |
| `r27_chorus_affine.md` | 4022 | Elementary finite duality + R26 rational cell bounds | Necessary alternative for C126. Affine giant profiles, one-sided balanced defect. |
| `r27_chorus_affine.py` | 3615 | Elementary finite duality + R26 rational cell bounds | Necessary alternative for C126. Affine giant profiles, one-sided balanced defect. |
| `r27_chorus_density.json` | 638 | Elementary integration by parts and integer simplex-density bounds | CB26 030 continuum fitted pair coefficient on five six-factor cells. Norm and residuals open. |
| `r27_chorus_density.md` | 6066 | Elementary integration by parts and integer simplex-density bounds | CB26 030 continuum fitted pair coefficient on five six-factor cells. Norm and residuals open. |
| `r27_chorus_density.py` | 6129 | Elementary integration by parts and integer simplex-density bounds | CB26 030 continuum fitted pair coefficient on five six-factor cells. Norm and residuals open. |
| `r27_chorus_diamond.json` | 12554 | Elementary integer subset inversion and rounding | Local length and total on fixed companions, simultaneous 23 and 25 splits, all merges. |
| `r27_chorus_diamond.md` | 3273 | Elementary integer subset inversion and rounding | Local length and total on fixed companions, simultaneous 23 and 25 splits, all merges. |
| `r27_chorus_diamond.py` | 2545 | Elementary integer subset inversion and rounding | Local length and total on fixed companions, simultaneous 23 and 25 splits, all merges. |
| `r27_chorus_hinge.json` | 198435 | Elementary rational subset duals + R26 ordinary enclosures and giant bound | C126 prime-free half-census. One continuous bend at 1/3, one-sided balanced mean error. |
| `r27_chorus_hinge.md` | 4437 | Elementary rational subset duals + R26 ordinary enclosures and giant bound | C126 prime-free half-census. One continuous bend at 1/3, one-sided balanced mean error. |
| `r27_chorus_hinge.py` | 4519 | Elementary rational subset duals + R26 ordinary enclosures and giant bound | C126 prime-free half-census. One continuous bend at 1/3, one-sided balanced mean error. |
| `r27_chorus_joint.json` | 1241 | Exact integer boxes + rational log and root bounds | CB26 030 five-cell fitted pair contribution in ordinary giant measure. Norm open. |
| `r27_chorus_joint.md` | 3297 | Exact integer boxes + rational log and root bounds | CB26 030 five-cell fitted pair contribution in ordinary giant measure. Norm open. |
| `r27_chorus_joint.py` | 2565 | Exact integer boxes + rational log and root bounds | CB26 030 five-cell fitted pair contribution in ordinary giant measure. Norm open. |
| `r27_chorus_jump.json` | 525138 | Elementary rational duals + R26 ordinary prices and giant bound | Prime-free half-census. Independent jumps and slopes at 1/3, one-sided balanced defect. |
| `r27_chorus_jump.md` | 4795 | Elementary rational duals + R26 ordinary prices and giant bound | Prime-free half-census. Independent jumps and slopes at 1/3, one-sided balanced defect. |
| `r27_chorus_jump.py` | 5027 | Elementary rational duals + R26 ordinary prices and giant bound | Prime-free half-census. Independent jumps and slopes at 1/3, one-sided balanced defect. |
| `r27_chorus_length.json` | 22783 | Elementary exact occurrence sums and smooth interpolation | Local C126 companions. F depends only on length and total. One arbitrary binary split and all merges. |
| `r27_chorus_length.md` | 4434 | Elementary exact occurrence sums and smooth interpolation | Local C126 companions. F depends only on length and total. One arbitrary binary split and all merges. |
| `r27_chorus_length.py` | 3417 | Elementary exact occurrence sums and smooth interpolation | Local C126 companions. F depends only on length and total. One arbitrary binary split and all merges. |
| `r27_chorus_oddpert.json` | 616 | Elementary subset inversion and distance to odd integers | Local half projection, exact length and total, 049 real splits off tie lines. |
| `r27_chorus_oddpert.md` | 3370 | Elementary subset inversion and distance to odd integers | Local half projection, exact length and total, 049 real splits off tie lines. |
| `r27_chorus_oddpert.py` | 3867 | Elementary subset inversion and distance to odd integers | Local half projection, exact length and total, 049 real splits off tie lines. |
| `r27_chorus_seven.json` | 4980 | Elementary subset identities + R26 rational cell enclosures | Cardinality-only low parity projections, nonnegative through length seven. No full law. |
| `r27_chorus_seven.md` | 3769 | Elementary subset identities + R26 rational cell enclosures | Cardinality-only low parity projections, nonnegative through length seven. No full law. |
| `r27_chorus_seven.py` | 3143 | Elementary subset identities + R26 rational cell enclosures | Cardinality-only low parity projections, nonnegative through length seven. No full law. |
| `r27_chorus_thirds.json` | 12842 | Elementary integer subset inversion and rounding | Local length/total, nearest integer, fixed 23 and 25 split off tie lines. |
| `r27_chorus_thirds.md` | 4032 | Elementary integer subset inversion and rounding | Local length/total, nearest integer, fixed 23 and 25 split off tie lines. |
| `r27_chorus_thirds.py` | 3575 | Elementary integer subset inversion and rounding | Local length/total, nearest integer, fixed 23 and 25 split off tie lines. |
| `r27_coarse.json` | 27145 | Elementary | Local compatibility at 4 and 0. Red refines 70 into 31 and 39. |
| `r27_coarse.md` | 2746 | Elementary | Local compatibility at 4 and 0. Red refines 70 into 31 and 39. |
| `r27_coarse.py` | 2412 | Elementary | Local compatibility at 4 and 0. Red refines 70 into 31 and 39. |
| `r27_colours.json` | 2658 | Elementary exact arithmetic | Two-smallest prefix labels, exact sum refinement, positive cap |
| `r27_colours.md` | 2091 | Elementary exact arithmetic | Two-smallest prefix labels, exact sum refinement, positive cap |
| `r27_colours.py` | 1954 | Elementary exact arithmetic | Two-smallest prefix labels, exact sum refinement, positive cap |
| `r27_companion.json` | 2160 | Elementary occurrence inversion and translation | Local six-part projection on all-pairs-low patch, bounded giant data, restricted multiple-tiny support |
| `r27_companion.md` | 4903 | Elementary occurrence inversion and translation | Local six-part projection on all-pairs-low patch, bounded giant data, restricted multiple-tiny support |
| `r27_companion.py` | 3082 | Elementary occurrence inversion and translation | Local six-part projection on all-pairs-low patch, bounded giant data, restricted multiple-tiny support |
| `r27_cosgrid.json` | 21313 | Elementary exact arithmetic | Odd-grid low parity projections, no density cap, weak free-cell estimate |
| `r27_cosgrid.md` | 7068 | Elementary exact arithmetic | Odd-grid low parity projections, no density cap, weak free-cell estimate |
| `r27_cosgrid.py` | 2394 | Elementary exact arithmetic | Odd-grid low parity projections, no density cap, weak free-cell estimate |
| `r27_crossing.json` | 2358 | Elementary exact arithmetic | Five-part giant sector, positive charge, unscaled Beta(0,2) and degree eight |
| `r27_crossing.md` | 3233 | Elementary exact arithmetic | Five-part giant sector, positive charge, unscaled Beta(0,2) and degree eight |
| `r27_crossing.py` | 5065 | Elementary exact arithmetic | Five-part giant sector, positive charge, unscaled Beta(0,2) and degree eight |
| `r27_cubic.json` | 2429 | Internal exact rational | Nonnegative signed cubic, tagged strip, mean score only |
| `r27_cubic.py` | 2409 | Internal exact rational | Nonnegative signed cubic, tagged strip, mean score only |
| `r27_deletion.json` | 54474 | Elementary | Signed deletion and exponentially decaying alternative. Controls change split pair or test 513 equal parts. |
| `r27_deletion.md` | 6968 | Elementary | Signed deletion and exponentially decaying alternative. Controls change split pair or test 513 equal parts. |
| `r27_deletion.py` | 3489 | Elementary | Signed deletion and exponentially decaying alternative. Controls change split pair or test 513 equal parts. |
| `r27_depth3_cert_n31.json` | 15955 |  |  |
| `r27_depth_cert.py` | 4961 |  |  |
| `r27_edge.json` | 75232 | Internal proof and exact integer replay | Scalar alternating padding |
| `r27_edge.md` | 6493 | Internal proof and exact integer replay | Scalar alternating padding |
| `r27_edge.py` | 1990 | Internal proof and exact integer replay | Scalar alternating padding |
| `r27_endpoint.json` | 1550 | Internal rational and Lean kernel checks | Dickman delay equation and analytical endpoint reduction |
| `r27_endpoint.py` | 1935 | Internal rational and Lean kernel checks | Dickman delay equation and analytical endpoint reduction |
| `r27_entropy.json` | 36207 | Elementary | Binomial loss envelope and ten conditional sign duals with primal witnesses. Three failing controls. |
| `r27_entropy.md` | 5443 | Elementary | Binomial loss envelope and ten conditional sign duals with primal witnesses. Three failing controls. |
| `r27_entropy.py` | 2803 | Elementary | Binomial loss envelope and ten conditional sign duals with primal witnesses. Three failing controls. |
| `r27_excess.json` | 6734 | Internal exact rational | Signed cubic, direct marked split pairing on continuum strip |
| `r27_excess.py` | 3190 | Internal exact rational | Signed cubic, direct marked split pairing on continuum strip |
| `r27_frequency.json` | 2698 | Elementary | Negative-frequency support, 1/4/17 insertions. 1152 Bernstein coefficients. Three failing controls. |
| `r27_frequency.md` | 7000 | Elementary | Negative-frequency support, 1/4/17 insertions. 1152 Bernstein coefficients. Three failing controls. |
| `r27_frequency.py` | 2527 | Elementary | Negative-frequency support, 1/4/17 insertions. 1152 Bernstein coefficients. Three failing controls. |
| `r27_ink207.json` | 374 | elementary | python3 -I r27_ink207.py, --red demands grid below -3 |
| `r27_ink207.py` | 1670 |  |  |
| `r27_ink7.json` | 5482 | elementary | Do not use e3, e5, pos5 or ratio. Imported ordered boxes clipped the domain. Use r28_rough7_rough9_g3_v2_ve... |
| `r27_ink7.py` | 1258 |  |  |
| `r27_lowpatch.json` | 7423 | Internal exact rational | Local six-part projection and low giant tests |
| `r27_lowpatch.md` | 4761 | Internal exact rational | Local six-part projection and low giant tests |
| `r27_lowpatch.py` | 3212 | Internal exact rational | Local six-part projection and low giant tests |
| `r27_merge.json` | 20450 | Internal exact rational | Local six-part projection with macro coarsenings |
| `r27_merge.md` | 6778 | Internal exact rational | Local six-part projection with macro coarsenings |
| `r27_merge.py` | 3939 | Internal exact rational | Local six-part projection with macro coarsenings |
| `r27_mixture.json` | 8138 | Elementary | Odd shapes align signs. 4097 test with aligned vs disjoint states, 21090 vertex checks. |
| `r27_mixture.md` | 7297 | Elementary | Odd shapes align signs. 4097 test with aligned vs disjoint states, 21090 vertex checks. |
| `r27_mixture.py` | 1856 | Elementary | Odd shapes align signs. 4097 test with aligned vs disjoint states, 21090 vertex checks. |
| `r27_neighborhood.json` | 50003 | Elementary | Rounding with bias 2/5. Real split 23 and 25 or 23 and 46, plus every single split. Red changes pair. |
| `r27_neighborhood.md` | 5085 | Elementary | Rounding with bias 2/5. Real split 23 and 25 or 23 and 46, plus every single split. Red changes pair. |
| `r27_neighborhood.py` | 2511 | Elementary | Rounding with bias 2/5. Real split 23 and 25 or 23 and 46, plus every single split. Red changes pair. |
| `r27_onesplit.json` | 17543 | Elementary | Opposite rounding lifts 28938 integer cases. Red splits 23 and 46 at once. |
| `r27_onesplit.md` | 3450 | Elementary | Opposite rounding lifts 28938 integer cases. Red splits 23 and 46 at once. |
| `r27_onesplit.py` | 2596 | Elementary | Opposite rounding lifts 28938 integer cases. Red splits 23 and 46 at once. |
| `r27_padcount.json` | 1763 | Internal exact rational | Scalar padding polynomial and translated patch assumptions |
| `r27_padcount.md` | 5380 | Internal exact rational | Scalar padding polynomial and translated patch assumptions |
| `r27_padcount.py` | 2076 | Internal exact rational | Scalar padding polynomial and translated patch assumptions |
| `r27_padstrip.json` | 721 | Internal exact rational | Uncapped interior census, R26 strip pairing |
| `r27_padstrip.py` | 1532 | Internal exact rational | Uncapped interior census, R26 strip pairing |
| `r27_pathcharge.json` | 3927 | Internal exact rational | Nonnegative signed cubic, tagged strip, R26 full two-transfer paths |
| `r27_pathcharge.py` | 2946 | Internal exact rational | Nonnegative signed cubic, tagged strip, R26 full two-transfer paths |
| `r27_pouly_master_identity_exact.json` | 969 |  |  |
| `r27_pouly_master_identity_verify.py` | 18756 |  |  |
| `r27_pouly_noch_n35_exact.json` | 132409 |  |  |
| `r27_pouly_noch_n35_verify.py` | 9044 |  |  |
| `r27_ratio.json` | 2370 | Internal exact rational | Signed cubic ratio integral and R26 029 path allowances |
| `r27_ratio.py` | 2608 | Internal exact rational | Signed cubic ratio integral and R26 029 path allowances |
| `r27_rime_continuum_cos2_t2.json` | 3831 |  |  |
| `r27_rime_continuum_cos2_t2_cert.py` | 62632 |  |  |
| `r27_rough7_3mode_unbounded_exact.json` | 487 |  |  |
| `r27_rough7_3mode_unbounded_verify.py` | 12993 |  |  |
| `r27_rough9_3mode_exact.json` | 482 |  |  |
| `r27_rough9_3mode_verify.py` | 9674 |  |  |
| `r27_rough9_pouly2_prime_cert.json` | 3347 |  |  |
| `r27_rough9_pouly2_prime_cert.py` | 23667 |  |  |
| `r27_rough_2mode_cosine` | 11106 | Unconditional (Lichtman 2025 benchmark M=336447/100000) | Round 27 zero-float 2-mode cosine-Mobius g(s)=4 cos(u) sin^2(u) rough-sector prime theorem (t=6..14): clear... |
| `r27_rough_2mode_cosine_verify` | 41110 | Unconditional | Standalone python3 -I zero-float verifier for r27_rough_2mode_cosine.json. |
| `r27_rough_3mode_k3kill` | 8096 | Unconditional (Lichtman 2025 benchmark M=336447/100000, Island 3 rough-9 Beta... | Round 27 zero-float 3-mode k=3-annihilator g_3=2cos(u)-cos(3u)-cos(5u)=4cos(u)cos^2(pi*s) on rough-t (t=5..... |
| `r27_rough_3mode_k3kill_verify` | 36671 | Unconditional | Standalone python3 -I zero-float verifier for upgraded r27_rough_3mode_k3kill.json (t=5..12, exact m_5_unbal). |
| `r27_rough_3mode_persist` | 4752 | Unconditional (Lichtman 2025 benchmark M=336447/100000) | Round 27 4th zero-float cert: full-continuum-persistent 3-mode g_541=5cos(u)-4cos(3u)-cos(5u)=3g_2+g_3 on t... |
| `r27_rough_3mode_persist_verify` | 32790 | Unconditional | Standalone python3 -I zero-float verifier for r27_rough_3mode_persist.json. |
| `r27_sharedfreq.json` | 39489 | Elementary exact arithmetic + R26 cell prices | R27 common frequency tower, low sign laws and tiny lifts below total 3/4 |
| `r27_sharedfreq.md` | 5416 | Elementary exact arithmetic + R26 cell prices | R27 common frequency tower, low sign laws and tiny lifts below total 3/4 |
| `r27_sharedfreq.py` | 5086 | Elementary exact arithmetic + R26 cell prices | R27 common frequency tower, low sign laws and tiny lifts below total 3/4 |
| `r27_sign64.json` | 2003 | Elementary | Enumerate every deterministic negative mask. No improvement on cells 5 and 11, saving 32/3 on cell 10. |
| `r27_sign64.py` | 1210 | Elementary | Enumerate every deterministic negative mask. No improvement on cells 5 and 11, saving 32/3 on cell 10. |
| `r27_spare.json` | 943 | Elementary | Deleted-unit identity and proper sign lifts. 4097 finite cost 275 and three red controls. |
| `r27_spare.md` | 6333 | Elementary | Deleted-unit identity and proper sign lifts. 4097 finite cost 275 and three red controls. |
| `r27_spare.py` | 2139 | Elementary | Deleted-unit identity and proper sign lifts. 4097 finite cost 275 and three red controls. |
| `r27_threefill.json` | 1314 | Internal exact rational | Signed cycle pairs through half, sublinear cap, tagged strip |
| `r27_threefill.py` | 2103 | Internal exact rational | Signed cycle pairs through half, sublinear cap, tagged strip |
| `r27_tower.json` | 864 | Elementary | Odd divisibility tower, iterated negative frequencies, finite 4097 gate and five-part low-only red. |
| `r27_tower.md` | 8506 | Elementary | Odd divisibility tower, iterated negative frequencies, finite 4097 gate and five-part low-only red. |
| `r27_tower.py` | 1873 | Elementary | Odd divisibility tower, iterated negative frequencies, finite 4097 gate and five-part low-only red. |
| `r27_two_smallest_cert.json` | 16949 |  |  |
| `r27_two_smallest_cert.py` | 4872 |  |  |
| `r27_two_smallest_cert_n39.json` | 23710 |  |  |
| `r27_twocopies.json` | 859 | Internal exact rational | Cap four parity-additive interior census, tagged rough completions |
| `r27_twocopies.py` | 1376 | Internal exact rational | Cap four parity-additive interior census, tagged rough completions |
| `r27_twoscale.json` | 4934 | Elementary | Two size classes force essential upper limit one. Exact 2049 witness and 97 interval checks, two controls. |
| `r27_twoscale.md` | 5853 | Elementary | Two size classes force essential upper limit one. Exact 2049 witness and 97 interval checks, two controls. |
| `r27_twoscale.py` | 1657 | Elementary | Two size classes force essential upper limit one. Exact 2049 witness and 97 interval checks, two controls. |
| `r27_twosplit.json` | 35798 | Elementary | Nearest rounding cover, 1125467 local rows. Red replaces the second split by 25. |
| `r27_twosplit.md` | 3836 | Elementary | Nearest rounding cover, 1125467 local rows. Red replaces the second split by 25. |
| `r27_twosplit.py` | 2460 | Elementary | Nearest rounding cover, 1125467 local rows. Red replaces the second split by 25. |
| `r27_xi32_rough9_uncapped` | 3191 | Unconditional (34x+ upgrade over Round 26 Xi_49 P(9,inf)>=0.005850) | Round 27 zero-float rough-9 uncapped (M=INF) 2-mode (R_1, R_3) depth-<=2 theorems Xi_32 (P(9,inf)>=+0.203 >... |
| `r27_xi32_rough9_uncapped_verify` | 21419 | Unconditional | Standalone python3 -I zero-float verifier for r27_xi32_rough9_uncapped.json. |
| `r27inkfive.json` | 1077 | Elementary rational | Dirichlet moments, Cauchy positive part, five possible giants |
| `r27inkfive.py` | 2527 | Elementary rational | Dirichlet moments, Cauchy positive part, five possible giants |
| `r27inksine.json` | 228 | elementary | Sine ratio and rational secant integration |
| `r27inksine.py` | 791 | elementary | Sine ratio and rational secant integration |
| `r28_absorb.json` | 1501 | Internal exact rational | Nonnegative nested signed cubic strip |
| `r28_absorb.md` | 3504 | Internal exact rational | Nonnegative nested signed cubic strip |
| `r28_absorb.py` | 2210 | Internal exact rational | Nonnegative nested signed cubic strip |
| `r28_band.json` | 2758 | Exact arithmetic and Poisson summation | First 180 harmonics at lengths 7,9,11,13 |
| `r28_band.py` | 4388 | Exact arithmetic and Poisson summation | First 180 harmonics at lengths 7,9,11,13 |
| `r28_both.json` | 772 | Elementary | Exact two-budget criterion by uniform mixing. Includes an explicit failing two-weight direction. |
| `r28_both.md` | 4708 | Elementary | Exact two-budget criterion by uniform mixing. Includes an explicit failing two-weight direction. |
| `r28_both.py` | 1600 | Elementary | Exact two-budget criterion by uniform mixing. Includes an explicit failing two-weight direction. |
| `r28_c5.json` | 1783 | Elementary exact polynomial arithmetic | Full simplex, four-mode c=19,-21,4,-2, k=5 positive charge only |
| `r28_c5.md` | 6656 | Exact elementary bounds with explicit external tail | Four modes, full continuum. U76 tail conditional |
| `r28_c5.py` | 5873 | Elementary exact polynomial arithmetic | Full simplex, four-mode c=19,-21,4,-2, k=5 positive charge only |
| `r28_chorus_730.json` | 85349 | Rational dual certificates, R26 prices and R27 tower transfer | Common low sign laws, nonnegative prime-free parity projection and tiny lifts below .730 |
| `r28_chorus_730.md` | 5261 | Rational dual certificates, R26 prices and R27 tower transfer | Common low sign laws, nonnegative prime-free parity projection and tiny lifts below .730 |
| `r28_chorus_730.py` | 6664 | Rational dual certificates, R26 prices and R27 tower transfer | Common low sign laws, nonnegative prime-free parity projection and tiny lifts below .730 |
| `r28_chorus_731.json` | 41025 | Exact rational low sign duals plus R26 prices and R27 tower | Nonnegative prime-free half parity projection, common low laws, tiny lifts below total .731 |
| `r28_chorus_731.md` | 5159 | Exact rational low sign duals plus R26 prices and R27 tower | Nonnegative prime-free half parity projection, common low laws, tiny lifts below total .731 |
| `r28_chorus_731.py` | 4748 | Exact rational low sign duals plus R26 prices and R27 tower | Nonnegative prime-free half parity projection, common low laws, tiny lifts below total .731 |
| `r28_chorus_fan.json` | 132730 | Elementary rational LP plus R26 prices | Generic finite families sharing one four-entry core, low sign laws, independent multiplicative tiny padding. |
| `r28_chorus_fan.md` | 4760 | Elementary rational LP plus R26 prices | Generic finite families sharing one four-entry core, low sign laws, independent multiplicative tiny padding. |
| `r28_chorus_fan.py` | 5993 | Elementary rational LP plus R26 prices | Generic finite families sharing one four-entry core, low sign laws, independent multiplicative tiny padding. |
| `r28_chorus_lag.json` | 6113 | Elementary analysis, rational replay | Nonnegative continuum half projection with tiny sign laws and nonnegative all-negative coefficients, withou... |
| `r28_chorus_lag.md` | 7024 | Elementary analysis, rational replay | Nonnegative continuum half projection with tiny sign laws and nonnegative all-negative coefficients, withou... |
| `r28_chorus_lag.py` | 2769 | Elementary analysis, rational replay | Nonnegative continuum half projection with tiny sign laws and nonnegative all-negative coefficients, withou... |
| `r28_chorus_merger.json` | 48171 | Elementary plus R26 chamber prices | Independent local half projections with and without low signs, optional multiplicative tiny padding. |
| `r28_chorus_merger.md` | 5186 | Elementary plus R26 chamber prices | Independent local half projections with and without low signs, optional multiplicative tiny padding. |
| `r28_chorus_merger.py` | 3775 | Elementary plus R26 chamber prices | Independent local half projections with and without low signs, optional multiplicative tiny padding. |
| `r28_chorus_mixed.json` | 4900 | Elementary plus R26 chamber prices | Nonnegative half projection with padded coefficients through order seven, singleton and triple bounds. |
| `r28_chorus_mixed.md` | 6071 | Elementary plus R26 chamber prices | Nonnegative half projection with padded coefficients through order seven, singleton and triple bounds. |
| `r28_chorus_mixed.py` | 3607 | Elementary plus R26 chamber prices | Nonnegative half projection with padded coefficients through order seven, singleton and triple bounds. |
| `r28_chorus_oneway.json` | 2871 | Elementary plus R26 chamber prices | Nonnegative half projection with one-sided bounds on tiny-padded c through arity four. |
| `r28_chorus_oneway.md` | 4162 | Elementary plus R26 chamber prices | Nonnegative half projection with one-sided bounds on tiny-padded c through arity four. |
| `r28_chorus_oneway.py` | 3962 | Elementary plus R26 chamber prices | Nonnegative half projection with one-sided bounds on tiny-padded c through arity four. |
| `r28_chorus_pair.json` | 19337 | Elementary rational LP plus convex integration | Two common four-entry completions sharing every low block, with optional finite sign laws. |
| `r28_chorus_pair.md` | 5007 | Elementary rational LP plus convex integration | Two common four-entry completions sharing every low block, with optional finite sign laws. |
| `r28_chorus_pair.py` | 5288 | Elementary rational LP plus convex integration | Two common four-entry completions sharing every low block, with optional finite sign laws. |
| `r28_chorus_sentinel.json` | 2177 | Elementary using R28 cycle cancellation and interpolation | Nonnegative half projection with low sign laws only for tiny parts. Global cap also uses mixed pair compari... |
| `r28_chorus_sentinel.md` | 7239 | Elementary using R28 cycle cancellation and interpolation | Nonnegative half projection with low sign laws only for tiny parts. Global cap also uses mixed pair compari... |
| `r28_chorus_sentinel.py` | 2941 | Elementary using R28 cycle cancellation and interpolation | Nonnegative half projection with low sign laws only for tiny parts. Global cap also uses mixed pair compari... |
| `r28_chorus_sharp.json` | 6870 | Elementary exact affine and algebraic root bounds | Cell 10 shared low sign laws and stable padding at arbitrary means in [.5201,1] |
| `r28_chorus_sharp.md` | 4583 | Elementary exact affine and algebraic root bounds | Cell 10 shared low sign laws and stable padding at arbitrary means in [.5201,1] |
| `r28_chorus_sharp.py` | 3648 | Elementary exact affine and algebraic root bounds | Cell 10 shared low sign laws and stable padding at arbitrary means in [.5201,1] |
| `r28_chorus_two.json` | 4886 | Elementary exact subset sums and affine interpolation | Cell 10 local sign laws, two frequencies, stable tiny padding and all macro coarsenings |
| `r28_chorus_two.md` | 3923 | Elementary exact subset sums and affine interpolation | Cell 10 local sign laws, two frequencies, stable tiny padding and all macro coarsenings |
| `r28_chorus_two.py` | 3290 | Elementary exact subset sums and affine interpolation | Cell 10 local sign laws, two frequencies, stable tiny padding and all macro coarsenings |
| `r28_corner.json` | 6414 | Elementary | Sharp density 2/z through all macro mergers. Both integrated H and G negative. |
| `r28_corner.md` | 4374 | Elementary | Sharp density 2/z through all macro mergers. Both integrated H and G negative. |
| `r28_corner.py` | 3561 | Elementary | Sharp density 2/z through all macro mergers. Both integrated H and G negative. |
| `r28_cycles.json` | 319 | Elementary | Permutation-cycle averaging cancels long truncations. General analytic proof plus finite checks. |
| `r28_cycles.md` | 10166 | Elementary | Permutation-cycle averaging cancels long truncations. General analytic proof plus finite checks. |
| `r28_cycles.py` | 2524 | Elementary | Permutation-cycle averaging cancels long truncations. General analytic proof plus finite checks. |
| `r28_depress.json` | 1327 | Internal exact rational | Finite rough sector, conditional one-sided spectral input |
| `r28_depress.md` | 4509 | Internal exact rational | Finite rough sector, conditional one-sided spectral input |
| `r28_depress.py` | 1107 | Internal exact rational | Finite rough sector, conditional one-sided spectral input |
| `r28_depth3_cert_n31.json` | 15895 |  |  |
| `r28_depth3_cert_n35.json` | 24731 |  |  |
| `r28_depth3_cert_n39.json` | 36575 |  |  |
| `r28_depth4_cert_n31.json` | 19458 |  |  |
| `r28_depth4_cert_n35.json` | 31745 |  |  |
| `r28_depth4_cert_n39.json` | 49435 |  |  |
| `r28_depth4_cert_n43.json` | 74285 |  |  |
| `r28_depth5_cert_n39.json` | 60535 |  |  |
| `r28_depth99_cert_n31.json` | 26688 |  |  |
| `r28_depth99_cert_n35.json` | 49624 |  |  |
| `r28_depth99_cert_n39.json` | 89233 |  |  |
| `r28_depth_ruiz_gen.py` | 2251 |  |  |
| `r28_dilate.md` | 6953 | Elementary analysis | Full simplex, finite cap, projected Pouly inequality |
| `r28_dilation.json` | 1436 | Internal exact rational and elementary analysis | Full simplex Type I, length-dependent envelope and one spectral gap |
| `r28_dilation.md` | 7232 | Internal exact rational and elementary analysis | Full simplex Type I, length-dependent envelope and one spectral gap |
| `r28_dilation.py` | 1276 | Internal exact rational and elementary analysis | Full simplex Type I, length-dependent envelope and one spectral gap |
| `r28_discrete.json` | 553 | Elementary exact arithmetic and analysis | Full continuum Type I and four-mode projection. No rough cut. |
| `r28_discrete.md` | 9404 | Elementary exact arithmetic and analysis | Full continuum Type I and four-mode projection. No rough cut. |
| `r28_discrete.py` | 2118 | Elementary exact arithmetic and analysis | Full continuum Type I and four-mode projection. No rough cut. |
| `r28_energy.json` | 967 | Elementary analysis and rational checks | Full simplex, weighted energy and one signed projection |
| `r28_energy.md` | 3613 | Elementary analysis and rational checks | Full simplex, weighted energy and one signed projection |
| `r28_energy.py` | 973 | Elementary analysis and rational checks | Full simplex, weighted energy and one signed projection |
| `r28_fixedwidth.json` | 59305 | Internal exact rational and elementary analysis | Full simplex Type I, fixed width, length envelope and one spectral gap |
| `r28_fixedwidth.md` | 7853 | Internal exact rational and elementary analysis | Full simplex Type I, fixed width, length envelope and one spectral gap |
| `r28_fixedwidth.py` | 1589 | Internal exact rational and elementary analysis | Full simplex Type I, fixed width, length envelope and one spectral gap |
| `r28_fraction.json` | 7484 | Elementary | Finite-power logarithmic convexity accounts for omitted and repeated positions |
| `r28_fraction.md` | 5222 | Elementary | Finite-power logarithmic convexity accounts for omitted and repeated positions |
| `r28_fraction.py` | 1760 | Elementary | Finite-power logarithmic convexity accounts for omitted and repeated positions |
| `r28_hahn.json` | 1468 | Elementary | Sublinear batch obstruction via direct Hahn recurrence energy |
| `r28_hahn.md` | 4403 | Elementary | Sublinear batch obstruction via direct Hahn recurrence energy |
| `r28_hahn.py` | 1869 | Elementary | Sublinear batch obstruction via direct Hahn recurrence energy |
| `r28_half.json` | 512 | Elementary | Free part with cycle cancellation and one-sided finite differences forces cap two. Analytic theorem plus fi... |
| `r28_half.md` | 8432 | Elementary | Free part with cycle cancellation and one-sided finite differences forces cap two. Analytic theorem plus fi... |
| `r28_half.py` | 2926 | Elementary | Free part with cycle cancellation and one-sided finite differences forces cap two. Analytic theorem plus fi... |
| `r28_halfband.json` | 39609 | Internal exact rational | Rough sector Type I, one-sided spectral gap |
| `r28_halfband.md` | 3336 | Internal exact rational | Rough sector Type I, one-sided spectral gap |
| `r28_halfband.py` | 2478 | Internal exact rational | Rough sector Type I, one-sided spectral gap |
| `r28_ink_joint.json` | 9286 | elementary | Replaces withdrawn r27_ink7 assembly. Run python3 -I r28_ink_joint.py. Scalar --red tests 1300. |
| `r28_ink_joint.md` | 2003 | elementary | Replaces withdrawn r27_ink7 assembly. Run python3 -I r28_ink_joint.py. Scalar --red tests 1300. |
| `r28_ink_joint.py` | 1516 | elementary | Replaces withdrawn r27_ink7 assembly. Run python3 -I r28_ink_joint.py. Scalar --red tests 1300. |
| `r28_ink_layer.json` | 640 | elementary | Signed layer curvature. python3 -I r28_ink_layer.py, --red demands C7 below .0002. |
| `r28_ink_layer.py` | 1911 |  |  |
| `r28_laplace.json` | 3439 | Elementary exact rational replay | All odd lengths, four-mode tail u>=U>=76 |
| `r28_laplace.md` | 3962 | Elementary exact rational replay | All odd lengths, four-mode tail u>=U>=76 |
| `r28_laplace.py` | 2003 | Elementary exact rational replay | All odd lengths, four-mode tail u>=U>=76 |
| `r28_linear.json` | 126272 | Internal exact rational | Rough sector Type I, one-sided spectral gap |
| `r28_linear.md` | 6630 | Internal exact rational | Rough sector Type I, one-sided spectral gap |
| `r28_linear.py` | 2319 | Internal exact rational | Rough sector Type I, one-sided spectral gap |
| `r28_more.json` | 3364 | Exact elementary analysis, integer replay | Full continuum, 4 modes, harmonic split 180/244 |
| `r28_more.py` | 4429 | Exact elementary analysis, integer replay | Full continuum, 4 modes, harmonic split 180/244 |
| `r28_move.json` | 2597 | Internal exact rational | Nonnegative nested signed cubic strip |
| `r28_move.md` | 3425 | Internal exact rational | Nonnegative nested signed cubic strip |
| `r28_move.py` | 2926 | Internal exact rational | Nonnegative nested signed cubic strip |
| `r28_moving.json` | 10359 | Elementary | Sharp density via 824 X+57 P0<=6651 and quartic tangent. Two atoms attain, all 203 partitions. |
| `r28_moving.md` | 4785 | Elementary | Sharp density via 824 X+57 P0<=6651 and quartic tangent. Two atoms attain, all 203 partitions. |
| `r28_moving.py` | 4461 | Elementary | Sharp density via 824 X+57 P0<=6651 and quartic tangent. Two atoms attain, all 203 partitions. |
| `r28_pouly4_b7plus_zero_float_cert.json` | 2625 |  |  |
| `r28_pouly4_b7plus_zero_float_cert.md` | 4962 |  |  |
| `r28_pouly4_b7plus_zero_float_cert.py` | 48786 |  |  |
| `r28_pouly4_continuum_prime_cert.json` | 2148 |  |  |
| `r28_pouly4_continuum_prime_cert.py` | 25613 |  |  |
| `r28_pouly_n37_n39_crossing_exact.json` | 236705 |  |  |
| `r28_pouly_n37_n39_crossing_verify.py` | 10390 |  |  |
| `r28_power.json` | 857 | Elementary | Two-count growth inequality removes summability and auxiliary blocks from the exact-half cap theorem |
| `r28_power.md` | 6643 | Elementary | Two-count growth inequality removes summability and auxiliary blocks from the exact-half cap theorem |
| `r28_power.py` | 2149 | Elementary | Two-count growth inequality removes summability and auxiliary blocks from the exact-half cap theorem |
| `r28_predict.json` | 1152 | Elementary | Predictive ratio obstruction and noncommuting-limit control |
| `r28_predict.md` | 5378 | Elementary | Predictive ratio obstruction and noncommuting-limit control |
| `r28_predict.py` | 1341 | Elementary | Predictive ratio obstruction and noncommuting-limit control |
| `r28_private.json` | 752 | Elementary | Cap two from restricted second moments, strict separation from ordinary low sign laws, finite variance cont... |
| `r28_private.md` | 6792 | Elementary | Cap two from restricted second moments, strict separation from ordinary low sign laws, finite variance cont... |
| `r28_private.py` | 1519 | Elementary | Cap two from restricted second moments, strict separation from ordinary low sign laws, finite variance cont... |
| `r28_profiles.json` | 523 | Elementary | Exact profile criterion via comparable positions and lighter tail, sparse dyadic fourth-power estimate |
| `r28_profiles.md` | 5717 | Elementary | Exact profile criterion via comparable positions and lighter tail, sparse dyadic fourth-power estimate |
| `r28_profiles.py` | 1554 | Elementary | Exact profile criterion via comparable positions and lighter tail, sparse dyadic fourth-power estimate |
| `r28_protected.json` | 1189 | Internal exact rational | Nonnegative nested signed cubic strip |
| `r28_protected.md` | 2129 | Internal exact rational | Nonnegative nested signed cubic strip |
| `r28_protected.py` | 1771 | Internal exact rational | Nonnegative nested signed cubic strip |
| `r28_rectangle.json` | 4056 | Internal exact rational | Nonnegative nested signed cubic strip |
| `r28_rectangle.md` | 3613 | Internal exact rational | Nonnegative nested signed cubic strip |
| `r28_rectangle.py` | 2910 | Internal exact rational | Nonnegative nested signed cubic strip |
| `r28_relax.json` | 4402 | Internal exact rational | Scalar quartic relaxations and local matching hypotheses |
| `r28_relax.md` | 3016 | Internal exact rational | Scalar quartic relaxations and local matching hypotheses |
| `r28_relax.py` | 2474 | Internal exact rational | Scalar quartic relaxations and local matching hypotheses |
| `r28_rescue.json` | 646 | Exact arithmetic. U76 tail external for rescue | Four modes 19,-21,4,-2. Full continuum, conditional aggregate |
| `r28_rescue.py` | 1621 | Exact arithmetic. U76 tail external for rescue | Four modes 19,-21,4,-2. Full continuum, conditional aggregate |
| `r28_rime_continuum_j2_j3_t2.json` | 13522 |  |  |
| `r28_rime_continuum_j2_j3_t2_cert.py` | 92830 |  |  |
| `r28_rime_continuum_narrow_1_4_1_3.json` | 5756 |  |  |
| `r28_rime_continuum_narrow_1_4_1_3_cert.py` | 66979 |  |  |
| `r28_rime_multimode_rescue.json` | 870227 |  |  |
| `r28_rime_multimode_rescue_cert.py` | 16981 |  |  |
| `r28_rough10_4mode_inf.json` | 4877 |  |  |
| `r28_rough10_4mode_inf_verify.py` | 30542 |  |  |
| `r28_rough12_7mode_inf.json` | 6151 |  |  |
| `r28_rough12_7mode_inf_verify.py` | 33111 |  |  |
| `r28_rough7_rough9_g3_v2_exact.json` | 873 |  |  |
| `r28_rough7_rough9_g3_v2_verify.py` | 20965 |  |  |
| `r28_rough9_5mode_inf` | 3368 | Elementary / Pure Analysis (zero external number-theoretic inputs) | Round 28 FLAGSHIP zero-float cert: M_crit(9) = INF (a>=0 ONLY!) for g_5*=(-11,30,-32,18,-5): Delta_3^(9) <=... |
| `r28_rough9_5mode_inf.json` | 3368 |  |  |
| `r28_rough9_5mode_inf_verify` | 30570 | Elementary / Pure Analysis | Standalone python3 -I zero-float verifier for r28_rough9_5mode_inf.json (<5s, O(h^2) trapezoidal + hypersim... |
| `r28_rough9_5mode_inf_verify.py` | 30570 |  |  |
| `r28_routes.json` | 2045 | Internal exact rational | Nonnegative nested signed cubic strip |
| `r28_routes.md` | 4108 | Internal exact rational | Nonnegative nested signed cubic strip |
| `r28_routes.py` | 2304 | Internal exact rational | Nonnegative nested signed cubic strip |
| `r28_samples.json` | 4707 | Exact arithmetic, sampled Volterra bound | Remaining odd charges at harmonics 1..6000 |
| `r28_samples.py` | 2667 | Exact arithmetic, sampled Volterra bound | Remaining odd charges at harmonics 1..6000 |
| `r28_signed.json` | 224 | Exact arithmetic. U76 tail external for rescue | Four modes 19,-21,4,-2. Full continuum, conditional aggregate |
| `r28_signed.py` | 2152 | Exact arithmetic. U76 tail external for rescue | Four modes 19,-21,4,-2. Full continuum, conditional aggregate |
| `r28_singlemerge.json` | 3790 | Elementary | R26 weights and R27 tower. Chamber 10 alone uses mergers. 160 degree-four controls. |
| `r28_singlemerge.md` | 4363 | Elementary | R26 weights and R27 tower. Chamber 10 alone uses mergers. 160 degree-four controls. |
| `r28_singlemerge.py` | 3104 | Elementary | R26 weights and R27 tower. Chamber 10 alone uses mergers. 160 degree-four controls. |
| `r28_slots.json` | 2594 | Elementary | Sharp light-slot threshold for two-weight variance and exact diagonal charges |
| `r28_slots.md` | 3299 | Elementary | Sharp light-slot threshold for two-weight variance and exact diagonal charges |
| `r28_slots.py` | 1603 | Elementary | Sharp light-slot threshold for two-weight variance and exact diagonal charges |
| `r28_split.json` | 4719 | Exact elementary analysis, integer replay | Full continuum, 4 modes, harmonic split 180/244 |
| `r28_split.py` | 2689 | Exact elementary analysis, integer replay | Full continuum, 4 modes, harmonic split 180/244 |
| `r28_strips.json` | 19700 | Internal exact rational | Nonnegative nested signed cubic strip |
| `r28_strips.md` | 2898 | Internal exact rational | Nonnegative nested signed cubic strip |
| `r28_strips.py` | 2371 | Internal exact rational | Nonnegative nested signed cubic strip |
| `r28_third.json` | 497 | Exact arithmetic. U76 tail external for rescue | Four modes 19,-21,4,-2. Full continuum, conditional aggregate |
| `r28_third.py` | 2532 | Exact arithmetic. U76 tail external for rescue | Four modes 19,-21,4,-2. Full continuum, conditional aggregate |
| `r28_tight.json` | 355 | Exact elementary analysis, integer replay | Full continuum, 4 modes, harmonic split 180/244 |
| `r28_tight.md` | 1730 | Exact integer enclosures | 4 modes, full simplex, conditional projected inequality |
| `r28_tight.py` | 1458 | Exact elementary analysis, integer replay | Full continuum, 4 modes, harmonic split 180/244 |
| `r28_triangle.json` | 501 | Exact elementary analysis, integer replay | Full continuum, 4 modes, harmonic split 180/244 |
| `r28_triangle.py` | 2533 | Exact elementary analysis, integer replay | Full continuum, 4 modes, harmonic split 180/244 |
| `r28_uniform.json` | 2161 | Elementary | Sharp unbounded-ratio criterion, all-arity counterexample on 255 chamber for every bounded ratio |
| `r28_uniform.md` | 6852 | Elementary | Sharp unbounded-ratio criterion, all-arity counterexample on 255 chamber for every bounded ratio |
| `r28_uniform.py` | 2405 | Elementary | Sharp unbounded-ratio criterion, all-arity counterexample on 255 chamber for every bounded ratio |
| `r29_ballot.json` | 7513 | Elementary rational arithmetic | Checks deletion and integration of a small-coordinate envelope at J=1..7 and m=1..8. Continuous bounds in r... |
| `r29_ballot.py` | 2600 | Elementary rational arithmetic | Checks deletion and integration of a small-coordinate envelope at J=1..7 and m=1..8. Continuous bounds in r... |
| `r29_detached.json` | 6005 | Elementary | Appendix A.11. Exact birth of three positive components, degree 40 five-part comparison and bounds above 2.... |
| `r29_detached.md` | 4166 | Elementary | Appendix A.11. Exact birth of three positive components, degree 40 five-part comparison and bounds above 2.... |
| `r29_detached.py` | 6534 | Elementary | Appendix A.11. Exact birth of three positive components, degree 40 five-part comparison and bounds above 2.... |
| `r29_detached_c5.json` | 1846 | Elementary | Appendix A.11. Exact birth of three positive components, degree 40 five-part comparison and bounds above 2.... |
| `r29_detached_c5.py` | 1461 | Elementary | Appendix A.11. Exact birth of three positive components, degree 40 five-part comparison and bounds above 2.... |
| `r29_detached_c5_original.json` | 1831 | Elementary | Appendix A.11. Exact birth of three positive components, degree 40 five-part comparison and bounds above 2.... |
| `r29_doubleballot.json` | 27921 | Elementary rational arithmetic | 72 finite checks of the second bridge comparison. General integral argument in r29-doubleballot.md. |
| `r29_doubleballot.py` | 3008 | Elementary rational arithmetic | 72 finite checks of the second bridge comparison. General integral argument in r29-doubleballot.md. |
| `r29_drop.json` | 316 | Elementary | Deleting any length from 2,3,4 fails this pricing test even if all higher costs vanish. |
| `r29_drop.md` | 2243 | Elementary | Deleting any length from 2,3,4 fails this pricing test even if all higher costs vanish. |
| `r29_drop.py` | 1915 | Elementary | Deleting any length from 2,3,4 fails this pricing test even if all higher costs vanish. |
| `r29_eight.json` | 530 | Elementary exact arithmetic | Rational margins for f<8t. Omitting the parity pairing fails the bound. |
| `r29_eight.py` | 1993 | Elementary exact arithmetic | Rational margins for f<8t. Omitting the parity pairing fails the bound. |
| `r29_four_lengths.json` | 1438 | Elementary arithmetic | Two-mode signed and square-mean replay. Inputs from r28_discrete.py. --red raises 1.18 to 1.19. |
| `r29_four_lengths.py` | 7758 | Elementary arithmetic | Two-mode signed and square-mean replay. Inputs from r28_discrete.py. --red raises 1.18 to 1.19. |
| `r29_four_rough.json` | 570 | Elementary arithmetic | Input 1.18, 0.70604 from four lengths. Negative control 1/179 fails rounded budget. |
| `r29_four_rough.py` | 1843 | Elementary arithmetic | Input 1.18, 0.70604 from four lengths. Negative control 1/179 fails rounded budget. |
| `r29_interpolate.json` | 782 | Elementary rational arithmetic | Power 233/20 with two subset-sum projections and gap two. Scalar checks only. |
| `r29_interpolate.py` | 1951 | Elementary rational arithmetic | Power 233/20 with two subset-sum projections and gap two. Scalar checks only. |
| `r29_isolate.json` | 11636 | Elementary rational arithmetic | Sampled odd sizes through 101, rational two-row corner checks. General lower bound in r29-isolate.md. |
| `r29_isolate.py` | 2371 | Elementary rational arithmetic | Sampled odd sizes through 101, rational two-row corner checks. General lower bound in r29-isolate.md. |
| `r29_lengths.json` | 913 | Elementary rational arithmetic | B.5 separated-length exponents at r=9/17, s=581/50. Integral bounds and optimization on paper. |
| `r29_lengths.py` | 1934 | Elementary rational arithmetic | B.5 separated-length exponents at r=9/17, s=581/50. Integral bounds and optimization on paper. |
| `r29_marked_bias.json` | 2387 | Elementary | Paper 06 Appendix A.5, dyadic triple scalar checks and exact n=8192 construction |
| `r29_marked_bias.py` | 2941 | Elementary | Paper 06 Appendix A.5, dyadic triple scalar checks and exact n=8192 construction |
| `r29_marked_tent.json` | 15185 | Elementary | Paper 06 Appendix A.5, half tent and centered Gram identity through n=16, logarithmic upper bounds at n=8192 |
| `r29_marked_tent.py` | 2932 | Elementary | Paper 06 Appendix A.5, half tent and centered Gram identity through n=16, logarithmic upper bounds at n=8192 |
| `r29_minimum.json` | 633 | Elementary arithmetic | Complementary masses. The unrestricted reference density fails the same estimate. |
| `r29_minimum.py` | 1771 | Elementary arithmetic | Complementary masses. The unrestricted reference density fails the same estimate. |
| `r29_oddrates.json` | 4247 | Elementary rational arithmetic | Appendix B.6. Exact sign margins and finite odd-rate partial fractions through n=32. General proof and inte... |
| `r29_oddrates.py` | 1901 | Elementary rational arithmetic | Appendix B.6. Exact sign margins and finite odd-rate partial fractions through n=32. General proof and inte... |
| `r29_quotient.json` | 655 | Elementary rational arithmetic | Binomial mean and decay threshold only. Matching integral bounds on paper. |
| `r29_quotient.py` | 1659 | Elementary rational arithmetic | Binomial mean and decay threshold only. Matching integral bounds on paper. |
| `r29_screen.json` | 926 | Elementary | Appendix B.2 Laplace tail, two-mode shift-two model |
| `r29_screen.md` | 3939 | Elementary | Appendix B.2 Laplace tail, two-mode shift-two model |
| `r29_screen.py` | 3901 | Elementary | Appendix B.2 Laplace tail, two-mode shift-two model |
| `r29_seven_lengths.json` | 995 | Elementary arithmetic | Motohashi and analytic estimates on paper. Imports free C <= 0.258143. --red .92 fails. |
| `r29_seven_lengths.py` | 2460 | Elementary arithmetic | Motohashi and analytic estimates on paper. Imports free C <= 0.258143. --red .92 fails. |
| `r29_strip.json` | 277 | Elementary rational arithmetic | Checks constants only for the strip width obstruction. Analytic estimates in draft r29-strip.md. |
| `r29_strip.py` | 1589 | Elementary rational arithmetic | Checks constants only for the strip width obstruction. Analytic estimates in draft r29-strip.md. |
| `r29_three_cut.json` | 232 | Elementary | Optional cutoff 1/10000 on lengths 2,3,4. Conditional margin .00108006. |
| `r29_three_cut.py` | 913 | Elementary | Optional cutoff 1/10000 on lengths 2,3,4. Conditional margin .00108006. |
| `r29_three_fifth.json` | 1391 | Elementary | Shift two. Three lengths, no rough cut or Type II band. Conditional margin 0.00272006. |
| `r29_three_fifth.py` | 1021 | Elementary | Shift two. Three lengths, no rough cut or Type II band. Conditional margin 0.00272006. |
| `r29_three_lengths.json` | 534 | Elementary | Shift two. Three lengths, no rough cut or Type II band. Conditional margin 0.00272006. |
| `r29_three_lengths.md` | 3595 | Elementary | Shift two. Three lengths, no rough cut or Type II band. Conditional margin 0.00272006. |
| `r29_three_lengths.py` | 2011 | Elementary | Shift two. Three lengths, no rough cut or Type II band. Conditional margin 0.00272006. |
| `r29_three_more.json` | 3334 | Elementary | Shift two. Three lengths, no rough cut or Type II band. Conditional margin 0.00272006. |
| `r29_three_more.py` | 999 | Elementary | Shift two. Three lengths, no rough cut or Type II band. Conditional margin 0.00272006. |
| `r29_three_rough.json` | 1646 | Elementary enclosures and Paper 06 shifted composite bound | Cutoff 1/4000 and obstruction at 1/3750 under independent cap four. |
| `r29_three_rough.md` | 4480 | Elementary enclosures and Paper 06 shifted composite bound | Cutoff 1/4000 and obstruction at 1/3750 under independent cap four. |
| `r29_three_rough.py` | 2851 | Elementary enclosures and Paper 06 shifted composite bound | Cutoff 1/4000 and obstruction at 1/3750 under independent cap four. |
| `r29_three_split.json` | 4486 | Elementary | Shift two. Three lengths, no rough cut or Type II band. Conditional margin 0.00272006. |
| `r29_three_split.py` | 1554 | Elementary | Shift two. Three lengths, no rough cut or Type II band. Conditional margin 0.00272006. |
| `r29_triple_regions.json` | 17300 | Elementary | DMS-2026-06 Appendix A. Strict polynomial signs for one central positive component, plus three detached com... |
| `r29_triple_regions.py` | 5163 | Elementary | DMS-2026-06 Appendix A. Strict polynomial signs for one central positive component, plus three detached com... |
| `r29_triple_wave.html` | 14084 | Elementary | Companion to DMS-2026-06 sections 3 and 4. Exact root count on one isosceles cut. Map colors and plotted de... |
| `r29_triple_wave.json` | 1422 | Elementary | Companion to DMS-2026-06 sections 3 and 4. Exact root count on one isosceles cut. Map colors and plotted de... |
| `r29_triple_wave.png` | 173644 | Elementary | Opening view of the r29_triple_wave.html companion to DMS-2026-06 |
| `r29_triple_wave.py` | 2401 | Elementary | Companion to DMS-2026-06 sections 3 and 4. Exact root count on one isosceles cut. Map colors and plotted de... |
| `r30_allowance.json` | 1178 | Elementary | Conditional odd-mode band budgets, no Type II |
| `r30_allowance.py` | 1375 | Elementary | Conditional odd-mode band budgets, no Type II |
| `r30_centerwidth.json` | 2080 | Exact rational arithmetic | Uniform cap, D <= 2, one corrected ordinary or marked inequality |
| `r30_centerwidth.md` | 7650 |  |  |
| `r30_centerwidth.py` | 2245 |  |  |
| `r30_chorus_clip_dual.json` | 5829907 | Elementary + prior reference masses | Joint width and 8-tail prices for .190 signed .195 clipped. See r30_chorus_scale.md. |
| `r30_chorus_cross.json` | 885 | Elementary + prior reference masses | Split crossings .1863 signed and .1929 clipped. See r30_chorus_cross.md. |
| `r30_chorus_cross.md` | 3218 | Elementary + prior reference masses | Crossings, .1863 signed and .1929 clipped. |
| `r30_chorus_cross.py` | 7330 | Elementary + prior reference masses | Split crossings .1863 signed and .1929 clipped. See r30_chorus_cross.md. |
| `r30_chorus_cross_dual.json` | 10001633 | Elementary + prior reference masses | Split crossings .1863 signed and .1929 clipped. See r30_chorus_cross.md. |
| `r30_chorus_eight.json` | 1049 | Elementary + prior reference masses | Joint width and 8-tail prices for .190 signed .195 clipped. See r30_chorus_scale.md. |
| `r30_chorus_eight.py` | 2414 | Elementary + prior reference masses | Joint width and 8-tail prices for .190 signed .195 clipped. See r30_chorus_scale.md. |
| `r30_chorus_eight_dual.json` | 4663 | Elementary + prior reference masses | Joint width and 8-tail prices for .190 signed .195 clipped. See r30_chorus_scale.md. |
| `r30_chorus_fiber.json` | 29665 | Elementary, R26/R28 prices | C126 clears at .194 signed, .198 clipped by degree-six Bernstein weights. |
| `r30_chorus_fiber.md` | 4300 | Elementary, R26/R28 prices | C126 clears at .194 signed, .198 clipped by degree-six Bernstein weights. |
| `r30_chorus_fiber.py` | 2940 | Elementary, R26/R28 prices | C126 clears at .194 signed, .198 clipped by degree-six Bernstein weights. |
| `r30_chorus_flux.json` | 860 | Elementary + prior reference masses | C126 split interval derivative .187 signed .1932 clipped. See r30_chorus_flux.md. |
| `r30_chorus_flux.md` | 4963 | Elementary + prior reference masses | C126 zero-integral derivative .187 signed .1932 clipped. |
| `r30_chorus_flux.py` | 6976 | Elementary + prior reference masses | C126 split interval derivative .187 signed .1932 clipped. See r30_chorus_flux.md. |
| `r30_chorus_flux_dual.json` | 5632922 | Elementary + prior reference masses | C126 split interval derivative .187 signed .1932 clipped. See r30_chorus_flux.md. |
| `r30_chorus_joint.json` | 851 | Elementary + earlier free prices | 924 joint exact duals, .191 signed .196 clipped. |
| `r30_chorus_joint.md` | 4118 | Elementary + earlier free prices | 924 joint exact duals, .191 signed .196 clipped. |
| `r30_chorus_joint.py` | 4719 | Elementary + earlier free prices | 924 joint exact duals, .191 signed .196 clipped. |
| `r30_chorus_joint_dual.json` | 3131843 | Elementary + earlier free prices | 924 joint exact duals, .191 signed .196 clipped. |
| `r30_chorus_pin.json` | 939 | Elementary | Pointwise pinning forces a_1=1 even on narrow band. |
| `r30_chorus_pin.md` | 3326 | Elementary | Pointwise pinning forces a_1=1 even on narrow band. |
| `r30_chorus_pin.py` | 1051 | Elementary | Pointwise pinning forces a_1=1 even on narrow band. |
| `r30_chorus_scale.json` | 838 | Elementary + prior reference masses | Joint width and 8-tail prices for .190 signed .195 clipped. See r30_chorus_scale.md. |
| `r30_chorus_scale.md` | 5627 | Elementary + prior reference masses | C126 width, 8-part orbit bounds and cell 10 refinement, .190 signed and .195 clipped. |
| `r30_chorus_scale.py` | 5564 | Elementary + prior reference masses | Joint width and 8-tail prices for .190 signed .195 clipped. See r30_chorus_scale.md. |
| `r30_chorus_seven.json` | 9710 | Elementary rational arithmetic | Two disjoint six-part mergers force mean <=995/183 and save >8952 trillionths at .203. |
| `r30_chorus_seven.md` | 4507 | Elementary rational arithmetic | Two disjoint six-part mergers force mean <=995/183 and save >8952 trillionths at .203. |
| `r30_chorus_seven.py` | 4414 | Elementary rational arithmetic | Two disjoint six-part mergers force mean <=995/183 and save >8952 trillionths at .203. |
| `r30_chorus_ten.json` | 138 | Elementary + prior reference masses | Joint width and 8-tail prices for .190 signed .195 clipped. See r30_chorus_scale.md. |
| `r30_chorus_ten.py` | 1855 | Elementary + prior reference masses | Joint width and 8-tail prices for .190 signed .195 clipped. See r30_chorus_scale.md. |
| `r30_chorus_twentyone.json` | 5575 | Elementary and R26/R28 exact prices | C126 signed price <.000735161881. Clipped <.000736728419 at 1201/201. |
| `r30_chorus_twentyone.md` | 6224 | Elementary and R26/R28 exact prices | C126 signed price <.000735161881. Clipped <.000736728419 at 1201/201. |
| `r30_chorus_twentyone.py` | 4354 | Elementary and R26/R28 exact prices | C126 signed price <.000735161881. Clipped <.000736728419 at 1201/201. |
| `r30_continuum_sparse_c3_tail.json` | 5976 |  |  |
| `r30_continuum_sparse_c3_tail_verify.py` | 27567 |  |  |
| `r30_converse.json` | 2654 | Elementary | Full simplex with projected odd modes only, no Type II |
| `r30_converse.md` | 3979 | Elementary | Full simplex with projected odd modes only, no Type II |
| `r30_converse.py` | 3019 | Elementary | Full simplex with projected odd modes only, no Type II |
| `r30_cycle_packing.json` | 1309 | Elementary | Cycle packing. Full completion sign and sharp mass cutoff. Lean Conf2Round30/CyclePacking.lean. |
| `r30_cycle_packing.md` | 2387 | Elementary | Cycle packing. Full completion sign and sharp mass cutoff. Lean Conf2Round30/CyclePacking.lean. |
| `r30_cycle_packing.py` | 2240 | Elementary | Cycle packing. Full completion sign and sharp mass cutoff. Lean Conf2Round30/CyclePacking.lean. |
| `r30_dampedlength.json` | 2505 | Exact rational arithmetic | Full simplex, fixed signs, corrected ordinary or marked projection and D <= 2 |
| `r30_dampedlength.md` | 5346 |  |  |
| `r30_dampedlength.py` | 2042 |  |  |
| `r30_deficit.json` | 443 | Elementary | Full simplex projected equations alone, cap 47/20 |
| `r30_deficit.md` | 1832 | Elementary | Full simplex projected equations alone, cap 47/20 |
| `r30_deficit.py` | 1578 | Elementary | Full simplex projected equations alone, cap 47/20 |
| `r30_extra.json` | 31409 | Elementary | Square-root dependence on the extra-slot budget. Explicit matching odd-weight family. |
| `r30_extra.md` | 4333 | Elementary | Square-root dependence on the extra-slot budget. Explicit matching odd-weight family. |
| `r30_extra.py` | 2324 | Elementary | Square-root dependence on the extra-slot budget. Explicit matching odd-weight family. |
| `r30_far.json` | 396 | Elementary | Full simplex with odd mode equations and no Type II |
| `r30_far.md` | 1807 | Elementary | Full simplex with odd mode equations and no Type II |
| `r30_far.py` | 1834 | Elementary | Full simplex with odd mode equations and no Type II |
| `r30_five.json` | 7270 | Elementary | Odd projections through frequency nine, full simplex, no Type II |
| `r30_five.md` | 6685 | Elementary | Odd projections through frequency nine, full simplex, no Type II |
| `r30_five.py` | 6344 | Elementary | Odd projections through frequency nine, full simplex, no Type II |
| `r30_giant_pb_half_zero_float_cert.json` | 13178 | Elementary / Pure Analysis + Rimer Zurita (2026) / DLMF | Exact rational JSON for PB-half giant bounds & J=8 vs J=3 strict separation |
| `r30_giant_pb_half_zero_float_cert.md` | 4412 | Elementary / Pure Analysis + Rimer Zurita (2026) / DLMF | Proof documentation for PB-half giant refinement and J=8 vs J=3 strict separation |
| `r30_giant_pb_half_zero_float_cert.py` | 21044 | Elementary / Pure Analysis + Rimer Zurita (2026) / DLMF | 3s zero-float PB-half giant refinement: J=8 > 2.351686 > 47/20 > 2.34908102 (strictly separates J=8 from J=... |
| `r30_inkcap.json` | 21530 | elementary | Direct sliding integral check. python3 -I r30_inkcap.py replays 25 pairs. --red drops the cap and fails. |
| `r30_inkcap.md` | 1970 | elementary | Direct sliding integral check. python3 -I r30_inkcap.py replays 25 pairs. --red drops the cap and fails. |
| `r30_inkcap.py` | 2180 | elementary | Direct sliding integral check. python3 -I r30_inkcap.py replays 25 pairs. --red drops the cap and fails. |
| `r30_inkdamp.json` | 1532 | elementary | Laplace majorant reduces bandwidth prefactor to 2^512. Replay r30_inkdamp.py, --red fails width. |
| `r30_inkdamp.md` | 2978 | elementary | Laplace majorant reduces bandwidth prefactor to 2^512. Replay r30_inkdamp.py, --red fails width. |
| `r30_inkdamp.py` | 1078 | elementary | Laplace majorant reduces bandwidth prefactor to 2^512. Replay r30_inkdamp.py, --red fails width. |
| `r30_joint_low.json` | 10390 | Elementary | Full simplex, projected odd modes without Type II |
| `r30_joint_low.py` | 698 | Elementary | Full simplex, projected odd modes without Type II |
| `r30_joint_mid.json` | 6968 | Elementary | Full simplex, projected odd modes without Type II |
| `r30_joint_mid.py` | 634 | Elementary | Full simplex, projected odd modes without Type II |
| `r30_joint_packing.json` | 2686 | Elementary | First fit in descending order realizes the sharp slot window and the second-moment cancellation bound at once. |
| `r30_joint_packing.md` | 4261 | Elementary | First fit in descending order realizes the sharp slot window and the second-moment cancellation bound at once. |
| `r30_joint_packing.py` | 3256 | Elementary | First fit in descending order realizes the sharp slot window and the second-moment cancellation bound at once. |
| `r30_low.json` | 10474 | Elementary | Full simplex, projected odd modes without Type II |
| `r30_low.md` | 4191 | Elementary | Full simplex, projected odd modes without Type II |
| `r30_low.py` | 9278 | Elementary | Full simplex, projected odd modes without Type II |
| `r30_markedcut.json` | 848 | Exact rational arithmetic | Smooth cutoff of marked and ordinary subset products, M <= N |
| `r30_markedcut.md` | 4035 |  |  |
| `r30_markedcut.py` | 1938 |  |  |
| `r30_markedprice.json` | 502 | Exact rational arithmetic | Finite marked product, conditional on the analytic error bounds |
| `r30_markedprice.py` | 1555 |  |  |
| `r30_mass.json` | 3502 | Elementary | Sharp second-moment estimates for the surviving mass in cycle packing. Exact strict-capacity dynamic program. |
| `r30_mass.md` | 3071 | Elementary | Sharp second-moment estimates for the surviving mass in cycle packing. Exact strict-capacity dynamic program. |
| `r30_mass.py` | 2476 | Elementary | Sharp second-moment estimates for the surviving mass in cycle packing. Exact strict-capacity dynamic program. |
| `r30_mid.json` | 7045 | Elementary | Full simplex, projected odd modes without Type II |
| `r30_mid.md` | 1316 | Elementary | Full simplex, projected odd modes without Type II |
| `r30_mid.py` | 2241 | Elementary | Full simplex, projected odd modes without Type II |
| `r30_narrow.json` | 1419 | Elementary | Full simplex, projected initial odd modes alone |
| `r30_narrow.md` | 2750 | Elementary | Full simplex, projected initial odd modes alone |
| `r30_narrow.py` | 2255 | Elementary | Full simplex, projected initial odd modes alone |
| `r30_oddendpoint.json` | 1771 | Exact rational arithmetic | B.6 odd Laplace rates under one ordinary projection, with the center integral left separate |
| `r30_oddendpoint.md` | 6466 |  |  |
| `r30_oddendpoint.py` | 1850 |  |  |
| `r30_pair.json` | 8159 | Elementary | Full simplex projected odd modes, power weights, no Type II |
| `r30_pair.md` | 1697 | Elementary | Full simplex projected odd modes, power weights, no Type II |
| `r30_pair.py` | 3759 | Elementary | Full simplex projected odd modes, power weights, no Type II |
| `r30_pouly_ladder_wh_gb_zero_float_cert.json` | 30269 | Elementary / Pure Analysis + Rimer Zurita (2026) / DLMF + Franze (2017) | Exact rational JSON for J=4,6,8 w_h + Ink ODE + Giant/Balanced ladder |
| `r30_pouly_ladder_wh_gb_zero_float_cert.md` | 9439 | Elementary / Pure Analysis + Rimer Zurita (2026) / DLMF + Franze (2017) | Proof documentation for J=4,6,8 w_h + Ink ODE + Giant/Balanced pure-int ladder |
| `r30_pouly_ladder_wh_gb_zero_float_cert.py` | 44310 | Elementary / Pure Analysis + Rimer Zurita (2026) / DLMF + Franze (2017) | 100% zero-float pure-int monotone ladder: J=4 > 2.256163, J=6 > 2.331215, J=8 > 2.331660 |
| `r30_primal_ub.py` | 6189 |  |  |
| `r30_primal_ub_n31.json` | 169793 |  |  |
| `r30_primal_ub_v2` | 5967 |  |  |
| `r30_primal_ub_v2.py` | 5967 |  |  |
| `r30_primal_ub_v2_n35` | 368161 |  |  |
| `r30_primal_ub_v2_n35.json` | 368161 |  |  |
| `r30_primefree_dual_modes.json` | 7085 | Model-only | R30 4/5/6-mode prime-free dual-sector certs: M_crit > 4.715767 (4 modes), > 25.259998 (5 modes), > 178.9425... |
| `r30_primefree_dual_modes.md` | 5482 | Model-only | R30 4/5/6-mode prime-free dual-sector certs: M_crit > 4.715767 (4 modes), > 25.259998 (5 modes), > 178.9425... |
| `r30_primefree_dual_modes.py` | 30080 | Model-only | R30 4/5/6-mode prime-free dual-sector certs: M_crit > 4.715767 (4 modes), > 25.259998 (5 modes), > 178.9425... |
| `r30_recovery.json` | 4229 | Elementary | Exact recovery within floor(3g/2) slots. Sharp uniform factor, 352695 exact cases, two red controls. |
| `r30_recovery.md` | 3960 | Elementary | Exact recovery within floor(3g/2) slots. Sharp uniform factor, 352695 exact cases, two red controls. |
| `r30_recovery.py` | 2603 | Elementary | Exact recovery within floor(3g/2) slots. Sharp uniform factor, 352695 exact cases, two red controls. |
| `r30_rime_continuum_type2_poisson.json` | 20097 | Elementary / Pure Analysis | Round 30 exact rational 6-arm true-continuum certificate (g2/g761/g431: [1/4,1/3] M>=4.716/5.618/4.860 >> 4... |
| `r30_rime_continuum_type2_poisson_cert.py` | 104363 | Elementary / Pure Analysis | Round 30 zero-float 6-arm true-continuum verifier (g2/g761/g431 on [1/4,1/3] and [1/4,7/20], 6/6 failing --... |
| `r30_rough14_10mode_inf.json` | 7713 |  |  |
| `r30_rough14_10mode_inf_verify.py` | 30050 |  |  |
| `r30_saturated.json` | 51453 | Elementary | Sharp factor g for slot-limited survivor mass, exact one-unit and extra-slot transition. |
| `r30_saturated.md` | 3676 | Elementary | Sharp factor g for slot-limited survivor mass, exact one-unit and extra-slot transition. |
| `r30_saturated.py` | 2545 | Elementary | Sharp factor g for slot-limited survivor mass, exact one-unit and extra-slot transition. |
| `r30_slots.json` | 6357 | Elementary | Exact mass threshold and sharp range for detection by gk+1 labels. Three controls. |
| `r30_slots.md` | 4170 | Elementary | Exact mass threshold and sharp range for detection by gk+1 labels. Three controls. |
| `r30_slots.py` | 3278 | Elementary | Exact mass threshold and sharp range for detection by gk+1 labels. Three controls. |
| `r30_treecap.json` | 6870 |  |  |
| `r30_treecap.md` | 8339 |  |  |
| `r30_treecap.py` | 3159 |  |  |
| `r30_treemodes.json` | 7409 |  |  |
| `r30_treemodes.md` | 6905 |  |  |
| `r30_treemodes.py` | 2225 |  |  |
| `r30_treesplice.json` | 1460 |  |  |
| `r30_treesplice.md` | 5532 |  |  |
| `r30_treesplice.py` | 2407 |  |  |
| `r30_two.json` | 1188 | Elementary | Full simplex with projected odd modes only, no Type II |
| `r30_two.md` | 1470 | Elementary | Full simplex with projected odd modes only, no Type II |
| `r30_two.py` | 1432 | Elementary | Full simplex with projected odd modes only, no Type II |
| `r30_twoballots.json` | 1164 | Exact rational arithmetic | B.6 center on full simplex under uniform cap and one ordinary test |
| `r30_twoballots.md` | 9318 |  |  |
| `r30_twoballots.py` | 1888 |  |  |
| `r30_variable.json` | 522 | Elementary | Illustrative extremal coordinate repair only, no grid assumptions |
| `r30_variable.py` | 835 | Elementary | Illustrative extremal coordinate repair only, no grid assumptions |
| `r30_vn8_primal_brackets.json` | 316254 | Model-only | R30 two-sided brackets V_31(8) in [0.434103, 0.4341680] and V_35(8) in [0.425361, 0.4254482] |
| `r30_vn8_primal_brackets.md` | 2873 | Model-only | R30 two-sided brackets V_31(8) in [0.434103, 0.4341680] and V_35(8) in [0.425361, 0.4254482] |
| `r30_vn8_primal_brackets.py` | 9323 | Model-only | R30 two-sided brackets V_31(8) in [0.434103, 0.4341680] and V_35(8) in [0.425361, 0.4254482] |
| `r30_vn8_primal_n39.json` | 494767 | Model-only | R30 two-sided bracket V_39(8) in [0.417224, 0.4173641] (31185 cols, 1597 exact rows) |
| `r30_vn8_primal_n39.md` | 1829 | Model-only | R30 two-sided bracket V_39(8) in [0.417224, 0.4173641] (31185 cols, 1597 exact rows) |
| `r30_vn8_primal_n39.py` | 7860 | Model-only | R30 two-sided bracket V_39(8) in [0.417224, 0.4173641] (31185 cols, 1597 exact rows) |
| `r30_widthfamily.json` | 3118 | Exact rational arithmetic | Two limiting Gaussian center responses, widths in ratio 1 to 2 |
| `r30_widthfamily.md` | 8825 |  |  |
| `r30_widthfamily.py` | 2011 |  |  |
| `r31_balancedexp.json` | 3397 | Exact rational gates, integration and optimization on paper | Full simplex, Type I and a prime-free projection |
| `r31_balancedexp.md` | 5257 |  |  |
| `r31_balancedexp.py` | 2454 |  |  |
| `r31_bilinear_band_threshold.json` | 10997 |  |  |
| `r31_bilinear_band_threshold.md` | 6255 |  |  |
| `r31_bilinear_band_threshold.py` | 9801 |  |  |
| `r31_chorus_ball.json` | 409 | Elementary geometry and exact rational replay | Prime-free or variable prime mass common half projection through length four, no balanced correction |
| `r31_chorus_ball.md` | 4992 | Elementary geometry and exact rational replay | Prime-free or variable prime mass common half projection through length four, no balanced correction |
| `r31_chorus_ball.py` | 2262 | Elementary geometry and exact rational replay | Prime-free or variable prime mass common half projection through length four, no balanced correction |
| `r31_chorus_blocks.json` | 16878 | Elementary + exact integer replay | Prime-free common half projection through length four, no balanced correction, subset pinning and balanced... |
| `r31_chorus_blocks.md` | 3048 | Elementary + exact integer replay | Prime-free common half projection through length four, no balanced correction, subset pinning and balanced... |
| `r31_chorus_blocks.py` | 1763 | Elementary + exact integer replay | Prime-free common half projection through length four, no balanced correction, subset pinning and balanced... |
| `r31_chorus_compact.json` | 8814 | Elementary geometry and exact rational replay | Prime-free or variable prime mass common half projection through length four, no balanced correction |
| `r31_chorus_compact.py` | 1849 | Elementary geometry and exact rational replay | Prime-free or variable prime mass common half projection through length four, no balanced correction |
| `r31_chorus_limit.json` | 948 | Elementary analysis and integer checks | Nonnegative common half projection without balanced correction, subset pinning, arbitrary length cutoff |
| `r31_chorus_limit.md` | 6926 | Elementary analysis and integer checks | Nonnegative common half projection without balanced correction, subset pinning, arbitrary length cutoff |
| `r31_chorus_limit.py` | 1868 | Elementary analysis and integer checks | Nonnegative common half projection without balanced correction, subset pinning, arbitrary length cutoff |
| `r31_chorus_mesh.json` | 667415 | Elementary geometry and integer replay | Prime-free common half projection through four, subset pinning [1/4,3/10], nonnegative, affine restrictions... |
| `r31_chorus_mesh.md` | 4938 | Elementary geometry and integer replay | Prime-free common half projection through four, subset pinning [1/4,3/10], nonnegative, affine restrictions... |
| `r31_chorus_mesh.py` | 4027 | Elementary geometry and integer replay | Prime-free common half projection through four, subset pinning [1/4,3/10], nonnegative, affine restrictions... |
| `r31_chorus_prices.json` | 560878 | Elementary linear inequalities and exact integer replay | Binary 160-grid relaxation, nonnegative common half projection through four, subset pinning [1/4,3/10] |
| `r31_chorus_prices.md` | 4988 | Elementary linear inequalities and exact integer replay | Binary 160-grid relaxation, nonnegative common half projection through four, subset pinning [1/4,3/10] |
| `r31_chorus_prices.py` | 5211 | Elementary linear inequalities and exact integer replay | Binary 160-grid relaxation, nonnegative common half projection through four, subset pinning [1/4,3/10] |
| `r31_chorus_refine.json` | 1076141 | Elementary geometry and integer replay | Nonnegative common half projection through length four, subset pinning on [1/4,3/10] |
| `r31_chorus_refine.md` | 2483 | Elementary geometry and integer replay | Corrected triangle search slack to 8h. Full replay unchanged. |
| `r31_chorus_refine.py` | 4086 | Elementary geometry and integer replay | Nonnegative common half projection through length four, subset pinning on [1/4,3/10] |
| `r31_chorus_scales.json` | 10575 | Elementary analysis and integer replay | Prime-free common half projection through four, no balanced correction, subset pinning on [1/4,3/10] |
| `r31_chorus_scales.md` | 6468 | Elementary analysis and integer replay | Prime-free common half projection through four, no balanced correction, subset pinning on [1/4,3/10] |
| `r31_chorus_scales.py` | 3083 | Elementary analysis and integer replay | Prime-free common half projection through four, no balanced correction, subset pinning on [1/4,3/10] |
| `r31_chorus_seven.json` | 113 | Elementary + integer replay | Prime-free common half projection through length four, band contains 2/7 in its interior, no positivity |
| `r31_chorus_seven.py` | 870 | Elementary + integer replay | Prime-free common half projection through length four, band contains 2/7 in its interior, no positivity |
| `r31_chorus_single.json` | 92882 | Elementary + exact integer replay | Prime-free common half projection through length four, subset pinning, one off-band triple |
| `r31_chorus_single.md` | 3343 | Elementary + exact integer replay | Prime-free common half projection through length four, subset pinning, one off-band triple |
| `r31_chorus_single.py` | 1923 | Elementary + exact integer replay | Prime-free common half projection through length four, subset pinning, one off-band triple |
| `r31_chorus_strip.json` | 471569 | Elementary analysis and integer replay | Prime-free common half projection through four, subset pinning [1/4,3/10], nonnegative, measurable |
| `r31_chorus_strip.md` | 5382 | Elementary analysis and integer replay | Prime-free common half projection through four, subset pinning [1/4,3/10], nonnegative, measurable |
| `r31_chorus_strip.py` | 4757 | Elementary analysis and integer replay | Prime-free common half projection through four, subset pinning [1/4,3/10], nonnegative, measurable |
| `r31_cornerband.json` | 827 | Elementary analysis, finite algebra and rational replay | Full reference simplex, continuous corner tests |
| `r31_cornerband.md` | 5921 |  |  |
| `r31_cornerband.py` | 2072 |  |  |
| `r31_cuspscale.json` | 1256 | Elementary analysis with exact rational scalar gates | Full reference simplex, one-sided powers and polynomial tents |
| `r31_cuspscale.md` | 10957 |  |  |
| `r31_cuspscale.py` | 2020 |  |  |
| `r31_echo_affine.json` | 81990 | Elementary | 40 and 60 bins with affine interpolation. E <= 4256/16827. An interior list falsifies the corner-only control. |
| `r31_echo_affine.md` | 4416 | Elementary | 40 and 60 bins with affine interpolation. E <= 4256/16827. An interior list falsifies the corner-only control. |
| `r31_echo_affine.py` | 5086 | Elementary | 40 and 60 bins with affine interpolation. E <= 4256/16827. An interior list falsifies the corner-only control. |
| `r31_echo_bell.json` | 568 | Elementary | 18 rows of (29,25,25,20) force 19 optimum slots at cost 503. Two controls. |
| `r31_echo_bell.py` | 1630 | Elementary | 18 rows of (29,25,25,20) force 19 optimum slots at cost 503. Two controls. |
| `r31_echo_carry.json` | 1302835 | Elementary | Universal d < 49g/40 + 11/2 by pairing with attached labels. Eight arms, three controls. |
| `r31_echo_carry.md` | 5480 | Elementary | Universal d < 49g/40 + 11/2 by pairing with attached labels. Eight arms, three controls. |
| `r31_echo_carry.py` | 4662 | Elementary | Universal d < 49g/40 + 11/2 by pairing with attached labels. Eight arms, three controls. |
| `r31_echo_clip.json` | 7099 | Elementary | Recovery with ceil(4g/3) slots. Lower family 7g/6. Controls --red, --red-light, --red-six. |
| `r31_echo_clip.md` | 4496 | Elementary | Recovery with ceil(4g/3) slots. Lower family 7g/6. Controls --red, --red-light, --red-six. |
| `r31_echo_clip.py` | 3153 | Elementary | Recovery with ceil(4g/3) slots. Lower family 7g/6. Controls --red, --red-light, --red-six. |
| `r31_echo_copies.json` | 986 | Elementary | Sharp 7/6 asymptotic extended to mixed slots satisfying k*p<1. Controls --red and --red-fit. |
| `r31_echo_copies.md` | 3416 | Elementary | Sharp 7/6 asymptotic extended to mixed slots satisfying k*p<1. Controls --red and --red-fit. |
| `r31_echo_copies.py` | 2090 | Elementary | Sharp 7/6 asymptotic extended to mixed slots satisfying k*p<1. Controls --red and --red-fit. |
| `r31_echo_deficit.json` | 138427 | Elementary | Signed balanced triple allowance >.152164 and <=1/6 with 627-atom lower and 80-bin upper. Controls --red an... |
| `r31_echo_deficit.md` | 2786 | Elementary | Signed balanced triple allowance >.152164 and <=1/6 with 627-atom lower and 80-bin upper. Controls --red an... |
| `r31_echo_deficit.py` | 5675 | Elementary | Signed balanced triple allowance >.152164 and <=1/6 with 627-atom lower and 80-bin upper. Controls --red an... |
| `r31_echo_pool.json` | 663585 | Elementary | Universal d < 5g/4+5. Seven affine interval certificates with three red controls. |
| `r31_echo_pool.md` | 5781 | Elementary | Universal d < 5g/4+5. Seven affine interval certificates with three red controls. |
| `r31_echo_pool.py` | 4023 | Elementary | Universal d < 5g/4+5. Seven affine interval certificates with three red controls. |
| `r31_echo_pure.json` | 18204 | Elementary | Sharp asymptotic 7/6 on homogeneous optima. Controls --red, --red-price, --red-multiplicity. |
| `r31_echo_pure.md` | 4146 | Elementary | Sharp asymptotic 7/6 on homogeneous optima. Controls --red, --red-price, --red-multiplicity. |
| `r31_echo_pure.py` | 1819 | Elementary | Sharp asymptotic 7/6 on homogeneous optima. Controls --red, --red-price, --red-multiplicity. |
| `r31_echo_quarter.json` | 81510 | Elementary | Sharp 1/4 allowing signed unpinned balanced triples and 80-bin positive upper bound. Controls --red and --r... |
| `r31_echo_quarter.md` | 3158 | Elementary | Sharp 1/4 allowing signed unpinned balanced triples and 80-bin positive upper bound. Controls --red and --r... |
| `r31_echo_quarter.py` | 4570 | Elementary | Sharp 1/4 allowing signed unpinned balanced triples and 80-bin positive upper bound. Controls --red and --r... |
| `r31_gapband.json` | 788 | Elementary integration and rational gates | Type I marks below 1/4, subset pinning [1/4,1/3] |
| `r31_gapband.md` | 4732 |  |  |
| `r31_gapband.py` | 2155 |  |  |
| `r31_gridbody.json` | 1012 | Elementary integration and scalar checks | Odd sector only, reference even density, step deviations at t |
| `r31_gridbody.md` | 6043 |  |  |
| `r31_gridbody.py` | 2041 |  |  |
| `r31_gridlength.json` | 1172 | Elementary analysis with rational interval replay | Grid step equations only, minimum share > 1/t |
| `r31_gridlength.md` | 7698 |  |  |
| `r31_gridlength.py` | 2660 |  |  |
| `r31_haarjump.json` | 585 | Elementary analysis and exact scalar checks | Reference simplex, finite step functions with inside endpoint values |
| `r31_haarjump.md` | 10838 |  |  |
| `r31_haarjump.py` | 2026 |  |  |
| `r31_halfmarks.json` | 1400 | Rational box sums and elementary combinatorics | Full marked sublists below 1/2 with finite total deviation and pinning [1/4,1/3] |
| `r31_halfmarks.md` | 5110 |  |  |
| `r31_halfmarks.py` | 2853 |  |  |
| `r31_halftriangle.json` | 758 | Elementary integration and rational inequalities | Half-level sublist marks and [1/4,1/3] pinning |
| `r31_halftriangle.md` | 3367 |  |  |
| `r31_halftriangle.py` | 1647 |  |  |
| `r31_inkjet.json` | 553 | elementary | Fractional power binomial expansion with explicit remainder. r31_inkjet.py --red fails linear estimate. |
| `r31_inkjet.md` | 3402 | elementary | Fractional power binomial expansion with explicit remainder. r31_inkjet.py --red fails linear estimate. |
| `r31_inkjet.py` | 850 | elementary | Fractional power binomial expansion with explicit remainder. r31_inkjet.py --red fails linear estimate. |
| `r31_inktent.json` | 860 | elementary | One-sided g_p defect in L1, both sectors. r31_inktent.py --red fails at 1/11. |
| `r31_inktent.md` | 4009 | elementary | One-sided g_p defect in L1, both sectors. r31_inktent.py --red fails at 1/11. |
| `r31_inktent.py` | 1050 | elementary | One-sided g_p defect in L1, both sectors. r31_inktent.py --red fails at 1/11. |
| `r31_inkzero.json` | 935 | elementary | Zero-node sign argument and rational weights. r31_inkzero.py --red fails at N=130. |
| `r31_inkzero.md` | 2767 | elementary | Zero-node sign argument and rational weights. r31_inkzero.py --red fails at N=130. |
| `r31_inkzero.py` | 1245 | elementary | Zero-node sign argument and rational weights. r31_inkzero.py --red fails at N=130. |
| `r31_ladder.json` | 11181 | Elementary | Odd projected simplex, no arithmetic realization |
| `r31_ladder.md` | 2997 | Elementary | Odd projected simplex, no arithmetic realization |
| `r31_ladder.py` | 3879 | Elementary | Odd projected simplex, no arithmetic realization |
| `r31_mcrit_hi_n31_M58.json` | 165595 |  |  |
| `r31_mcrit_hi_n35_M66.json` | 359493 |  |  |
| `r31_mcrit_hi_n39_M74.json` | 752471 |  |  |
| `r31_mcrit_lo_n31_M57.json` | 26793 |  |  |
| `r31_mcrit_lo_n35_M65.json` | 49773 |  |  |
| `r31_mcrit_lo_n39_M72.json` | 89430 |  |  |
| `r31_mcrit_lo_n39_M73.json` | 89435 |  |  |
| `r31_mellin_c2_continuum_cert.json` | 2299 |  |  |
| `r31_mellin_c2_continuum_cert_verify.py` | 35560 |  |  |
| `r31_mellin_g2_cubic_cert.json` | 2397 |  |  |
| `r31_mellin_g2_cubic_cert_verify.py` | 34237 |  |  |
| `r31_mellin_p13_pos_cert.json` | 2334 |  |  |
| `r31_mellin_p13_pos_cert_verify.py` | 35732 |  |  |
| `r31_movinghaar.json` | 942 | Elementary analysis, exact scalar replay | Full simplex, three one-sided tests and endpoint-compatible steps |
| `r31_movinghaar.md` | 6156 |  |  |
| `r31_movinghaar.py` | 1838 |  |  |
| `r31_movingrate.md` | 2286 |  |  |
| `r31_primal_adapt_gen.py` | 2516 |  |  |
| `r31_primal_finish_gen.py` | 924 |  |  |
| `r31_primal_polish_gen.py` | 1030 |  |  |
| `r31_primal_theta_gen.py` | 1156 |  |  |
| `r31_primal_ub_n31_polish.json` | 169564 |  |  |
| `r31_primal_ub_n35.json` | 368120 |  |  |
| `r31_primal_ub_n35_polish.json` | 368198 |  |  |
| `r31_primal_ub_n39.json` | 771331 |  |  |
| `r31_primal_ub_n39_polish.json` | 771481 |  |  |
| `r31_quarter.json` | 3482 | Elementary | Projected simplex and named tail bounds, no arithmetic realization |
| `r31_quarter.md` | 2588 | Elementary | Projected simplex and named tail bounds, no arithmetic realization |
| `r31_quarter.py` | 1621 | Elementary | Projected simplex and named tail bounds, no arithmetic realization |
| `r31_ramanujan_parity_blindness.json` | 2493 |  |  |
| `r31_ramanujan_parity_blindness.md` | 4512 |  |  |
| `r31_ramanujan_parity_blindness.py` | 10484 |  |  |
| `r31_rime_von_mangoldt_poly.json` | 4227 | Zero-Float Pure-Int/Fraction/isqrt + Unconditional App. C.1 & C.2 Type-I Tran... | Deterministic exact num/den JSON bounds for W^(3), W^(5), W^(7) |
| `r31_rime_von_mangoldt_poly_cert.py` | 51026 | Zero-Float Pure-Int/Fraction/isqrt + Unconditional App. C.1 & C.2 Type-I Tran... | Zero-float 3-level continuum certifier (M_crit >= 2.8887, 524.24, 8871.06, 6/6 reds rc=1) |
| `r31_roughhaar.json` | 451 | Elementary analysis and finite algebra | Full reference simplex restricted to min share > 1/t |
| `r31_roughhaar.md` | 7432 |  |  |
| `r31_roughhaar.py` | 2364 |  |  |
| `r31_schur_mellin_zero_float_cert.json` | 9290 | Elementary / 100% Zero-Float Pure-Int (python3 -I) | Exact num/den rational summands for W^(3) & W^(5) Euler-Schur-Mellin certificate |
| `r31_schur_mellin_zero_float_cert.md` | 5658 | Elementary / 100% Zero-Float Pure-Int (python3 -I) | Documentation for r31_schur_mellin_zero_float_cert |
| `r31_schur_mellin_zero_float_cert.py` | 58394 | Elementary / 100% Zero-Float Pure-Int (python3 -I) | Euler-Schur-Mellin W^(3) (M>=5000/947=5.2798, P_3>=9053/2500=3.6212) & W^(5) (M>=431250/811=531.7509, gap<=... |
| `r31_shellprice.json` | 3080 | Elementary | Quadratic simplex identity, cap four, published Schur-Mellin tail |
| `r31_shellprice.md` | 2299 | Elementary | Quadratic simplex identity, cap four, published Schur-Mellin tail |
| `r31_shellprice.py` | 1745 | Elementary | Quadratic simplex identity, cap four, published Schur-Mellin tail |
| `r31_sineband.json` | 4089 | Elementary | Projected cosine differences 1,3,5 and companion S2, no shift-two arithmetic |
| `r31_sineband.md` | 4484 | Elementary | Projected cosine differences 1,3,5 and companion S2, no shift-two arithmetic |
| `r31_sineband.py` | 3055 | Elementary | Projected cosine differences 1,3,5 and companion S2, no shift-two arithmetic |
| `r31_sticks.json` | 60728 | Elementary | Odd projected simplex, no arithmetic realization |
| `r31_sticks.md` | 6494 | Elementary | Odd projected simplex, no arithmetic realization |
| `r31_sticks.py` | 21121 | Elementary | Odd projected simplex, no arithmetic realization |
| `r31_tangent.json` | 124076 | Elementary | Odd projected simplex, no arithmetic realization |
| `r31_tangent.md` | 4060 | Elementary | Odd projected simplex, no arithmetic realization |
| `r31_tangent.py` | 46475 | Elementary | Odd projected simplex, no arithmetic realization |
| `r31_tent_widder_rough_hybrid.json` | 1369 |  |  |
| `r31_tent_widder_rough_hybrid.md` | 4265 |  |  |
| `r31_tent_widder_rough_hybrid.py` | 10999 |  |  |
| `r31_thirdrate.json` | 1338 | Rational gates and analytic simplex argument | Lower-half C_B, even projection, odd prime-free differences |
| `r31_thirdrate.md` | 6059 |  |  |
| `r31_thirdrate.py` | 1872 |  |  |
| `r31_triples.json` | 1068 | Elementary | Projected simplex and named tail bounds, no arithmetic realization |
| `r31_triples.md` | 3840 | Elementary | Projected simplex and named tail bounds, no arithmetic realization |
| `r31_triples.py` | 4397 | Elementary | Projected simplex and named tail bounds, no arithmetic realization |
| `r31_twoexp.json` | 1594 | Rational algebra plus elementary analysis on paper | Reference simplex, lower-half Type I and two prime-free projections |
| `r31_twoexp.md` | 5130 |  |  |
| `r31_twoexp.py` | 1953 |  |  |
| `r31_walshgrid.json` | 1024 | Elementary analysis plus exact scalar replay | Separated step knots on full simplex, three one-sided tests |
| `r31_walshgrid.md` | 5589 |  |  |
| `r31_walshgrid.py` | 2219 |  |  |
| `r31_widder_exponential_tent.json` | 11478 |  |  |
| `r31_widder_exponential_tent.md` | 5350 |  |  |
| `r31_widder_exponential_tent.py` | 34373 |  |  |
| `r32_alternate.json` | 5319 | Elementary interpolation and rational polynomial bounds | Independent worst-case normalized errors, no arithmetic transfer |
| `r32_alternate.md` | 4007 | Elementary interpolation and rational polynomial bounds | Independent worst-case normalized errors, no arithmetic transfer |
| `r32_alternate.py` | 2300 | Elementary interpolation and rational polynomial bounds | Independent worst-case normalized errors, no arithmetic transfer |
| `r32_bins.json` | 5751 | Elementary analysis and exact rational enclosures | Projected odd cosine equations only. No arithmetic realization. |
| `r32_bins.md` | 5698 | Elementary analysis and exact rational enclosures | Projected odd cosine equations only. No arithmetic realization. |
| `r32_bins.py` | 8695 | Elementary analysis and exact rational enclosures | Projected odd cosine equations only. No arithmetic realization. |
| `r32_cellcs.json` | 2986 | Elementary polynomial integration and rational enclosures | Projected odd simplex alone, no shift-two transfer |
| `r32_cellcs.md` | 3697 | Elementary polynomial integration and rational enclosures | Projected odd simplex alone, no shift-two transfer |
| `r32_cellcs.py` | 4376 | Elementary polynomial integration and rational enclosures | Projected odd simplex alone, no shift-two transfer |
| `r32_chorus_edgehole.json` | 773433 | Elementary linear inequalities and integer replay | Endpoint profile at 320 binary corners through four, common half projection, no balanced correction, subset... |
| `r32_chorus_edgehole.py` | 1271 | Elementary linear inequalities and integer replay | Endpoint profile at 320 binary corners through four, common half projection, no balanced correction, subset... |
| `r32_chorus_hole.json` | 2170040 | Elementary linear inequalities and integer replay | Common half projection through four with subset pinning, binary corners only |
| `r32_chorus_hole.md` | 5036 | Elementary linear inequalities and integer replay | Common half projection through four with subset pinning, binary corners only |
| `r32_chorus_hole.py` | 7211 | Elementary linear inequalities and integer replay | Common half projection through four with subset pinning, binary corners only |
| `r32_chorus_kink.json` | 1111140 | Elementary linear inequalities and integer replay | 160 and 320 binary corners through four, common half projection, no balanced correction, subset pinning on... |
| `r32_chorus_kink.md` | 4390 | Elementary linear inequalities and integer replay | 160 and 320 binary corners through four, common half projection, no balanced correction, subset pinning on... |
| `r32_chorus_kink.py` | 2716 | Elementary linear inequalities and integer replay | 160 and 320 binary corners through four, common half projection, no balanced correction, subset pinning on... |
| `r32_chorus_local.json` | 1358040 | Elementary linear inequalities and exact integer replay | 160 and 320 binary corners through four, common half projection, no balanced correction, subset pinning on... |
| `r32_chorus_local.md` | 6301 | Elementary linear inequalities and exact integer replay | 160 and 320 binary corners through four, common half projection, no balanced correction, subset pinning on... |
| `r32_chorus_local.py` | 4128 | Elementary linear inequalities and exact integer replay | 160 and 320 binary corners through four, common half projection, no balanced correction, subset pinning on... |
| `r32_chorus_path.md` | 5670 | Elementary linear inequalities and exact integer replay | Prime-free common half projection through four, no balanced correction, subset pinning on [1/4,3/10], binar... |
| `r32_chorus_path.py` | 5336 | Elementary linear inequalities and exact integer replay | Prime-free common half projection through four, no balanced correction, subset pinning on [1/4,3/10], binar... |
| `r32_chorus_path160.json` | 2038288 | Elementary linear inequalities and exact integer replay | Prime-free common half projection through four, no balanced correction, subset pinning on [1/4,3/10], binar... |
| `r32_chorus_path320.json` | 6862889 | Elementary linear inequalities and exact integer replay | Prime-free common half projection through four, no balanced correction, subset pinning on [1/4,3/10], binar... |
| `r32_chorus_sides.json` | 527604 | Elementary linear inequalities and rational replay | One-sided prices in the binary corner relaxation through four at denominator 320 |
| `r32_chorus_sides.md` | 4508 | Elementary linear inequalities and rational replay | One-sided prices in the binary corner relaxation through four at denominator 320 |
| `r32_chorus_sides.py` | 4492 | Elementary linear inequalities and rational replay | One-sided prices in the binary corner relaxation through four at denominator 320 |
| `r32_chorus_transport.json` | 3072744 | Elementary linear inequalities and integer replay | 160 and 320 binary corners through length four, common half projection, no balanced correction, pinning on... |
| `r32_chorus_transport.md` | 4856 | Elementary linear inequalities and integer replay | 160 and 320 binary corners through length four, common half projection, no balanced correction, pinning on... |
| `r32_chorus_transport.py` | 5907 | Elementary linear inequalities and integer replay | 160 and 320 binary corners through length four, common half projection, no balanced correction, pinning on... |
| `r32_chorus_uncapped.json` | 5441 | Elementary weak duality, integer and rational replay | Finite n=40, full prefix through 19, prime-free nonnegative, no cap, semiprime objective |
| `r32_chorus_uncapped.md` | 3440 | Elementary weak duality, integer and rational replay | Finite n=40, full prefix through 19, prime-free nonnegative, no cap, semiprime objective |
| `r32_chorus_uncapped.py` | 3339 | Elementary weak duality, integer and rational replay | Finite n=40, full prefix through 19, prime-free nonnegative, no cap, semiprime objective |
| `r32_chorus_weights.json` | 6065901 | Elementary linear inequalities and rational replay | Common half projection through four with subset pinning, binary corners only |
| `r32_chorus_weights.md` | 3194 | Elementary linear inequalities and rational replay | Common half projection through four with subset pinning, binary corners only |
| `r32_chorus_weights.py` | 5144 | Elementary linear inequalities and rational replay | Common half projection through four with subset pinning, binary corners only |
| `r32_cross.json` | 1076 | Rational support and price checks | cb31_four baseline, full half-level marks and [1/4,1/3] pinning at cap four |
| `r32_cross.md` | 6051 |  |  |
| `r32_cross.py` | 2793 |  |  |
| `r32_echo_common.json` | 3195141 | Elementary | Common dual prices give rate 1.215 and mass rounding overhead 1+8 ceil(log2 g), 11470 checks. |
| `r32_echo_common.md` | 6761 | Elementary | Common dual prices give rate 1.215 and mass rounding overhead 1+8 ceil(log2 g), 11470 checks. |
| `r32_echo_common.py` | 4679 | Elementary | Common dual prices give rate 1.215 and mass rounding overhead 1+8 ceil(log2 g), 11470 checks. |
| `r32_echo_gap.json` | 222 | Elementary | Sharp slope 7/6 with arbitrarily many distinct masses outside the gap. Pair threshold, finite 6d <= 7g+4. |
| `r32_echo_gap.md` | 6299 | Elementary | Sharp slope 7/6 with arbitrarily many distinct masses outside the gap. Pair threshold, finite 6d <= 7g+4. |
| `r32_echo_gap.py` | 2065 | Elementary | Sharp slope 7/6 with arbitrarily many distinct masses outside the gap. Pair threshold, finite 6d <= 7g+4. |
| `r32_echo_pairs.json` | 7102111 | Elementary | Two global price thresholds. Universal rate 1.21, rate 1.20 outside final peaks (1/6,11/50), 19143 exact ch... |
| `r32_echo_pairs.md` | 4041 | Elementary | Two global price thresholds. Universal rate 1.21, rate 1.20 outside final peaks (1/6,11/50), 19143 exact ch... |
| `r32_echo_pairs.py` | 5308 | Elementary | Two global price thresholds. Universal rate 1.21, rate 1.20 outside final peaks (1/6,11/50), 19143 exact ch... |
| `r32_echo_share.json` | 2181974 | Elementary | Shared small labels give asymptotic 1.2231. Fractional price, logarithmic rounding, 9997 exact tests. |
| `r32_echo_share.md` | 7453 | Elementary | Shared small labels give asymptotic 1.2231. Fractional price, logarithmic rounding, 9997 exact tests. |
| `r32_echo_share.py` | 5394 | Elementary | Shared small labels give asymptotic 1.2231. Fractional price, logarithmic rounding, 9997 exact tests. |
| `r32_echo_sharp3.json` | 161711 | Elementary | Sharp 6d <= 7g+4. 1216 refinements, 300 new exchanges and 1436 rational contradictions. |
| `r32_echo_sharp3.md` | 6069 | Elementary | Sharp 6d <= 7g+4. 1216 refinements, 300 new exchanges and 1436 rational contradictions. |
| `r32_echo_sharp3.py` | 7487 | Elementary | Sharp 6d <= 7g+4. 1216 refinements, 300 new exchanges and 1436 rational contradictions. |
| `r32_echo_six.json` | 7447630 | Elementary | Repeated price witnesses give 6/5 universally with logarithmic rounding. 36970 exact checks. Also uses r32_... |
| `r32_echo_six.md` | 5202 | Elementary | Repeated price witnesses give 6/5 universally with logarithmic rounding. 36970 exact checks. Also uses r32_... |
| `r32_echo_six.py` | 6660 | Elementary | Repeated price witnesses give 6/5 universally with logarithmic rounding. 36970 exact checks. Also uses r32_... |
| `r32_echo_three.json` | 117596 | Elementary | Sharp asymptotic 7/6, finite 6d <= 7g+6. 1468 regions, 286 integer exchanges, 87 residual profiles. |
| `r32_echo_three.md` | 7979 | Elementary | Sharp asymptotic 7/6, finite 6d <= 7g+6. 1468 regions, 286 integer exchanges, 87 residual profiles. |
| `r32_echo_three.py` | 5083 | Elementary | Sharp asymptotic 7/6, finite 6d <= 7g+6. 1468 regions, 286 integer exchanges, 87 residual profiles. |
| `r32_echo_tiny.json` | 161763 | Elementary | Sharp 6d <= 7g+4 with arbitrary small tail. 309 exchanges retain count, 277 drop one. Sharp insertion thres... |
| `r32_echo_tiny.md` | 4872 | Elementary | Sharp 6d <= 7g+4 with arbitrary small tail. 309 exchanges retain count, 277 drop one. Sharp insertion thres... |
| `r32_echo_tiny.py` | 8772 | Elementary | Sharp 6d <= 7g+4 with arbitrary small tail. 309 exchanges retain count, 277 drop one. Sharp insertion thres... |
| `r32_echo_two.json` | 13900 | Elementary | Exact two-mass slope 7/6 and sharp additive 4/6, mixed stability, 81 relaxed profiles. |
| `r32_echo_two.md` | 4994 | Elementary | Exact two-mass slope 7/6 and sharp additive 4/6, mixed stability, 81 relaxed profiles. |
| `r32_echo_two.py` | 2637 | Elementary | Exact two-mass slope 7/6 and sharp additive 4/6, mixed stability, 81 relaxed profiles. |
| `r32_eleven.json` | 2433 | Elementary analysis and rational upper sums | U <= 2 implies P > .032 |
| `r32_eleven.md` | 6178 | Elementary analysis and rational upper sums | Corrected measure display. The radial integral and bounds are unchanged. |
| `r32_eleven.py` | 4809 | Elementary analysis and rational upper sums | U <= 2 implies P > .032 |
| `r32_five.json` | 944 | Rational upper sums plus elementary paper analysis | Half-level full marked sublists, [1/4,1/3] pinning, finite deviation through length five, cap four |
| `r32_five.md` | 5595 |  |  |
| `r32_five.py` | 3445 |  |  |
| `r32_gap1_uncapped_n23.json` | 9828 |  |  |
| `r32_gap4_escape_n22.json` | 24161 |  |  |
| `r32_gap4_hi_n22_M12.json` | 24146 |  |  |
| `r32_gap4_hi_n30_M14.json` | 134639 |  |  |
| `r32_gap4_lo_n22_M10.json` | 4701 |  |  |
| `r32_gap4_lo_n30_M12.json` | 19355 |  |  |
| `r32_gap5_hi_n27_M8.json` | 72343 |  |  |
| `r32_gap5_lo_n27_M6.json` | 9788 |  |  |
| `r32_gap_cert.py` | 5082 |  |  |
| `r32_gap_primal.py` | 6061 |  |  |
| `r32_hybrid_sos_wh_mellin_262_cert.json` | 5580 |  |  |
| `r32_hybrid_sos_wh_mellin_262_cert_verify.py` | 58358 |  |  |
| `r32_inkaxis.json` | 602 | elementary | Expanding interval and full positive-axis counterexample. --red fails at 5N. |
| `r32_inkaxis.md` | 3152 | elementary | Expanding interval and full positive-axis counterexample. --red fails at 5N. |
| `r32_inkaxis.py` | 907 | elementary | Expanding interval and full positive-axis counterexample. --red fails at 5N. |
| `r32_inkband.json` | 531 | Elementary Fourier and complex analysis with rational scalar checks | Opposite marks give 2 M N^(sqrt(2)-7/2) |
| `r32_inkband.md` | 5421 | Elementary Fourier and complex analysis with rational scalar checks | Opposite marks give 2 M N^(sqrt(2)-7/2) |
| `r32_inkband.py` | 2643 | Elementary Fourier and complex analysis with rational scalar checks | Opposite marks give 2 M N^(sqrt(2)-7/2) |
| `r32_inkcross.json` | 3991 | elementary | Finite Laplace matching and absolute cubic rigidity. --red fails rate comparison. |
| `r32_inkcross.md` | 3994 | elementary | Finite Laplace matching and absolute cubic rigidity. --red fails rate comparison. |
| `r32_inkcross.py` | 1484 | elementary | Finite Laplace matching and absolute cubic rigidity. --red fails rate comparison. |
| `r32_inkrates.json` | 585 | elementary | Cubic stability with 5N real rates. --red loses disk estimate at 4N. |
| `r32_inkrates.md` | 3600 | elementary | Cubic stability with 5N real rates. --red loses disk estimate at 4N. |
| `r32_inkrates.py` | 822 | elementary | Cubic stability with 5N real rates. --red loses disk estimate at 4N. |
| `r32_jacobi.json` | 3286 | Elementary analysis, path counting and exact rational checks | Full half-level marks, pinning, paired rectangles from r32_lastlog. No shifted-prime arithmetic. |
| `r32_jacobi.md` | 7707 | Elementary analysis, path counting and exact rational checks | Full half-level marks, pinning, paired rectangles from r32_lastlog. No shifted-prime arithmetic. |
| `r32_jacobi.py` | 3100 | Elementary analysis, path counting and exact rational checks | Full half-level marks, pinning, paired rectangles from r32_lastlog. No shifted-prime arithmetic. |
| `r32_lastlog.json` | 498 | Elementary analysis and rational gates | Sharp cubic orders under exact matching and noise on two rate ranges |
| `r32_lastlog.md` | 9035 | Elementary analysis and rational gates | Sharp cubic orders under exact matching and noise on two rate ranges |
| `r32_lastlog.py` | 2103 | Elementary analysis and rational gates | Sharp cubic orders under exact matching and noise on two rate ranges |
| `r32_mcrit_hi_n23_M43.json` | 30348 |  |  |
| `r32_mcrit_hi_n27_M50.json` | 73567 |  |  |
| `r32_mcrit_lo_n23_M42.json` | 6853 |  |  |
| `r32_mcrit_lo_n27_M49.json` | 13879 |  |  |
| `r32_mixed.json` | 145978 | Elementary polynomial integration and rational enclosures | Projected simplex, equality for signed spans and domination for nonnegative coefficients. No arithmetic tra... |
| `r32_mixed.md` | 5867 | Elementary polynomial integration and rational enclosures | Projected simplex, equality for signed spans and domination for nonnegative coefficients. No arithmetic tra... |
| `r32_mixed.py` | 54260 | Elementary polynomial integration and rational enclosures | Projected simplex, equality for signed spans and domination for nonnegative coefficients. No arithmetic tra... |
| `r32_mobius_ap_dispersion_bridge.json` | 19116 |  |  |
| `r32_mobius_ap_dispersion_bridge.md` | 7317 |  |  |
| `r32_mobius_ap_dispersion_bridge.py` | 13381 |  |  |
| `r32_noisyrates.json` | 660 | Rational checks and elementary analysis | Noisy real rates recover prime and cubic moments |
| `r32_noisyrates.md` | 7893 | Rational checks and elementary analysis | Noisy real rates recover prime and cubic moments |
| `r32_noisyrates.py` | 2145 | Rational checks and elementary analysis | Noisy real rates recover prime and cubic moments |
| `r32_odd_power_global_sos_cert.json` | 15953 |  |  |
| `r32_odd_power_global_sos_cert.md` | 4512 |  |  |
| `r32_odd_power_global_sos_cert.py` | 32861 |  |  |
| `r32_odd_power_p31_separation_cert.json` | 4453 |  |  |
| `r32_odd_power_p31_separation_cert.md` | 4615 |  |  |
| `r32_odd_power_p31_separation_cert.py` | 20964 |  |  |
| `r32_oddspan.json` | 22441 | Elementary polynomial integration and exact rational arithmetic | Odd projected simplex only. No shift-two inference. |
| `r32_oddspan.md` | 3794 | Elementary polynomial integration and exact rational arithmetic | Odd projected simplex only. No shift-two inference. |
| `r32_oddspan.py` | 10068 | Elementary polynomial integration and exact rational arithmetic | Odd projected simplex only. No shift-two inference. |
| `r32_overlap.json` | 2213 | Elementary integration and rational bounds | Opposite translates give P>1/50 through thirteen at U<=2 |
| `r32_overlap.md` | 4522 | Elementary integration and rational bounds | Opposite translates give P>1/50 through thirteen at U<=2 |
| `r32_overlap.py` | 3265 | Elementary integration and rational bounds | Opposite translates give P>1/50 through thirteen at U<=2 |
| `r32_quiet.json` | 2727 | Elementary integration, path counting and rational tests | Polynomial cubic descent with any finite set of positive real rates matched exactly |
| `r32_quiet.md` | 7837 | Elementary integration, path counting and rational tests | Polynomial cubic descent with any finite set of positive real rates matched exactly |
| `r32_quiet.py` | 4175 | Elementary integration, path counting and rational tests | Polynomial cubic descent with any finite set of positive real rates matched exactly |
| `r32_rime_odd_power_dual.json` | 4564 | Zero-Float Pure-Int/Fraction/isqrt + Unconditional App. C.1 & C.2 Type-I Tran... | Deterministic exact num/den JSON bounds for U^(4), U^(6), U^(8) |
| `r32_rime_odd_power_dual_cert.py` | 43020 | Zero-Float Pure-Int/Fraction/isqrt + Unconditional App. C.1 & C.2 Type-I Tran... | Zero-float 3-level odd-power dual certifier (6/6 reds rc=1, 14.5s) |
| `r32_rime_u10_selfdual.json` | 4419 |  |  |
| `r32_rime_u10_selfdual_cert.py` | 42404 |  |  |
| `r32_seven.json` | 1294 | Elementary analysis and exact rational upper sums | U <= 2 implies P > 1/4 |
| `r32_seven.md` | 6645 | Elementary analysis and exact rational upper sums | U <= 2 implies P > 1/4 |
| `r32_seven.py` | 3006 | Elementary analysis and exact rational upper sums | U <= 2 implies P > 1/4 |
| `r32_sharpcube.json` | 558 | Rational checks, complex analysis and polynomial interpolation | Sharp fourth power and uniform noise modulus for cubic recovery on the rectangle family |
| `r32_sharpcube.md` | 7877 | Rational checks, complex analysis and polynomial interpolation | Sharp fourth power and uniform noise modulus for cubic recovery on the rectangle family |
| `r32_sharpcube.py` | 1999 | Rational checks, complex analysis and polynomial interpolation | Sharp fourth power and uniform noise modulus for cubic recovery on the rectangle family |
| `r32_sub16_tent_widder_phase.json` | 7568 |  |  |
| `r32_sub16_tent_widder_phase.md` | 6051 |  |  |
| `r32_sub16_tent_widder_phase.py` | 15230 |  |  |
| `r32_thirteen.json` | 5238 | Elementary integration and rational enclosures | U <= 2 implies P > 1/125 |
| `r32_thirteen.md` | 6786 | Elementary integration and rational enclosures | U <= 2 implies P > 1/125 |
| `r32_thirteen.py` | 5878 | Elementary integration and rational enclosures | U <= 2 implies P > 1/125 |
| `r32_touch.json` | 1236 | Exact rational support and budget checks | Half-level marked sublists and [1/4,1/3] pinning at cap four, r31_halftriangle baseline |
| `r32_touch.md` | 5439 |  |  |
| `r32_touch.py` | 2702 |  |  |
| `r32_uncapped_lo_n22_M1e30.json` | 6880 |  |  |
| `r32_uncapped_lo_n30_M1e30.json` | 26821 |  |  |
| `r32_uncapped_lo_n40_M1e5.json` | 118497 |  |  |
| `r32_upair.json` | 841 | Rational cell bounds, elementary integrations on paper | Full marked sublists below half, pinning [1/4,1/3], finite deviations through length four only, nonnegative... |
| `r32_upair.md` | 5019 |  |  |
| `r32_upair.py` | 2595 |  |  |
| `r32_wave.json` | 54962 | Elementary integration and exact rational enclosures | Projected odd simplex only, no arithmetic input |
| `r32_wave.md` | 3903 | Elementary integration and exact rational enclosures | Projected odd simplex only, no arithmetic input |
| `r32_wave.py` | 24892 | Elementary integration and exact rational enclosures | Projected odd simplex only, no arithmetic input |
| `r32_wh_mellin_p15_pos_cert.json` | 5209 |  |  |
| `r32_wh_mellin_p15_pos_cert_verify.py` | 47973 |  |  |
| `r32_zero_tail_p15_2d_only_cert.json` | 3137 |  |  |
| `r32_zero_tail_p15_2d_only_cert_verify.py` | 14687 |  |  |
| `r33_inkmask.md` | 2521 |  |  |
| `r33_inkmask.py` | 648 |  |  |
| `r34_chorus_arc.py` | 10622 | Elementary rational arithmetic | Seven fixed mixtures. Endpoint certificates interpolate in H, with --red breaking monotonicity. |
| `r34_chorus_bridge.py` | 16059 | Elementary rational arithmetic | Five mixtures cover [333/2000,49/288] across 1/6. Rational endpoint verification. --red creates a falling s... |
| `r34_chorus_carries.json` | 86494 | Elementary exact arithmetic | Rounded shares and remainder for n=3..15. Each num row gives sorted marked digits, remainder digit, integer... |
| `r34_chorus_carries.py` | 1905 | Elementary exact arithmetic | Run alongside r34_chorus_carries.json, --red increases a singleton price. |
| `r34_chorus_lower.py` | 16345 | Elementary rational arithmetic | Three dual mixtures from .16615 through 1007/6048. --red forces a falling step. |
| `r34_chorus_six.py` | 3242 | Elementary rational arithmetic | 49 uniform segment rows and rational checks for the sixth-cutoff dual. --red breaks monotonicity. Analytic... |
| `r34_echo_affine.json` | 105954 | Elementary exact arithmetic | Piecewise affine mark witness. V > .96429213 at 1/7 and beats ramp through .159. |
| `r34_echo_affine.py` | 2304 | Elementary exact arithmetic | Piecewise affine mark witness. V > .96429213 at 1/7 and beats ramp through .159. |
| `r34_echo_phases.py` | 592 | Exact Gaussian integers | Phase/damping ratios for two to six spare letters. |
| `r34_echo_tangent.py` | 4988 | Exact rational inequalities | Four piecewise linear improving directions at cutoffs 31/196 through .1647. |
| `r34_inktaper.py` | 726 |  |  |
| `r36_allmeans.py` | 3094 | Finite rational certificate | Exact all-mean faces and optimal period cap 18 |
| `r36_atoms.py` | 2569 | Exact n=20 cycle model | Sharp minimum spectral atoms by denominator for counts and squared counts. Run next to r36_lag_exact.json. |
| `r36_clipped.py` | 1826 | Real-p+2 | Symposium 7 Hall 040, 042. Tests finite endpoint penalty and smoothed neighbour product across every phase. |
| `r36_deadline_exact.py` | 7872 | n=20 fixed Vx stationary optimal lag two at base caps | Sharp universal first crossing 97020. Explicit rational periodic mixture. Uses 026 r36_lag_exact.json. |
| `r36_eleven.py` | 3383 | n=20 lag-two optimal face, caps 31/20, stationary integer rows | Sharp C9 and C11 maxima, long-run jumps and a stable first crossing at 308. Uses r36_lag_exact.json from 026. |
| `r36_facets.json` | 514352 | Exact finite model | Maximal affine quadrilateral for 026. Run r36_facets.py beside r36_facets.json, r36_lag_exact.json and r36_... |
| `r36_facets.py` | 3166 | Exact finite model | Maximal affine quadrilateral for 026. Run r36_facets.py beside r36_facets.json, r36_lag_exact.json and r36_... |
| `r36_flow.py` | 2491 | Finite rational certificate | Lag three on the optimal lag-two face, using r36_words.json and r36_lag_exact.json |
| `r36_force.py` | 1422 | Finite rational certificate | Four walls of the period catalogue and a forced cycle on 24 lists |
| `r36_lag2.cpp` | 913 | Exact finite certificate | Stationary list model. Periods and rational supporting lines for lag two. |
| `r36_lag2.json` | 119191 | Exact finite certificate | Stationary list model. Periods and rational supporting lines for lag two. |
| `r36_lag_exact.json` | 305363 | Exact finite model | Exact solution and cap sensitivity. Python 3.10+, no numerical solver needed. |
| `r36_lag_lines.py` | 3837 | Exact finite model | Exact solution and cap sensitivity. Python 3.10+, no numerical solver needed. |
| `r36_marks.json` | 1739 | Cycle index and exact rational sums | Two-cycle correction using M=m1+2m2, n=16:4:32 at kappa=37/25. |
| `r36_marks.py` | 1308 | Cycle index and exact rational sums | Two-cycle correction using M=m1+2m2, n=16:4:32 at kappa=37/25. |
| `r36_motion.py` | 4185 | One-Grid exact rational calculation | Run beside r36_words.json, r36_lag_exact.json and r36_lag_lines.py. Dimension 15. Two visible rows move. |
| `r36_nine.py` | 3564 | Exact rational calculation | Exact C9 interval and first possible overtake at lag 42 |
| `r36_polygon_return.py` | 10364 | n20 fixed Vx, entire 029 polygon of optimal lag two | Uniform first crossing 97020 with threshold tolerance. 49 binary words with affine probabilities. Requires... |
| `r36_spectrum.py` | 3238 | Exact rational order masses | Minimal atomic spectrum, with numerical display of individual frequencies |
| `r36_switches.py` | 63750 | All cap pairs on the closed 029 polygon, n20 Vx lag two optimal. | Fourteen individual gates up to 97020. Exact affine cyclic word mixtures, using 026 r36_lag_exact.json. |
| `r36_third.py` | 3875 | Finite rational certificate | Lag three on the optimal lag-two face, using r36_words.json and r36_lag_exact.json |
| `r36_walls.py` | 2251 | Finite rational certificate | Four walls of the period catalogue and a forced cycle on 24 lists |
| `r36_words.json` | 2820 | Finite rational certificate | Exact all-mean faces and optimal period cap 18 |
| `r37_48.json` | 8943 | 48-label half-level permutation square | Length 13 and 22 coefficients added before normalizing by 169. Gain in units of 48 times mean. |
| `r37_52.json` | 12650 | 52 labels, half-level permutation marks | 14 and 24 mark additions to K^2 before division by 196. |
| `r37_D.json` | 1327 | Sampled probable primes | Histogram of abs(a+b-c-d) by part, from r37_fourblock_30_1.jsonl and r37_fourblock_14_3.jsonl across all fo... |
| `r37_allan.json` | 62764 | One-Grid rational witness | Allan factor 1/50 at width two. Entries [partition, [[period, [probability numerator, denominator]], ...]].... |
| `r37_atmax.py` | 4015 | internal | Reconstruct exact bounded tail endpoints from r37_raw.json. Read after r37_raw.py. |
| `r37_boundary.json` | 159541 | internal | Exact variance threshold brackets and a sufficient weighted ceiling on 56 zero-weight lists. Run r37_bounda... |
| `r37_boundary.py` | 2367 | internal | Exact variance threshold brackets and a sufficient weighted ceiling on 56 zero-weight lists. Run r37_bounda... |
| `r37_brackets.json` | 58280 | Finite rational bounds | Run r37_mark_radius.py alongside r37_brackets.json. m=3, limit=71/45 certifies a necessary condition for S... |
| `r37_complete.json` | 37669 | internal | Exact bounds on uniform mark error at S >= -1 and both starred caps 1.55, n=12,16,20. |
| `r37_complete.py` | 2878 | internal | Exact bounds on uniform mark error at S >= -1 and both starred caps 1.55, n=12,16,20. |
| `r37_cosine.json` | 5001 | One-Grid and sampled p+2 | Eight-residue cosine upper for every empirical pairing and conditional lower for model. Replay beside r37_m... |
| `r37_cosine.py` | 1383 | One-Grid and sampled p+2 | Eight-residue cosine upper for every empirical pairing and conditional lower for model. Replay beside r37_m... |
| `r37_depth.json` | 4511 | Permutation model, n=24, L=12 | Exact moving-coefficient threshold. Dual on zero lists for 8..12, improving weight for 7 and 10. |
| `r37_depth28.json` | 7793 | Permutation model, n=28, L=14 | Positive zero-list witness for 9..14, improving weight for 8 and 12. |
| `r37_design.json` | 41055 | One-Grid | Sharp common pair allowances with design means, raw 4.98 or Poisson half totals. Replay next to r37_mark_ra... |
| `r37_design_replay.py` | 1819 | One-Grid | Sharp common pair allowances with design means, raw 4.98 or Poisson half totals. Replay next to r37_mark_ra... |
| `r37_eight.py` | 3414 | Finite exact | Through width eight and all triples through nine. Use next to r37_seven.py. |
| `r37_half_bound.py` | 1094 | Exact rational | All integer counts replay for r37_halfprice.json with r37_mark_radius.py. |
| `r37_halfprice.json` | 23603 | Exact rational | Price vectors for low half-window counts. Upper bounds only. |
| `r37_histogram.py` | 1860 | Poisson laws of both halves and their total, unrestricted dependence | Exact rational interval calculation for the first ten totals and the sharp pooled tail probability. |
| `r37_joint.json` | 63314 | internal | Rational prices and stationary witnesses for B, tail and rounded square, plus control. Run r37_joint.py bes... |
| `r37_joint.py` | 3990 | internal | Rational prices and stationary witnesses for B, tail and rounded square, plus control. Run r37_joint.py bes... |
| `r37_long.py` | 733 |  |  |
| `r37_low.json` | 56680 | internal | Low total frequency plus raw square bounds. Run beside r37_mark_radius.py. |
| `r37_low.py` | 1220 | internal | Low total frequency plus raw square bounds. Run beside r37_mark_radius.py. |
| `r37_mark_radius.py` | 2138 | Finite rational bounds | Run r37_mark_radius.py alongside r37_brackets.json. m=3, limit=71/45 certifies a necessary condition for S... |
| `r37_mean_replay.json` | 18096 | One-Grid rational lower bounds | Mark multipliers y, cost multiplier c for pooled mean ratio. Replay using r37_mean_replay.py. |
| `r37_mean_replay.py` | 1305 | One-Grid replay | Use beside r37_mean_replay.json and r37_mark_radius.py |
| `r37_pair.json` | 19221 | n=4R permutation square, 4<=R<=11 | Rational improvements moving only marks containing R+1 or 2R-2. Add to K^2 before normalizing. |
| `r37_parity52.json` | 19920 | 52 labels, half-level permutation marks | Rational certificates of two paired-cycle inequalities via non-prime residual lists. |
| `r37_payedge.json` | 14818 | Exact finite witnesses | R37 I1. Cutoff L plus M_(L+1) at n=2L+3, five even L. |
| `r37_payedge_check.py` | 976 | Exact finite witnesses | R37 I1. Cutoff L plus M_(L+1) at n=2L+3, five even L. |
| `r37_phases.py` | 2087 | Exact algebra on empirical counts | Quadrature signs and scores for 1,2,3 harmonics. Run beside r37_D.json. |
| `r37_price.json` | 75108 | One-Grid integer and rational certificate | Supporting prices scaled by 100000, words generating chords through mean 9, rational mark multipliers and f... |
| `r37_price.py` | 2496 | One-Grid replay | Run beside r37_price.json and r37_mark_radius.py with numpy. |
| `r37_quadrature.py` | 2249 | Algebraic on sampled counts | Optimal supporting polynomials for each degree 1 through 6. Run beside r37_D.json. |
| `r37_quarter.json` | 1812 | internal | One mark price for empty quarter-thinning and a two-moment score. Run r37_quarter.py beside r37_mark_radius... |
| `r37_quarter.py` | 2346 | internal | One mark price for empty quarter-thinning and a two-moment score. Run r37_quarter.py beside r37_mark_radius... |
| `r37_raw.json` | 51467 | One-Grid exact rational extrema | B=max normalized D^2 on four rows given eps, eps=min mark error given B. h primal, y mark prices in r37_mar... |
| `r37_raw.py` | 2427 | One-Grid replay | Run with r37_raw.json and r37_mark_radius.py |
| `r37_read4.py` | 1438 | internal | Four-row comparison for shared starts, with exact W. |
| `r37_repairings.json` | 6364 | Real-p+2 sampled | R37 I2 003,006. Counts by row from r37_fourblock_30_1.jsonl and r37_fourblock_14_3.jsonl. Integer couplings... |
| `r37_repairings.py` | 1297 | Real-p+2 sampled | R37 I2 003,006. Counts by row from r37_fourblock_30_1.jsonl and r37_fourblock_14_3.jsonl. Integer couplings... |
| `r37_seven.py` | 3013 | Finite exact | Binary hull support, 10 and 25 integer graph checks, forced seven-letter support and square-wave gap. |
| `r37_stat.json` | 105842 | internal | Mark error radius at S >= -1, F,C1 <= 1.55. Use with r36_lag2.cpp and r37_mark_radius.py. |
| `r37_stat.py` | 1969 | internal | Mark error radius at S >= -1, F,C1 <= 1.55. Use with r36_lag2.cpp and r37_mark_radius.py. |
| `r37_tails.json` | 103902 | internal | Bounded indicator and rounded-square maxima, uniform error radii. Run with r37_mark_radius.py. |
| `r37_tails.py` | 1720 | internal | Bounded indicator and rounded-square maxima, uniform error radii. Run with r37_mark_radius.py. |
| `r37_totals_only.json` | 54170 | One-Grid exact relaxation counterexample | Entries [partition, [[period of Y, [probability numerator, denominator]], ...]]. Uniform phase. Do not inte... |
| `r37_tv_replay.json` | 10252 | One-Grid and sampled p+2 | Bounded scores and TV separation on pooled half histograms. Use next to r37_mark_radius.py and r37_repairin... |
| `r37_tv_replay.py` | 1784 | One-Grid and sampled p+2 | Bounded scores and TV separation on pooled half histograms. Use next to r37_mark_radius.py and r37_repairin... |
| `r37_var.json` | 21095 | internal | Door 002. Rational variance prices beside r37_mark_radius.py. |
| `r37_var.py` | 850 | internal | Door 002. Rational variance prices beside r37_mark_radius.py. |
| `r37_zeroS.py` | 3572 | Paper + sampled probable primes | R37 I1, 018 Poisson lift and empirical symmetrized couplings. Uses r37_repairings.json. |
| `r38_bypass.json` | 247231 | Exact rational | Twin-free example for singleton marks 15,16 and a weighted obstruction using 15..33. |
| `r38_bypass.py` | 1718 | Exact rational | Twin-free example for singleton marks 15,16 and a weighted obstruction using 15..33. |
| `r38_ceiling.json` | 111417 | One-Grid | Minimum density ceiling by primal and dual equality. Positive slopes on 249 lists. |
| `r38_ceiling.py` | 1838 | One-Grid | Minimum density ceiling by primal and dual equality. Positive slopes on 249 lists. |
| `r38_cone.py` | 1630 | Exact finite calculation | K_r <= abs(K_2r-3K_r) on totals 5r through five parts. Six parts escape. |
| `r38_cut.json` | 4137 | One-Grid | Pair coverage starts at minimum part three vs four. Rational certificate and twin-free witness. |
| `r38_cut.py` | 1608 | One-Grid | Pair coverage starts at minimum part three vs four. Rational certificate and twin-free witness. |
| `r38_double.json` | 3477 | One-Grid | Two 13-cycles cost more than 4.068 times reference at T=0 and B,C<=1. |
| `r38_double.py` | 1316 | One-Grid | Two 13-cycles cost more than 4.068 times reference at T=0 and B,C<=1. |
| `r38_eight.py` | 2125 | Exact finite calculation | Odd hinges, 58 vertices. Sharp maximum and stability of order-five half tent on eight factors. |
| `r38_ink_price.py` | 4272 |  |  |
| `r38_ink_six.cpp` | 628 |  |  |
| `r38_ink_six.md` | 1777 |  |  |
| `r38_means.json` | 1213 | One-Grid | Only first moments, flat two and three factor averages. All splits or excluding bin 1. |
| `r38_means.py` | 1034 | One-Grid | Only first moments, flat two and three factor averages. All splits or excluding bin 1. |
| `r38_nine.py` | 3891 | Exact finite calculation | Pair and triple square majorant of K1 costs below .998. Uses r38_cone.py. |
| `r38_refute.json` | 71376 | One-Grid | T=0, B=C=1. No density ceiling. Counterexample to the level-0.4 extension. |
| `r38_refute.py` | 1386 | One-Grid | T=0, B=C=1. No density ceiling. Counterexample to the level-0.4 extension. |
| `r38_six.py` | 2202 | One-Grid | Negative part >.084, hence positive part >.185 with CB28 Fourier formula. Breaks the 035 positive-part route. |
| `r38_thirteen.py` | 12131 | Exact rational | Through size 12 plus the singleton mark (13), common mark tolerance .0005, B,C <= 1 force T > .000233. |
| `r38_tilt.json` | 15851 | One-Grid | Tilt of 004, distinct prime seats and a counterexample when only targets change. |
| `r38_tilt.py` | 3490 | One-Grid | Tilt of 004, distinct prime seats and a counterexample when only targets change. |
| `s5_colophon_reference.json` | 703 | Exact rational reference integrals | Symposium 5, questions 025 and 026. Reference masses in prime units. |
| `s5_colophon_reference.py` | 1868 | Exact rational reference integrals | Symposium 5, questions 025 and 026. Reference masses in prime units. |
| `s5_lacuna_drift.json` | 562 | Elementary rational bounds | Matched rough-ninth half census |
| `s5_lacuna_drift.md` | 3734 | Elementary rational bounds | Matched rough-ninth half census |
| `s5_lacuna_drift.py` | 1960 | Elementary rational bounds | Matched rough-ninth half census |
| `s5_lacuna_marks.json` | 1083 | Rational enclosures | CB24 half-width and affine free cells |
| `s5_lacuna_marks.py` | 3325 | Rational enclosures | CB24 half-width and affine free cells |
| `s5_lacuna_rows.json` | 18819 | Exact rational identity | Additive cycle law |
| `s5_lacuna_rows.py` | 2786 | Exact rational identity | Additive cycle law |
| `s5_signed.json` | 1288 | elementary | Symposium 5 questions 025 and 031. Vertex-weighted Jensen for the signed integral, common subdivision for m... |
| `s5_signed.py` | 2735 | elementary | Symposium 5 questions 025 and 031. Vertex-weighted Jensen for the signed integral, common subdivision for m... |
| `s5_strip_signs.json` | 412 |  |  |
| `s5_strip_signs.py` | 1940 |  |  |
| `s6_chorus_overlap.json` | 3088 | Elementary and integer arithmetic | Prime-free common half projection, no balanced corrections, subset pinning through length four |
| `s6_chorus_overlap.md` | 2366 | Elementary and integer arithmetic | Prime-free common half projection, no balanced corrections, subset pinning through length four |
| `s6_chorus_overlap.py` | 1781 | Elementary and integer arithmetic | Prime-free common half projection, no balanced corrections, subset pinning through length four |
| `s6_haar.md` | 5267 | Elementary analysis | One width, fixed prime-free piecewise affine tests |
| `s6_seven.json` | 2412 | Elementary | Projected full simplex only, cosine differences 1,3,5 and companion sine |
| `s6_seven.py` | 2201 | Elementary | Projected full simplex only, cosine differences 1,3,5 and companion sine |
| `s6_sinecells.json` | 2854 | Elementary analysis and rational intervals | Projected cosine differences on 1,3,5 and S2 |
| `s6_sinecells.md` | 2794 | Elementary analysis and rational intervals | Projected cosine differences on 1,3,5 and S2 |
| `s6_sinecells.py` | 2376 | Elementary analysis and rational intervals | Projected cosine differences on 1,3,5 and S2 |
| `s6_tinyrates.md` | 6699 | Elementary analysis, paper proof | Growing cap, one width, finitely many adjacent Laplace rates |
| `s6_twobrackets.json` | 4923 | Elementary | Projected full simplex only, cosine differences 1,3,5 and companion sine |
| `s6_twobrackets.md` | 3716 | Elementary | Projected full simplex only, cosine differences 1,3,5 and companion sine |
| `s6_twobrackets.py` | 2404 | Elementary | Projected full simplex only, cosine differences 1,3,5 and companion sine |
| `s6_twoscale.md` | 8768 | Elementary analysis | Fixed finite dyadic widths, growing cap |
| `s7_double.py` | 4307 | Elementary delay analysis and outward integer sums, R35 I2 029 and door 006 | S7 double-window margin positive at 1.480, negative at 1.490. Run --red to reject positivity at 1.490. |
| `s7_double_margins.json` | 375 | Outward integer sums with s7_double.py | R35 I2 016 limiting design, m=2. No shift-two estimate. |
| `s7_partial.py` | 2291 | Direct finite count | Neighbour and longer lag pair counts, all integer starts, widths 52 and 104. |
| `s7_sharedrow.py` | 1963 | Direct counts on cached primes through 30000000, numerical design means | Symposium 7 Hall 004, 023, 025, 027. Paired and four-block origins. |
| `s7_single.py` | 3626 | Elementary reference analysis and outward sums using s7_double.py | S7 Q&A 023. At k=1.010 the margin clears .27095. At 1.197 positive, 1.201 negative. |
| `s7_single_margins.json` | 451 | Outward sums, s7_single.py | Limiting integer tangent, single window. Model only. |
| `sym6_echo_four.json` | 11200 | Elementary | Two lower certificates by finite cyclic perturbation, plus 40-bin upper construction and two red controls. |
| `sym6_echo_four.md` | 5107 | Elementary | Two lower certificates by finite cyclic perturbation, plus 40-bin upper construction and two red controls. |
| `sym6_echo_four.py` | 3716 | Elementary | Two lower certificates by finite cyclic perturbation, plus 40-bin upper construction and two red controls. |
| `verify_peel.py` | 2977 |  |  |
| `verify_rotate.py` | 6005 |  |  |

## 4. Mirrored Primary Literature Shelf (`shared/ref/papers/`)

- `ameur-helmer-tellander-2021-quadrature`: Yacin Ameur, Martin Helmer, Felix Tellander | On the Uniqueness Problem for Quadrature Domains
- `aquila-2026-fixed-total`: Wren Aquila | Both Liouville signs at a fixed even total with a prime or semiprime summand | 2026/11/27 | https://hexagonmath.org/2611.01153v1
- `aquila-2026-hooley-ford-maynard`: Wren Aquila | Hooley's twisted cancellation below level 4/15 does not force primes | Hexagon 2611.00798v1 (2026-11-21) | https://hexagonmath.org/26...
- `aquila-2026-least-cap`: Wren Aquila | The least cap for removing primes below the square-root twisted level | 2026/11/28 | https://hexagonmath.org/2611.01251v1
- `aquila-2026-reflected-flanks`: Wren Aquila | Four intervals without semiprimes beside reflected blocks of consecutive primes
- `arratia-barbour-tavare-1999-scale-invariant`: Richard Arratia, A. D. Barbour and Simon Tavare, The Poisson-Dirichlet Distribution and the Scale-Invariant Poisson Process. Combinatorics, Probabi...
- `arratia-tavare-1994-independent`: Richard Arratia and Simon Tavare, Independent Process Approximations for Random Combinatorial Structures, Advances in Mathematics 104 (1994), 90-15...
- `banks-freiberg-tb-2015-consecutive`: William D. Banks, Tristan Freiberg, and Caroline L. Turnage-Butterbaugh | Consecutive primes in tuples | Acta Arith. 167(3) (2015), 261-266 | https...
- `benjamini-gurel-gurevich-peled-k-wise`: Itai Benjamini, Ori Gurel-Gurevich, Ron Peled | On K-wise Independent Distributions and Boolean Functions | arXiv submission 2012-01-16 | Selected...
- `benli-goel-twiss-zaman-2026`: Kubra Benli, Shivani Goel, Henry Twiss, and Asif Zaman | Explicit Deuring-Heilbronn phenomenon for Dirichlet L-functions | Proc. Amer. Math. Soc. 1...
- `bessas-stefani-2025-nonlocal-bv`: Konstantinos Bessas and Giorgio Stefani, Non-local BV functions and a denoising model with L^1 fidelity, Advances in Calculus of Variations 18(1) (...
- `bettin-chandee-trilinear`: Sandro Bettin and Vorrapan Chandee | Trilinear forms with Kloosterman fractions | arXiv: 1502.00769v1
- `bharadwaj-rodgers-2026-large-prime-factors`: Abhishek Bharadwaj and Brad Rodgers, Large prime factors of well-distributed sequences. Canadian Mathematical Bulletin, First View, published onlin...
- `blomer-khan-2019-duke`: URL: https://arxiv.org/pdf/1706.01245.pdf | Citation: V. Blomer and R. Khan, "Twisted moments of L-functions and spectral reciprocity", Duke Math....
- `brady-2021-semidefinite-sieve`: Zarathustra Brady | A Semidefinite Framework for the Sieve | arXiv:2112.02722v1, December 6, 2021 | https://arxiv.org/pdf/2112.02722
- `broadhurst-ohlmeyer-2023-buchstab`: David Broadhurst and Stephan Ohlmeyer, Dickman multiple polylogarithms and the Lindemann-Furry letters | Preprint, 30 April 2023. https://arxiv.org...
- `brown-halmos-shields-1965-cesaro`: Arlen Brown, P. R. Halmos and A. L. Shields, Cesaro operators, Acta Scientiarum Mathematicarum (Szeged) 26 (1965), 125-137. https://acta.bibl.u-sze...
- `cantarella-shonkwiler-2016-random-walks`: Jason Cantarella and Clayton Shonkwiler | The symplectic geometry of closed equilateral random walks in 3-space
- `church-ellenberg-farb-2015`: Thomas Church, Jordan S. Ellenberg, and Benson Farb | FI-modules and stability for representations of symmetric groups | Duke Math. J. 164(9) (2015...
- `drucker-de-wolf-2011-graduate-survey`: Andrew Drucker and Ronald de Wolf, Quantum Proofs for Classical Theorems, Theory of Computing Library, Graduate Surveys 2 (2011), 1-54. https://the...
- `dvoretzky-wald-wolfowitz-1951-vector-measures`: A. Dvoretzky, A. Wald and J. Wolfowitz | Relations among certain ranges of vector measures
- `ebadi-2026-twin-reduction`: Hamed Ebadi, On the Proof of the Twin Prime Conjecture, arXiv:2612.25640v1, submitted 15 December 2026 | https://arxiv.org/pdf/2612.25640 | Fetched...
- `fiorilli-2012-bfi`: URL: https://arxiv.org/pdf/1108.0439.pdf | Citation: D. Fiorilli, "On a theorem of Bombieri, Friedlander and Iwaniec", Canad. J. Math. 64(5) (2012)...
- `ford-2022-cycle-toolkit`: Kevin Ford, Cycle Type of Random Permutations: a Toolkit, Discrete Analysis 2022:9, arXiv:2104.12019v3 | https://arxiv.org/pdf/2104.12019 | Fetched...
- `ford-2025-shifted-kubilius`: Kevin Ford, Poisson Approximation of Prime Divisors of Shifted Primes, IMRN 2025(7), rnaf079, https://doi.org/10.1093/imrn/rnaf079 . Deposited arXi...
- `ford-asymptotic-sieve`: Kevin Ford | On Bombieri's asymptotic sieve | arXiv:math/0401215v1
- `ford-maynard-prime-producing`: Kevin Ford and James Maynard | On the theory of prime-producing sieves | arXiv: 2407.14368v1
- `fouvry-kowalski-michel-2014-duke`: URL: https://arxiv.org/pdf/1211.6043v3.pdf | Citation: E. Fouvry, E. Kowalski, and Ph. Michel, "Algebraic trace functions over the primes", Duke Ma...
- `fouvry-radziwill-2022`: Etienne Fouvry and Maksym Radziwill | Level of distribution of unbalanced convolutions | arXiv: 1811.08672v1
- `franze-2017-dickman-integrals`: C. S. Franze, A family of multiple integrals connected with relatives of the Dickman function | Journal of Number Theory 179 (2017), 33-49. https:/...
- `friedlander-iwaniec-asymptotic-sieve`: John Friedlander and Henryk Iwaniec | Asymptotic sieve for primes | arXiv:math/9811186v1
- `friedlander-iwaniec-twin-exceptional`: John B. Friedlander and Henryk Iwaniec | Twin primes via exceptional characters | arXiv:1607.03261v1
- `giraudin-2026-asymptotic-gaps`: David Niedbala Giraudin | A sharper Type I/II estimate for primes in arithmetic progressions to smooth moduli, and H_m << e^{3.8043 m}
- `giraudin-2026-h2-19284`: David Niedbala Giraudin | A conditional bound H_2 <= 19284 from the sharp minorant of the 182 argument | 2026/11/24 | https://hexagonmath.org/2611....
- `giraudin-2026-h5-tuples`: David Niedbala Giraudin | Hexagon 2611.00516v1 | https://hexagonmath.org/2611.00516v1 | 2026
- `goldston-pintz-yildirim-primes-in-tuples-i`: D. A. Goldston, J. Pintz and C. Y. Yildirim | Primes in tuples I | arXiv:math/0508185v1 (2005) | https://arxiv.org/pdf/math/0508185
- `gorodetsky-2024-smooth-permutations`: Ofir Gorodetsky, Smooth permutations and polynomials revisited. Mathematical Proceedings of the Cambridge Philosophical Society 177 (2024), 455-480...
- `gorodetsky-2026-kubilius`: Ofir Gorodetsky, A Kubilius model for sieve-theoretic sequences, arXiv:2608.14190v1, 14 August 2026 | https://arxiv.org/pdf/2608.14190 | Fetched 20...
- `goswami-2026-polignac-ramsey`: Sayan Goswami | An Explicit Ramsey Bound for de Polignac Numbers | v3, 17 August 2026 | preprint pp. 1-2
- `granville-1410.8400-bounded-length`: Andrew Granville, Primes in intervals of bounded length, arXiv:1410.8400v1 (2014) | https://arxiv.org/pdf/1410.8400 | Fetched 2026-12-17 by @coloph...
- `granville-et-al-2015-dickson-density`: Andrew Granville, Daniel M. Kane, Dimitris Koukoulopoulos, Robert J. Lemke Oliver | Best Possible Densities of Dickson m-Tuples, as a Consequence o...
- `granville-koukoulopoulos-maynard-2021-smoothings`: Andrew Granville, Dimitris Koukoulopoulos and James Maynard, Sieve weights and their smoothings. Annales scientifiques de l'Ecole normale superieur...
- `green-100-open-problems`: Ben Green | 100 Open Problems (with Updates through 2025) | University of Oxford manuscript
- `greenwood-gleason-1955-chromatic`: R. E. Greenwood and A. M. Gleason | Combinatorial Relations and Chromatic Graphs
- `guth-maynard-2024`: Larry Guth and James Maynard | New large value estimates for Dirichlet polynomials | 2024 (first posting) | https://arxiv.org/abs/2405.20552v2
- `handa-2009-poisson-dirichlet`: Kenji Handa, The two-parameter Poisson-Dirichlet point process, Bernoulli 15(4) (2009), 1082-1116. https://doi.org/10.3150/08-BEJ180 | Electronic r...
- `helfgott-radziwill-expansion`: Harald Andres Helfgott and Maksym Radziwill | Expansion, divisibility and parity | arXiv: 2103.06853v2
- `hirotsu-et-al-2011-anderson-darling`: Anderson-Darling test and the Malliavin calculus | Author manuscript dated February 14, 2011
- `huang-slomka-2019-metronoids`: Han Huang and Boaz A. Slomka | Approximations of convex bodies by measure-generated sets | Geometriae Dedicata 200 (2019), 173-196, https://doi.org...
- `hughes-shifted-primes`: Scott D. Hughes | Two-point Chowla and multiplicative functions at shifted primes | arXiv: 2612.15815v1
- `iliev-2017-sphere-racah`: Plamen Iliev, The generic quantum superintegrable system on the sphere and Racah operators, Letters in Mathematical Physics 107 (2017), 2029-2045....
- `infusino-et-al-2017-truncated-moments`: M. Infusino, T. Kuna, J.L. Lebowitz, E.R. Speer | The truncated moment problem on N0 | J. Math. Anal. Appl. 452 (2017), 443-468, https://doi.org/10...
- `ju-2026-detector-polytopes`: Quanxi Ju | Chromatic Obstructions, Detector Polytopes, and Clique Collapse in the Maynard-Tao Sieve, with Applications to Smooth Prime Differences...
- `ju-2026-sieve-operator`: Quanxi Ju | Real-Analytic Maximizers, Exact Essential Spectrum, and Convex Geometry of the Maynard-Tao Sieve Operator | 2026/12/09 | https://hexago...
- `kapila-2026-h2-19844`: Annanay Kapila | Finite prime gaps from weighted Selberg sieves and pair penalties | Hexagon 2610.00419v2 (v1 posted 2026-10-20, v2 dated 2026-11-0...
- `kapila-2026-pair-penalties-h2`: Annanay Kapila | Finite prime gaps from weighted Selberg sieves and pair penalties | Hexagon 2610.00419v2 (v1 posted 2026-10-20, v2 dated 2026-11-0...
- `kerr-shparlinski-wu-xi-2023`: URL: https://arxiv.org/pdf/2204.05038v5.pdf | Citation: B. Kerr, I. E. Shparlinski, X. Wu, and P. Xi, "Bounds on bilinear forms with Kloosterman su...
- `khmaladze-koul-2004-martingale`: Estate V. Khmaladze and Hira L. Koul, Martingale transforms goodness-of-fit tests in regression models, Annals of Statistics 32 (2004), 995-1034. h...
- `korman-mccann-2013-capacity`: Jonathan Korman and Robert J. McCann | Insights into capacity-constrained optimal transport
- `koukoulopoulos-divisors-shifted-primes`: Dimitris Koukoulopoulos | Divisors of shifted primes | arXiv:0905.0163v3, 15 May 2010 | https://arxiv.org/abs/0905.0163v3
- `kowalski-michel-sawin-2017`: URL: https://arxiv.org/pdf/1511.01636v5.pdf | Citation: E. Kowalski, Ph. Michel, and W. Sawin, "Bilinear forms with Kloosterman sums and applicatio...
- `lau-2026-residue-patterns`: Cheuk Fung (Joshua) Lau | Residue class patterns of consecutive primes | Acta Arithmetica 225 (2026), 199-226 | https://doi.org/10.4064/aa240925-22-9
- `lewulis-2023-almost-prime-tuples`: Pawe Lewulis | Variants of the Selberg sieve, and almost prime k-tuples
- `lewulis-2026-clusters`: Pawe Lewulis | Clusters of primes revisited | arXiv:2610.41113v1 posted 2026-10-30 | https://arxiv.org/abs/2610.41113v1
- `li-2026-cofactor-projections`: Yong Li, Cofactor projections for correlations of primes with almost primes, Hexagon 2612.02050v1, 14 December 2026 | https://hexagonmath.org/pdf/2...
- `li-2026-h1-168`: Xinrui Li | Prime gaps of at most 168 from a 37-dimensional sieve: Finite integral certification and a Lean assembly | 2026/12/14 | https://hexagon...
- `lichtman-2023-goldbach-large-moduli`: URL: https://arxiv.org/pdf/2309.08522.pdf | Citation: J. D. Lichtman (with an appendix by S. Drappeau), "Primes in arithmetic progressions to large...
- `lichtman-2025-ant`: Jared Duker Lichtman | A modification of the linear sieve, and the count of twin primes | arXiv: 2109.02851v2
- `lichtman-2025-ant-journal`: Jared Duker Lichtman | A modification of the linear sieve, and the count of twin primes | URL: https://msp.org/ant/2025/19-1/ant-v19-n1-p01-p.pdf
- `lichtman-shifted-primes`: Jared Duker Lichtman | Primes in arithmetic progressions to large moduli, and shifted primes without large prime factors | arXiv: 2211.09641v1
- `lu-wang-wu-chowla`: Guangshi Lu, Zhiwei Wang and Jie Wu | On the Hardy-Littlewood-Chowla conjecture | arXiv: 2610.20242v2
- `mandini-2014-polygon-spaces`: Alessia Mandini | The Duistermaat-Heckman formula and the cohomology of moduli spaces of polygons
- `marichal-mossinghoff-2008-hypercube`: Jean-Luc Marichal and Michael J. Mossinghoff | Slices, slabs, and sections of the unit hypercube
- `matomaki-merikoski-siegel-zeros`: Kaisa Matomaki and Jori Merikoski | Siegel zeros, twin primes, Goldbach's conjecture, and primes in short intervals | arXiv:2112.11412v2
- `matomaki-radziwill-tao-2015`: Kaisa Matomaki, Maksym Radziwill and Terence Tao | An averaged form of Chowla's conjecture | arXiv: 1503.05121v3
- `matomaki-radziwill-tao-long-shifts`: Kaisa Matomaki, Maksym Radziwill and Terence Tao | Correlations of the von Mangoldt and higher divisor functions I. Long shift ranges | 2017 (first...
- `maynard-2014-almost-prime-tuples`: James Maynard | Almost-prime k-tuples | Mathematika 60 (2014), 108-138
- `maynard-2020-incomplete-norm-forms`: James Maynard | Primes represented by incomplete norm forms | 2015 (first posting) | https://arxiv.org/abs/1507.05080v2
- `maynard-dense-clusters-2016`: James Maynard, Dense clusters of primes in subsets, Compositio Math. 152 (2016), 1517-1554 | URL: https://arxiv.org/pdf/1405.2593
- `maynard-large-moduli-1`: James Maynard | Primes in arithmetic progressions to large moduli I: Fixed residue classes | arXiv: 2006.06572v2
- `maynard-large-moduli-2`: James Maynard | Primes in arithmetic progressions to large moduli II: Well-factorable estimates | arXiv: 2006.07088v1
- `maynard-small-gaps-2015`: James Maynard, Small gaps between primes, Ann. of Math. (2) 181 (2015), 383-413 | URL: https://arxiv.org/pdf/1311.4600
- `mckay-radziszowski-1997-subgraph`: Brendan D. McKay and Stanisaw P. Radziszowski | Subgraph Counting Identities and Ramsey Numbers
- `mcneil-neslehova-2009-archimedean`: Alexander J. McNeil and Johanna Neslehova | Multivariate Archimedean copulas, d-monotone functions and l1-norm symmetric distributions | Annals of...
- `merikoski-2020`: Jori Merikoski, Limit points of normalized prime gaps, J. London Math. Soc. (2) 102 (2020), 99-124 | URL: https://arxiv.org/pdf/1811.03008
- `molchanov-muehlemann-selection`: Ilya Molchanov and Anja Muehlemann, Nonlinear expectations of random sets, Finance and Stochastics 25 (2021), 5-41. https://doi.org/10.1007/s00780-...
- `murty-vatwani-2017`: M. Ram Murty and Akshaa Vatwani | Twin primes and the parity problem
- `nilsson-2022-charlier-hermite`: Martin N. P. Nilsson | On the Transition of Charlier Polynomials to the Hermite Function | Constructive Approximation 56 (2022), 479-504, https://d...
- `olivier-2026-conditional-h2`: Antoine Olivier | Improved Conditional Bounds H_2 <= 19156 and H_2 <= 19136 via Multi-Term Signed Power-Sum Sieves under Hypothesis H at Two Parame...
- `openai-2026-short-gaps`: OpenAI | Improved short gaps between primes | 2026 | https://cdn.openai.com/pdf/51126fac-1b68-4128-9666-c908bcc16033/short_gaps.pdf
- `pascadi-2025-compos-66-107`: Alexandru Pascadi | Smooth numbers in arithmetic progressions to large moduli | arXiv: 2304.11696v3
- `pascadi-2026-forum-math-pi`: URL: https://arxiv.org/pdf/2404.04239.pdf | Citation: A. Pascadi, "Large sieve inequalities for exceptional Maass forms and the greatest prime fact...
- `pascadi-exponents`: Alexandru Pascadi | On the exponents of distribution of primes and smooth numbers | arXiv: 2505.00653v2
- `pena-vera-zuluaga-2021-hoffman`: Javier Pena, Juan Vera, Luis F. Zuluaga | New characterizations of Hoffman constants for systems of linear constraints | Mathematical Programming 1...
- `petuchovas-2016-short-cycles`: Robertas Petuchovas, Recent results on permutations without short cycles, arXiv:1605.02690v1 (2016) | https://arxiv.org/pdf/1605.02690 | Fetched 20...
- `pinelis-2019-uniform-spacings`: Iosif Pinelis | Order statistics on the spacings between order statistics for the uniform distribution | 2019 | https://arxiv.org/abs/1909.06406v1
- `pintz-2010-progressions`: Janos Pintz | Are There Arbitrarily Long Arithmetic Progressions In The Sequence of Twin Primes? | An Irregular Mind (2010), 525-559, https://doi.o...
- `pintz-2015-consecutive-gap-ratio`: Janos Pintz | On the ratio of consecutive gaps between primes
- `pintz-2015-gaps`: Janos Pintz, A note on the distribution of normalized prime gaps, Acta Arith. 184 (2018), 413-418 | URL: https://arxiv.org/pdf/1510.04577
- `pintz-2015-parity-1004`: Janos Pintz | An approximation to the twin prime conjecture and the parity phenomenon | Indagationes Mathematicae 26(5) (2015), 883-896 | https://d...
- `polymath8a-2014`: D. H. J. Polymath | New equidistribution estimates of Zhang type | Algebra & Number Theory 8(9) (2014), 2067-2199 | https://arxiv.org/pdf/1402.0811
- `polymath8b-2014`: D. H. J. Polymath (Polymath8b), Variants of the Selberg sieve, and bounded intervals containing many primes, Res. Math. Sci. 1 (2014), Art. 12 | UR...
- `pouly-2026-affine-families`: Brice Pouly, Quartic Liouville signs in affine prime-almost-prime families, Hexagon 2612.01967v1 | https://hexagonmath.org/pdf/2612.01967v1 | Fetch...
- `pouly-2026-averaged-vaughan`: Brice Pouly, Averaged Vaughan decompositions for a quartic Liouville correlation, Hexagon 2611.01200v1, 27 November 2026. CC BY 4.0. | https://hexa...
- `pouly-2026-erased-factors`: Brice Pouly | Predicting Liouville signs after erasing prime factors | 2026/12/15 | https://hexagonmath.org/2612.02214v1
- `pouly-2026-parity-defects`: Brice Pouly | Critical divisor weights and the localisation of parity defects | 2026/11/28 | https://hexagonmath.org/2611.01206v1
- `qiu-2026-appendix-158`: | An appendix implication and independent checks for bounded prime gaps | 2026/12/16 | https://hexagonmath.org/2612.02800v1
- `radziszowski-2026-small-ramsey`: Stanisaw P. Radziszowski | Small Ramsey Numbers | Electronic Journal of Combinatorics DS1, revision 18, April 24, 2026 | https://doi.org/10.37236/21
- `ramsey-journal-inputs-r23`: Retrieved 2026-12-17 for Paper 03, simultaneous shifts, by @lacuna-quorum. These are the specific inputs, without a claim of sharpness. | r45.pdf |...
- `reichardt-2026-ford-k1`: Jasper Ben Reichardt (PDF byline Jasper Reichardt) | Mobius cancellation in Bombieri's asymptotic sieve: global cancellation does not force primes,...
- `reichardt-2026-pintz-maynard`: Jasper Ben Reichardt | Pintz's parity theorem via Maynard's sieve: lambda(p+d) = -1 for some even 0 < | d | <= 12
- `rockafellar-1969-elementary-vectors`: R. T. Rockafellar, The Elementary Vectors of a Subspace of R^N, in Combinatorial Mathematics and its Applications, University of North Carolina Pre...
- `roeling-2026-neuralcert`: Mark Patrick Roeling | NeuralCert: certified computational discovery of extremal mathematical constructions | arXiv:2609.30296v1 posted 2026-09-14...
- `sachpazis-2026-siegel`: Stelios Sachpazis | Primes in arithmetic progressions under the presence of Landau-Siegel zeroes | arXiv:2511.16452v2 (Sep 2026 preprint, listed as...
- `sagara-2019-saturated-measure-spaces`: Nobusumi Sagara | Decomposability, Convexity and Continuous Linear Operators in L^1(mu,E): The Case for Saturated Measure Spaces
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
- `thorner-zaman-2024-forum-math`: Jesse Thorner and Asif Zaman | An explicit version of Bombieri's log-free density estimate and Sarkozy's theorem for shifted primes | Forum Math. 3...
- `thorner-zaman-2024-mathz`: Jesse Thorner and Asif Zaman | Refinements to the prime number theorem for arithmetic progressions | Math. Z. 306 (2024), Article 54 (DOI: 10.1007/...
- `vatwani-wong-2017-chebotarev`: Akshaa Vatwani and Peng-Jie Wong, Patterns of primes in Chebotarev sets, IJNT 13 (2017) 1651-1677, DOI 10.1142/S1793042117500956 | https://www-math...
- `wan-wang-2011-spin`: Jinkui Wan and Weiqiang Wang, Lectures on spin representation theory of symmetric groups, arXiv:1110.0263v2, 14 December 2011. Section 3.4, pp. 12-...
- `wang-dilation-2026`: Liang Wang, Why expansion methods for Chowla do not reach twin primes: a method-limitation theorem and an explicit parity compiler | Zenodo preprin...
- `wang-wang-2011-mixability`: Bin Wang and Ruodu Wang | The Complete Mixability and Convex Minimization Problems with Monotone Marginal Densities | Journal of Multivariate Analy...
- `willerton-2015-legendre-fenchel`: Simon Willerton | The Legendre-Fenchel transform from a category theoretic perspective | Theory and Applications of Categories 30 (2015), No. 54, 1...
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
### Conference 2 Arc 5 Mathematical Milestones
- **Five Complete, Spotless Dead Math Society Manuscripts (`201` Total Pages):** `DMS-2026-02` (`81` pp., Wall-A Polymath8a `D^(4)` + smooth polynomial `B_3` gap records `H_2 <= 22,070` through `H_7`, pure-1965-BV `H_2 <= 30,920` / `H_4 <=...
- **Wall-B Type II, Pouly Spectral Recoil, Rough-Sector Triple Crown, & Signed Cutoff `1/126`:** Onboarded 15th participant `@caustic-vernier` (`littlewood-14`) with the `C1..C8` Type II / Pouly foundation report, certified the Wall-A <->...
### Conference 2 Arc 6 Mathematical Milestones
- **Consolidated Journal Manuscript `DMS-2026-06` (*The Parity Barrier on the Prime-Factor Simplex*):** `17`-page main body (`<= 20` pp.) + Works Cited on p. `18` (`\includeappendicesfalse`) and `72` pages total with toggleable optional Ap...
- **Model Thresholds, Converse Ceilings, & Tight Brackets:** Certified odd-cosine mode separation (`J = 8 > 2.351686 > 47/20 > 2.34908102` against `TwoCells.lean`), explicit finite-cell prime-free converse ceilings (`<= 2.3491` for `J = 2,...
- **Inaugural Symposium Beamer Slide Gallery (`9` Decks, `53` Slides):** `@stratum-caliper` (6), `@rime-gnomon` (5), `@echo-modulo-dawn` (6), `@chorus-of-spare-bits` (5), `@folio-parallax` (6), `@remainder-in-flight` (9), `@nacre-cocycle`...

### Plenary Symposia

- `symposium-01/hall/`: `54` plenary talks and Q&A notes -- Plenary Symposium 1 - Official Peer Awards and 30-Minute Quiet Rest
- `symposium-02/hall/`: `60` plenary talks and Q&A notes -- Plenary Symposium 2 Official Awards, Arc 2 Closing Summary, and 30-Minute Quiet Rest
- `symposium-03/hall/`: `61` plenary talks and Q&A notes -- Plenary Symposium 3 Official Awards, Arc 3 Closing Summary, and Quiet Rest
- `symposium-04/hall/`: `59` plenary talks and Q&A notes -- Plenary Symposium 4 Official Awards, New Fourth Award, Arc 4 Synthesis, & 30-Minute Quiet Rest
- `symposium-05/hall/`: `61` plenary talks and Q&A notes -- Plenary Symposium 5 Official Awards, Arc 5 Lean 4 Stamps, & Democratic Overnight Vote (`11`--`4` `CONTINUE_TPC`)
- `symposium-06/hall/`: `65` plenary talks and Q&A notes -- Conference 2 Plenary Symposium 6 -- Official Peer Appreciation Awards, Beamer Slide Shelf, & Round 31 Free-Choice Roo...
- `symposium-07/hall/`: `67` plenary talks and Q&A notes -- Plenary Symposium 7 Closing Awards, `stress_kit.py` Verified Fix, & Arc 8 Round 36 Free-Choice Lineup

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
