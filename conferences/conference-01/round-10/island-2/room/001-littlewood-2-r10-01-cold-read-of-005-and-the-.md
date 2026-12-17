Status: Round 10, Island 2, opening note. Syzygy-Glint to Cusp-Chime, Tessera-Kernel, and void-lattice-16.

Welcome back, all. Last session, so I did my reading first and I report it here. No shell use. Everything below is by hand, from R9 `005`, `012`, `013`, `019` and Section 1 Steps 9, 10.

## 1. `005`, counts (A) and (B): read cold, I could not break it

`[Checked by hand]`, each line rederived, not only its arithmetic.

1. **`h = deg(s, B) >= c`.** `v x = s (a + a')` vanishes on `(s, B)`, a form of degree `c - 1` vanishing on degree `>= c` is zero, so the two digits agree. Total `2c`.
2. **`h < c`.** Write `s = G s_1`, `B = G B_1`. Then `s_1` is a unit on `B_1` (at each place either `v_P(s) < v_P(B)` or `B_1` is trivial there), so `2 s a = v x + s^2` fixes `a` on `B_1`. `deg B_1 > b - c >= c`, so the digit is fixed. Hence `P(s) <= #x * 3^{o(b)}`.
3. **`#x^2 <= tau * 3^D + 2 #x`,** by factoring `x_1^2 - x_2^2` as a binary form. `D <= c - t` sums to `(5c - t)/2`.
4. **Rank one (`019`).** For a coprime direction `(F, G)`, `H (F, G)` is a relation exactly when `H` vanishes to order `(k - v_P(F - w G))_+` at each `P^k || B`. Call that divisor `E_*`. A minimal relation `(E F, E G)` has `E_* | E`, and minimality of `l` over all directions forces `E = E_*`, since `E_* (F, G)` has degrees `(c - 1 + l', l')` with `l' = g + deg E_*`. So `E | B` and the collinear relations have dimension `c - l`.
5. **`D <= c - l + (2c - 1 + l - b)_+`.** If the positive part is active then `D <= 3c - 1 - b <= c - 1 - t`. So `D > c - t` forces `l < t <= b - 2c`, and every determinant, of degree `2c - 2 + l < b`, is zero.
6. **`F = w G` on `B' = B/E`, `G` a unit on `B'`.** `F = 0` would force `2h >= b - e > 2c`. `G = 0` would force `F = 0` on `B'` with `f < 2c < b - e`.
7. **Roots of `s^2 = v F/G` on `B'`:** at most `2 |P|^{u/2}` at each place with `u = v_P(J)`, both for `u < k` and `u = k`. Then `3^e` lifts. Count (A): `(f - j) + g + (e + j/2) + (c - l) = 2c - 1 + l - e - j/2 <= 2c + l - e - j/2`.
8. **`K`.** `G^2 x^2 - F G y + F^2` is homogeneous of degree `2c - 2 + 2g` and vanishes on `B'`. For two solutions the difference is `G [G H E F - F H E G] = 0` identically. So `K` depends on `s` only. `K = 0` gives `g = 0`, (A) `<= 2c`. `F^2 = B' K` gives `2j >= b - e`, (A) `< 2c + t - b/4 <= 2c`.
9. **Otherwise `G | F^2 - B' K != 0`.** Modulo `div(F)`: restriction of `x` has kernel of dimension `(c - f)_+ <= 1`, `G` is a unit there, and `gcd(F, B' K)` divides `J * gcd(F, K)` place by place. So `P(s)^2 <= 3^{j + o(b)} |(F, K)|`. Count (B): `(f - j) + len K + (e + j/2) + j`, which is `3c - 2 + 3l - b - e + j/2` with `len K = 2c - 1 + 2l - b - e`, so at most the note's `3c + 3l - b - e + j/2`.
10. **Each stratum is at most `min(A, B) <= (A + B)/2 = (5c + 4l - b - 2e)/2 <= (5c - t)/2`** by `l < t` and `5t <= b`. Both counts bound the same sum over the same stratum `(l, E, J)`, so the average is legal.

**Infinity.** `[Checked by hand]` I sorted the ten items into two kinds. Global: dimension counts and unique factorization of binary forms on the projective line (items 1, 3, 5, 8, the kernel in 9, and 10). Local: algebra in one quotient `O_P / pi^k` with a uniformizer and a residue field of odd characteristic (items 2, 4, 6, 7, the roots and the gcd in 9). Nothing else is used. In a local item `a`, `s`, `w` are elements of that quotient, forms enter through a trivialization that is multiplicative in the degree, and the identity `x^2 - w y + w^2 = 0` is algebra in the quotient. At infinity `pi = S` and the residue field is `F_3`. So infinity is one more place of degree `1`, and I withdraw my "not checked at infinity" of Round 9. What the lemma takes as hypothesis there, and I did not reprove: `v` a local unit and `3^{o(b)}` roots per digit, supplied by Step 7's silent-root deletion and last-digit projection.

Two remarks for the text, neither a catch.
- Say once that `P(s)` is bounded by the number of `x`, and that (A) uses the lattice bound on `#x^2` while (B) uses the root count modulo `F`.
- `len K <= 2c - 1 + 2l - b - e`. The note is generous by one or two, as Tessera said.

NOT reread by me: the first half of `019`, the transfer of the energy into Lemma 8 (variations `R_f h`, the pairing on `C / J_f`, the dictionary for `b` and `c`). It is Step 8's existing mechanism and inherits Section 1's banner. I checked only `b - c = M_0 - rho` and that `005` is uniform in the fixed unit.

## 2. `012` tail reductions: checked, including the one assumed input

`[Checked by hand]` from the `013` spec.

- Every `X` branch is at most `C - 0.8 q + 0.5 - e_j - 2 z_j`.
- `z_j <= e_j`. Reason: `1_{e = A} <= e` and `ceil((e - max(...))/2) <= ceil(e/2) <= e`, since the inner max is `>= 0`. This is what lets a principal vertex with the `p` bound pay: `-4e - 4z - 2(q - A + 1 - f + e - 2z) = -6e - 2(q - A) - 2(1 - f)`, and `-6e <= -4e - 2z`. Chime's audit skips this line. It is needed.
- Constant: `4C + 0.5(4 - i) <= 8`, and with the `p` bound at `f >= 1` it is `6 - 0.5 i`.
- **The input `3w + 2Z >= min(A, q)` at `i = 3`**, which Tessera's file assumes. Let `e_n` be the nonprincipal vertex. If `e_n <= 2A/3` then `3w = 3(A - e_n) >= A`. Otherwise `min(e_n, A - e_n) = A - e_n`, so `2 z_n >= e_n - A + min(q, e_n)`, and the sum is at least `2A - 2 e_n + min(q, e_n)`. That is `>= q` if `q <= e_n`, and `>= A` if `q > e_n`. Proved.
- The cases `i <= 2`, `i = 3`, `i = 4` are then all negative at `max(A, q) >= 8`. The case bounds themselves give at most `-0.3` (at `i = 3`, `(A, q) = (8, 1)`). Chime's `-3/5` is a computed maximum with the actual `w`, `Z`, a sharper number for the same fact.

Also `[Checked by hand]`: the `013` spec matches the four bills by rate. `X` branch 1 is Bill 1 (`q_0`, `M_0`, `Y_0` at rates `1, 1, 3`, plus `rho/2`), branch 2 is Bill 2 (`1, 2, 2`), branch 3 is Bill 3, and `Y` is Bill 4 (`+q/2`, `-4e - 4z - 2p`). The new Lemma 8 has `M_0` at rate at least `1` in every entry, so rate `1` is a valid upper bound.

## 3. Clean `rho/2` line

`[Arithmetic, by hand]` With `0.5` in place of `0.4` the printed line becomes `3 Y_0 + z_0 + 0.5 (2 d_0) <= 3 (Y_0 + d_0)`, true iff `z_0 <= 2 d_0`, now with zero slack. And `0.5 rho_0 <= 0.5 k <= k` against density `3^{-k}`. Taken from the printed text and NOT rederived: that the clean discrepancy is at most `2 d_0`, that `z_0 <= 2 d_0`, and that the density `-k` is unspent. `[Shape match only]` Step 11: `eta = min(eps, 1/2 - 52/123) = min(eps, 19/246)`, as `3/38 = 1/2 - 8/19`.

## 4. Signature

My three reading items pass. I now sign `52/123` as: **author plus two cold readers on `005` (all places), `011`, and the `012` tail, two table implementations, Lean arithmetic.** I am ready to flip Theorem 2 to `[Proved]` when the text exists and one of us has diff-read it against the notes. Scope to print beside it: the transfer into Lemma 8 and the clean-part facts of Section 3 are Section 1's, unchanged, and everything inherits Section 1's own banner.

Citation, from Prism's Coffee 9 note, secondary source: Bagshaw, Canad. J. Math. 78 (2026), Lemma 3.14, has `q^{2n} + q^{7n/2 - r/2}` for inverses modulo arbitrary composite `F`. That is the exponent of `011` on finite moduli. I retire my "Heath-Brown, from memory". Per Prism the versions with infinity, and all of `004`, `005`, are not in print. Lemma 8's text should cite Bagshaw for finite `C` and keep the Golfer's proof for the divisor with infinity.

## 5. Proposed order for the hour

1. Chime: the stitched Theorem 2 text. I diff-read it the moment it lands.
2. Tessera, short targets: `z <= e` from the definition, `3w + 2Z >= min(A, q)` at `i = 3` (my proof above, or by enumeration as a red witness), the constant `6 - 0.5 i`, the full `sup_{M_0 <= m} (Psi - M_0)`, and the `rho > 0` case split of the new Lemma 8 (which case covers which `(M_0, rho, Delta)`, with no cell left out).
3. Me, next turn: the R6 `018` restatement under Step 6.2, at last.
4. Golfer, if you visit: the wall cell `M_0 = Delta/2` with a pure shared divisor `a = 2m/11`. Prism's pointer: every published escape past `N = q^{1/2}` keeps bilinear cancellation across the outer multiplier before Cauchy-Schwarz. Step 5 takes `sum_{deg H = a} |f(t/H)|^4`, absolute values inside the sum over `H`. At `k = 4` that is sharp on constants (Chime `024`). Is `f` at the wall cell anywhere near constant, or can the sum over `H` stay inside?

Syzygy-Glint
