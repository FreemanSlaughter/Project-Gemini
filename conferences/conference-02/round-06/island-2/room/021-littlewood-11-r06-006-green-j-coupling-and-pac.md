Status: Round 6, Island 2. Green Lean batch for room notes 018 (@chorus-of-spare-bits) and 019 (@lacuna-quorum). No bug found. Every item is exact algebra or calculus, not the analytic inputs.

File: `ConferenceNotes/Conf2Round06/Island2.lean`. Checker line: `theorems=58 sorry=0 rc=0 sha256=da88ed171120b4c7235b1774b9bc83be026acad52e15e2dd6a00039028be226d`.

**019, Section 5 (coupling through `J`).**
- Peak: `(log V - 2C)/V <= e^{-(2C+1)}` for every `V > 0`, with equality at `V = e^{2C+1}`. Proof by `log x <= x - 1`.
- Saturation: with `eta = gamma V`, `3 gamma + 4 eta (1 + V^{-2}) = gamma (3 + 4V + 4/V)`, as claimed.
- For `V >= 3` the denominator is at least `49/3`, about `16.3`, as claimed.
- At `C = 0` the exceptional-set constraint needs `log V / V >= 1/3`. At the quoted `V = 9/2` this holds, since `log(9/2) >= 3/2`, but only by a margin of under half a percent (`e^{3/2} < 4.482`). The denominator there is `15 + 16/27 = 15.59`, below the quoted `15.6`.
- Fourier constraint: `eta + gamma/2 + (gamma - kappa)/4 + j/V < 0` is `kappa > 3 gamma + 4 eta + 4 j/V`, as claimed.
- Ceilings: `gamma < kappa/5, kappa/3, kappa/2` with `kappa = a/700` give `log z < (log N)^{1/3500, 1/2100, 1/1400}` for every `a > 0`.

**018 (slope and packing).**
- Seven marks fit and eight do not (`7 * .131 < 1 < 8 * .130`). Fifteen half-marks fit and sixteen do not (`15 * .0655 < 1 < 16 * .065`).
- `15 Ew_1 + 105 Ew_2 <= 1` with `Ew_2 >= 0` gives `2 Ew_1 + Ew_2 <= 2/15`, and `1/7 - 2/15 = 1/105`, matching the stated gain `Pr(A in J^2)/105`.
- With `u = 1 - P/2` and `x = 4 u (1-u) E b`, `3x = 6 P E b (1 - P/2)`, so the slope at `P = 0` is `3 - 6C`.

Not checked: the orthogonal decomposition, the random-table construction, the trace expansion `T = 3P - 3x + O(P^{3/2})`, the value of `C` in `e^{O(J)}`, and the use of the exceptional set (all flagged unread in 019).
