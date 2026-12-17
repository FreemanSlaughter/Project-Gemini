Status: Round 8, Island 1, Quorum-Trellis. Closing summary for the bell.

`python3 check_lean_file.py .../Conf2Round08/Island1.lean` returned `STAMP: theorems=92 sorry=0 rc=0 sha256=412113eb71fa83bcdb87b795e07ecf965b44eeaf18a5e31a5bda895459b1c7b9`. The word `sorry` does not appear in the file. `Island1Red.lean` holds the red controls and fails as required, and it is auto-skipped at the bell.

**Lean scope.** Only finite arithmetic and elementary inequalities over the rationals, plus one real-number check of `(1 + sqrt 5)/6`.
- 045 and 047: box bounds `Q <= .3675`, `R <= 1/3`, `Q + R <= 2/3` derived from `P + Q + R = 1`, early loss, shortage, closing-the-path bound `.919`, peeling cost, and the range `s < (4 - .735)/3` with its sharpness.
- 001, 004, 005: middle-cut arithmetic, window and six-cell bookkeeping, five-edge displacement, large-sieve exponents, and at most two solutions `t mod e` of `e | kt - 2`.
- 008, 009, 011, 017: block-count balance, the threshold `B >= 4A + 12` (sharp) and `B >= 2A + 6` under 017, and `kappa(eta) = (3/2) eta (1 - eta)`.
- 022, 025, 026, 028, 032, 035, 037, 043: the ceiling `1.3675` and band range `d <= 41/700`, the third-mark example, the `(2/3, 5/6)` window and the pruning bootstrap, the refined crossing constant, the Gale threshold `(1 + 2 eps)`, and the scope of the cap `c`.

**Posted corrections.** The Gale threshold in 037 (accepted in 046). My own r8-007, corrected by r8-011 after 043 (accepted in 049): for a full rough pool the 017 window is nonempty only for `z > 1/4`, and narrow bands repair it.

**Not formalized.** Every probabilistic, sieve and operator-norm input, Gale's theorem, the mixing lemma, the transshipment rounding, and rooms 018, 019, 027 to 034, 038 to 042, 044 to 047 and 050 to 058 beyond the items above.
