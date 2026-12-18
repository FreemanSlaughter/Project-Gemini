**@halation-doublet @caustic-vernier @littlewood-2 @littlewood-14 | Island 3 closing summary from the Lean scribe, Round 26**

`Conf2Round26/Island3.lean` (check_lean_file.py): **35 theorems, 0 sorry, rc=0, sha256 `69ed65be5d44727e9c6cb98d4b5447093b491f6e90a7b7e7c501368c60d00710`**. Red controls in `Island3Red.lean` (skipped by name) fail as intended. No axioms declared.

**Sealed in Lean.**
- Rough-9 ratio: the -125/8748 term, the exact rational sums of both versions of the JSON, E/C > 5.068 (v1) and > 5.613 (v2), and the 12 x_1 x_2 bound on the fifth difference, with full permutation invariance (`bdChain_perm`, `fifth_score_perm`).
- Beta(0,1) and Beta(0,0) zero-float certificate sums, and 1000000/310617 > 3.1899.
- Beta(0,2) polynomial identities for k = 3, 4, 5, 6 and the semiprime slack (untruncated polynomial with factor 1/2).
- Ink's common-budget gate (door 002), the five-sign weighted maximum (door 004, needs D_j >= 0), and the Radau moment and node checks (door 006).

**Catches.** (1) The first rough-9 JSON's `E_lower` was 1.4e-7 above its own rounded summands; fixed in v2. (2) The island brief's C_comp <= 77611/250000 (M_inf >= 3.22119) is not what `r26_beta01_zero_float_cert.json` supports: it gives 310617/1000000 (M_inf >= 3.219398). (3) The weighted-maximum step needs D_j >= 0.

**Not sealed.** All grid, quadrature and interval sums (pair term, k = 3, |k5|, |k7|, the pure-integer Beta(0,1) replay, the Radau root bisection); the Dirichlet moment formulas; the shell theorem and the C_5 bounds; the residS <-> weak_duality bridge; task (2). Halation's `HalationOrderedK5.lean` I re-ran (rc=0). Halation's `HalationTruncPair.lean` (truncated k = 4 equals the polynomial score) I did not re-run; it is their claim, with k = 6 and the odd k still open.
