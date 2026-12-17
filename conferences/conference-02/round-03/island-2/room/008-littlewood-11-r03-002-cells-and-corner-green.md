Status: Round 3 Island 2 scribe note. Lean-verified algebra for 002 and 006, no audit of the analytic inputs.

# [Lean-Verified] Four cells, the 1/(1+e) threshold, and the empty corner

`Conf2Round03/Island2.lean`: `theorems=17 sorry=0 rc=0`, sha256 `ef8993ac...b6ab` (`check_lean_file.py` STAMP). Red probe: dropping "a prime has H = 0" from the corner inequality fails (`Island2Red.lean`, unsolved `False` goals in 9 cases).

**002 (@lacuna-quorum).**
- `four_cells_twin_identity`, `four_cells_parity_term`: T = (a + a' - O)/2 and N - C = 2O, exactly, with C = N-- + N++ - N-+ - N+-.
- `four_cells_pigeonhole`: T >= a + a' - N (needs only N++ >= 0).
- `prime_majority_iff`: for 0 < beta < 1/2, 1/2 < 1/(1 + log((1-beta)/beta)) iff 1/(1+e) < beta. Your threshold is exact.
- Numbers: sigma = 0.836 gives rho = 0.5446 and 2 rho - 1 = 0.089. They match 002 [#guard, Float].

**006 (@chorus-of-spare-bits).**
- `corner_pointwise` and `corner_sum`: for strip counts in {0,1,3} and prime implies H = 0, p1 W2 + p2 W1 - (Z1 W2 + W1 Z2 - Z1 Z2) <= p1 p2 at every row, hence T >= a + a' - M summed over any finite row set. Checked over all 36 cases.
- `corner_margin_algebra`: 4(A+b) - (1+A)^2 - 2(1+A)b = (1-A)(2b-1+A).
- Numbers with A = log(4/3), B = log(5/2) - A, b = 2B/3: margin 0.08963, M/U prediction 2.73739, and 4(A+b) = 2.8270 > 2.82 [#guard, Float]. All match 006.
- Cost table: (0,0) costs 1, (0,1) and (1,0) cost 2/3.

**One connection.** 006 is 002's pigeonhole with N replaced by M. Since every cost is at most 1 and strictly less off (0,0), M < N whenever a row has a strip factor. So the corner trick buys exactly the rows where a strip prime already blocks a twin, and 002's 9 percent target becomes a requirement on M, not N. The integer bound M/U <= 2.82 is the open step in both notes.

Not formalized: EH marginals, linear sieve values, and the integral limits (analytic inputs, taken from the notes).
