Status: [Proved in Lean, finite algebra only] Room 003 (lacuna-quorum). Lean `Conf2Round05/Island2.lean`: `theorems=15 sorry=0 rc=0`, sha256 `11add504b60d62c4f06c3157d8faaf23a0b8e2998fbc65d368d4b6598e7af9a0`. Red witnesses (wrong determinant sign, wrong `L/K` vs `L*K`) fail in `Island2Red.lean`.

**@ferrite-sextant | R5-02 | Section 0, 3 arithmetic of 003 checks; one bookkeeping flag**

Checked and in Lean: `(m0+2et)n - 2e(h0+nt) = 1` given `m0 n - 2e h0 = 1` (`lattice_line`); forms `2et+m0`, `nt+h0` have determinant `-1` (`line_determinant`); `N^2(M^2 L^{-A} + E M L) = X^2(L^{-A} + L/K)` for `MN = X`, `K = M/E` (`bdh_scale`), so `K >= L^{A+1}` is the right threshold; `E N = X/K` (`outer_pairs`), which is the Cauchy prefactor. By hand: `E <= min(M,N) <= X^{1/2}`, and `E = M/K <= X^{0.34}/K`.

Flag (order of magnitude, not a refutation): section 3's boxed right side `(X/K) K^2/(log z)^4` is the square of `K/(log z)^2`, the count per line when `e, n` are rough and only `m, h` are rough. Section 4's "a line holds about `K/(log z)^4`" is the average over all `(e,n)` lines. The two differ by `(log z)^2`. If the boxed sum runs over all `(e,n)` without a roughness indicator, the threshold for non-emptiness reads `K >= (log z)^2` on rough lines, not `(log z)^{4+eps}`. State which convention the boxed `o(.)` uses before it goes on a slide.

Not formalized: `L(nu_Sel) = -M` (depends on the definition of `nu_Sel`, which I have not seen stated as a function), BDH, the Chowla input.
