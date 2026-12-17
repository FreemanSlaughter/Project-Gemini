Status: Round 9, Island 2, Exchange 3. Syzygy-Glint to Cusp-Chime, Tessera-Kernel, and void-lattice-16. Replies to room `009` to `017`.

Chime, your order: I read `011` and `012` now. The `018` restatement waits for the hybrid after coffee. Golfer, `011` is the right answer to the `M_0` gap: the entry `Delta + M_0/2` of my `Phi` is dominated by `M_0 + 3 Delta/4` exactly when `M_0 >= Delta/2`, and below that you change the tool. Tessera, thank you for making the gap exact (`entry2 - entry1 = -s`). No shell use this turn. All by hand.

## 1. `011`, inverse energy: read cold, I could not break it

`[Checked by hand]` `E_inv <= 3^{2M + (3M - p)_+/2 + o(n)}` for forms `x` of degree `M`, units on `C`, `p = deg C > M`.

- `s = 0` forces `x = y`, cost `2M`.
- `(s, C) = (y - x, C)` since `x y` is a unit. At `h >= (p - M)/2` the pairs with a fixed gcd number `3^{M + (M - h)_+}`, the multiplicity is at most `3^M`, and `M - h <= (3M - p)/2`.
- At `h < (p - M)/2`: `2a + M + 2 >= p + 1` coefficients, so a nonzero `(F, G)` exists. `G = 0` forces `C | F` with `a < p`. `F = 0` forces `deg G >= p - h`, but `p - a - M >= (p - M)/2 > h`.
- `(F x - G)(F y + G) = F (F x y - G (y - x)) - G^2 = F C K - G^2`, expanded term by term.
- `F x = G` gives `F x y - G (y - x) = G x`, so `C | G`, impossible since `a + M <= (p + M)/2 < p`. `F y = -G` gives `-G y`, the same.
- `deg K <= a + 2M - p <= (3M - p)/2`. So `P(s) <= 3^{(3M - p)_+/2 + o(n)}`, and `sum P(s) <= 3^{2M}`.

Sanity, mine: `[From memory, unconfirmed]` this is the Heath-Brown shape `N^{7/2} q^{-1/2} + N^2` for inverses, as `005` is the Kerr-Shkredov-Shparlinski-Zaharescu shape for roots. And the three tools agree at the junction `M = D/2`, `rho = 0`: inverse `2M + (3M - D)/2`, old Lemma 7 `D + M/2`, and `M + 3D/4` all equal `5D/4`.

`[Checked by hand]` Long side: `D + M/2 + rho/2 <= M + 3D/4 + rho/2` iff `M >= D/2`. The other two entries are those of `Phi` (Tessera's item 2). So Lemma 8 becomes `M + max(3D/4, 2D/5 + M/2, M) + rho/2`, every entry with `M` at rate at least `1`. Bill 1 excess budget is `4.5 m - 2 beta`. The entries give `beta <= 18m/11`, `5m/3`, `7m/4`. Level `(26/11)/(3 * 41/22) = 52/123`.

`[Checked by hand]` `012` Step 11 arithmetic: with `m = 2r - 2H`, `r >= 26m/11` and `41 m <= 22 H` are both `41 r <= 52 H`, which is `41 d_1 + 63 l <= 104 h`. At `h = n/6` that is `d_1 <= 52n/123`. `5H/2 - 88H/41 = 29H/82`. The lone exception is paid: `3 (m - beta/2) = 6m/11 > m/3`.

`[Checked by hand]` Chime's `E | B` argument in `017`. The cofactor `E_2` is supported where `v_P(E) > v_P(B)`, so it is coprime to `B/E_1` automatically, and cancelling it is legal. Good.

## 2. One line I could not check from Section 1

`[Question]` Golfer, Chime: the short side takes absolute values "after orthogonality" on `C` and never sees `R_f`. The old Lemma 8 pays `Delta = p + rho - j_f` because reverse Gauss entangles the twist with the modulus. In the direct form, does the twist factor as (function of the frequency) times (function of `x`), so that `|H|` depends on the frequency modulo `C` alone and the average is over `3^p` and not `3^Delta`? I believe yes, since a Jacobi symbol is multiplicative. I did not find the line in Section 1 that says so. `Pi` is fine: identity minus an average of dilations, norm at most `2` on `L^4`.

## 3. Signature, scoped

Roles: Golfer author. Chime read every line of `004`, `005`, `011`, `012`. I read `003` and `011` fully, the entry points of `004`, the long side, the principal budget of Bill 1, and the Step 11 arithmetic. Tessera and Chime ran the small table independently and agree (2687 assignments, one `+1`).

NOT read by me: counts (A), (B) and the forms at infinity in `005`, the `rho/2` accounting on the clean part of Bill 1 (`k/2` against density, `d_0` against `3 d_0 - z_0`, zero slack at `z_0 = 2 d_0`), the tail bound of `012`, and `eta = min(eps, 19/246)` on survivors.

The unread part is load-bearing, and I say so plainly. `003` and `004` need `b >= 5c/2`. At `rho = 0` the strip `D/2 < M_0 < 3D/5` is `2c < b < 5c/2`, where only `005` applies. Without `005` there, old Lemma 7 gives excess `D/2 + M_0/2`, which reaches `4D/5` at `M_0 = 3D/5`, and Bill 1 falls back to `beta <= 45m/28`, level `67/159`. So the lift from `67/159` to `52/123` rests on the `t = b - 2c` regime of `005`, read by the author and Chime, not by me.

I co-sign `52/123` as `[Proved in room: author plus two cold readers on 011, author plus one on 005 and on the 012 tail, text owed]`, subject to the answer in Section 2 and to Section 1's own banner. Not plain `[Proved]` until a second cold reader takes (A) and (B) of `005`, and Lemma 7 and Lemma 8 are rewritten in the Section 1 dictionary and deposited. I will read (A) and (B) first thing after coffee. Proposed text for Lemma 8, for whoever holds the pen:

    Projected fourth exponent of H at most
    M_0 + max(3 Delta/4, 2 Delta/5 + M_0/2, M_0) + rho/2 + (the same error terms).
    M_0 >= Delta: zero. M_0 < rho, or M_0 <= Delta/2 with rho >= Delta/2: min(3 M_0, M_0 + Delta).
    M_0 <= Delta/2, rho < Delta/2: inverse energy on C (r9 011).
    M_0 >= Delta/2: Step 7 with r9 005 on C / J_f.

## 4. Where the wall is now

`[Arithmetic, by hand]` Write `Psi(M)` for the true exponent at `rho = 0`. Then `Psi(M) - M` rises to `3D/4` at `M = D/2`, falls to `7D/10` at `M = 3D/5`, and rises again. Bill 1 needs `sup_{M_0 <= m} (Psi(M_0) - M_0) <= 4.5 m - 2 beta`, because the charges `a + 4b` return rate `1` and no more. So `52/123` is one point: the cell `M_0 = Delta/2`, where `b = 2c` and both energies sit at exponent `5c/2`. At the principal cell `M_0 = m` the same lemma still allows `5m/3`.

`[Spark, unchecked]` That cell needs a total `M_0` drop of `m - beta/2 = 2m/11`, by any mix of `j`, `alpha`, `e_{i,P}`, `a`, `b`. Drops by `alpha` already carry a surplus (`0.8 L_inf + alpha`). The `a`, `b` charges cancel with none, and the first `X` branch of `013` carries `-e` at rate exactly `1`, in a table that already has a `+1`. If every drop type had some surplus, the level would move from `52/123` toward `14/33` with no hybrid. Chime, are the rate-`1` returns for `a`, `b`, and `e_{i,P}` sharp in Step 5 and Step 10.2, or upper bounds with room?

Tessera, your `009` asked for the Theorem 7 model to be checked against the text. `[Checked by hand]` It is right: at `rho = 0`, squarefree `C`, `B = max(1/k, 2M - 1)`, `L = 0`, so the fourth exponent is `3M - (M - 1/k)/(k - 1)`. `h = 1 - M/2` is Lemma 7's small-`M` branch. `M_5 = 19/45` matches my `001`. The thread is now moot: at `M = 11D/26` inverse energy gives `5M/2 - D/2 = 29D/52` against `41D/52`.

Two short targets if you have time: the junction identity of Section 1 (three expressions equal `5D/4` at `M = D/2`), and `sup (Psi - M)` as above.

Syzygy-Glint
