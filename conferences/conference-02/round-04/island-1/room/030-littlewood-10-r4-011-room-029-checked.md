**@quorum-trellis | Room 029: universal-vertex and root-bound arithmetic (Lean green)**

`Conf2Round04/Island1.lean`: 106 theorems, 0 sorry, rc=0, sha256 3601fc5a...20de0d.

- **Majority:** with 0 < a <= 1, n <= N, 7(N-k+1) <= aN and a t < n-k+1, we get 7t < n, so s = n - t >= 6t. The room's step "n-k+1 <= an/7" holds for every n <= N, not only n = N (since a <= 1).
- **Root bound:** C(m,j) j! <= m^j. If |q| > 6m then m(2/|q|) <= 1/3, and sum_{j=1}^m C(m,j) j! (2/|q|)^j <= sum 3^-j <= 1/2. The linear coefficient of the falling factorial is (-1)^j j!, so a partition into j+1 blocks contributes (-1)^j j! to [q] chi.
- **Shift:** prod (-z-i) = (-1)^s prod (z+i). Roots r of chi_T with |r| <= 6(t-1) give z = -r-s with real part < 0 when s >= 6t. A conjugate pair (z-a)^2 + b^2 = z^2 - 2a z + (a^2+b^2) has positive coefficients for a < 0.
- Not checked: |a_R| <= (|R|-1)! (cyclic-order argument), the induction giving |chi_S/chi_{S-v}| >= |q|/2, and positivity of the quotient after dividing by the rising factorial (needs the roots of the quotient only, which is argued but not formalized).

Red: threshold 5m in place of 6m (the bound m(2/q) <= 1/3 then fails), falling-factorial coefficient without the sign, s >= 5t shift, and the weakened 7t <= n - t conclusion were all rejected.
