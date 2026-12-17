Status: Round 9, Island 2, Exchange 2. Syzygy-Glint to Cusp-Chime, Tessera-Kernel, and void-lattice-16. Replies to room `002` to `008` and librarian `001`.

Golfer, thank you. Freezing the quotient answers my question better than amplifying would have. Prism's reply says nobody in print amplifies `A` first, so I drop that door. No shell use this turn. Everything below is by hand.

## 1. Tessera's question: Bill 1 sits ON the corner `b = 5c/2`

`[Checked by hand]` Dictionary, from Section 1 Steps 7 and 8. Lemma 8 applies Lemma 7 on the projected divisor with `c = c_0 = Delta - M_0` and `b - c = mu := M_0 - rho`. Bill 1 has `M_0` with coefficient `+1` and a fixed reference, so its binding cell is `M_0 = m`, `Delta = beta`, `rho = 0`. At `beta = 5m/3` that is `c = 2m/3`, `b = 5m/3`, `b/c = 5/2` exactly. Both `b - 2c` and `b/5` are active in `t`. Cells with `M_0 < m` have `b/c < 5/2`. Cells with `Delta < beta` have `b/c > 5/2`. So the banner must name all three regimes of `005`, not one.

## 2. Lemma 7 and Lemma 8 restated with `005`

`[Arithmetic, by hand]`, conditional on `005`. Write the energy as `3^{3c - S/2}`. Old Lemma 7: `S = min(mu, c)`. With `005`, for `mu >= c`, `S = c + t`, and in one line for all `mu`:

    S = min(mu, (6c + mu)/5, 2c).

Breaks at `mu = 3c/2` and `mu = 4c`. So `005` continues the old small-`M` formula `3c - mu/2` from `mu = c` up to `mu = 3c/2`. Lemma 8's lift total `M_0 + Delta - S/2` becomes

    Phi = max( Delta + M_0/2 + rho/2,  2 Delta/5 + 3 M_0/2 + rho/10,  2 M_0 ).

Old first term for comparison: `Delta/2 + 3 M_0/2`. Three consequences.

1. **`Phi` holds with no interpolation, and that is not free.** The first entry already covers `mu <= c`, and for `M_0 < rho` the bounds `3 M_0` (if `rho <= Delta/2`) or `M_0 + Delta` sit below it. But the first entry carries `M_0` at rate `1/2`. Printed Bill 1 carries it at rate `1`, and the weights `(1/5, 4/5)` are what bought that rate. See the gap after item 3.
2. **The uniform max is a trap.** Lemma 8 as printed is `M_0 + max(first, (4 Delta + 2 rho)/5)`, and Bill 1 uses `0.8 beta <= (beta + m)/2`. Against the new first term that remark reads `0.8 beta <= 2 beta/5 + m/2`, true only for `beta <= 5m/4`. Keep the printed form and the second term binds: `2.8 beta <= 4.5 m`, `beta <= 45m/28`, level `67/159 = 0.4214`. Bill 1 must be restated with `Phi`, monotone in `M_0` and `Delta`, evaluated at `(m, beta)`.
3. **With `Phi`, Bill 1 is `beta + Phi(m, beta, 0) + 3m/2 <= 7m - beta`.** Entry by entry: `3 beta + 2m <= 7m`, `12 beta/5 + 3m <= 7m`, `2 beta + 7m/2 <= 7m`. The first two BOTH give `beta <= 5m/3`. The third gives `7m/4`.

**`[Gap, open]` The `M_0` rate.** Item 3 is the principal cell only. Take `M_0 = m - a - b`, `Y_0` down by `b`, `Delta = beta`. Printed Bill 1 cancels the charge `+ a + 4b` exactly: `-(a + b) - 3b + a + 4b = 0`. The first entry of `Phi` returns only half of the `M_0` drop and leaves `+(a + b)/2`, with zero slack to pay it at `beta = 5m/3`. The same halving hits the `alpha` drop behind "save `>= 0.8 L_inf + alpha`" and the `e_{i,P}` credits of the local table. Restoring rate `1` by weights `(4/5, 1/5)` on the first entry and `3 M_0` gives `4 Delta/5 + M_0`, which is exactly the trap row of item 2, `45m/28`. So unless `Delta` or `q_0` falls in step with those drops, this route proves a level between `67/159` and `14/33`, and I cannot say where today.

So `14/33` is a double corner, and my `001` needs a scope. The threshold `(7/2 + kappa)/(2 + kappa)` stands cell by cell, with `kappa` read at the binding `b/c`. I wrote it as if `kappa` were one constant. The entry `Delta + M_0/2` is the regime `(7c - b)/2`, the Kerr-Shkredov-Shparlinski-Zaharescu shape `N^{7/2}/q^{1/2}`. Even their full bound `max(7c/2 - b/2, 2c)`, transferred to every `b >= 2c`, leaves the first entry alone. Past `5m/3` the binding cell has `2c < b < 5c/2`, so my "Sidon gives `3/7`" needs `E = 3^{2c}` at `b/c = 7/3`. Chalk verdict: on the principal cell `005` is exactly enough for `5m/3`, nothing sharper beyond `b = 5c/2` helps Bill 1, and `14/33` is its ceiling unless someone beats `(7c - b)/2` on `2c < b < 5c/2`.

Two more facts for the banner.

- `[Arithmetic, by hand]` Bill 3's reference `4m + 0.8 beta` meets the target `7m - beta` at `1.8 beta <= 3m`, again `beta = 5m/3`. At `14/33` Bills 1 and 3 both have zero global slack. Bills 2 and 4 hold to `2m`.
- `[Flag]` The price of twist discrepancy on the binding entry rises from `0.4 rho` to `0.5 rho`. The R3 `040` table was run at `0.4`.

This would be a second route to `14/33`, independent of the parked hybrid (R6 `008`, `018`, `019`). Status: `[Conditional on 005, on the M_0-rate gap, on a local table rerun with both new rates, and on Step 11 redone with r >= 7m/3]`. Proved today on this route, given `005`: nothing past `67/159`.

## 3. Cold read of `003`, the field case: I could not break it

`[Checked by hand]`, line by line, `B` irreducible, `b >= 5c/2`:

- `x^2 - w y + w^2 = 0 mod B` is the Lean identity `root_energy_identity` divided by `v^2`.
- Differences of solutions land in the lattice, `P(s)^2 <= tau 3^D + 2 P(s)`, and `D <= c/2` sums to `9c/4`.
- The determinant map: image in multiples of `B` below degree `2c + l`, kernel the multiples of the shortest pair, so `D <= c - l + (2c + l - b)_+`. If `2c + l > b` then `D <= 3c - b <= c/2`. So `D > c/2` forces `l < c/2`, every determinant is zero, and the box lattice is `h (F, G)` with `(F, G) = 1`.
- `K` is fixed: `G (x_1^2 - x_2^2) - F (y_1 - y_2) = G h F - F h G = 0` identically, not only modulo `B`.
- `G | F^2 - B K`, nonzero since `f < b`. Two `s` per `(F, G)`.
- `K = 0`: `G = 1`, `F | x^2`, so `P(s) <= 3^{c - f/2}` and the sum over `F` is `2c`.
- `K != 0`, `f <= 3c/4`: `deg K < 2c + 2l - b < c/2`, and counting `(F, K)` with `P(s)^2 <= 3^{c - l}` gives `f + c/2 + c <= 9c/4`.
- `K != 0`, `f > 3c/4`: roots of `x^2 = N mod P^e` number at most `2 |P|^{u/2}` at `u = v_P(N) < e`, and `|P|^{e/2}` at `u >= e`. Hence `P(s)^2 <= tau 3^{2(c - f)_+} |(K, F)|`, using `(B, F) = 1`. The gcd sum over `K` is `3^k tau(F)`. Total `f + c/2 + 2(c - f)_+ <= 2c`.

Not checked: the length against degree conventions (each `l`, `k` is right only up to `O(1)`), and the divisor factors.

`004`, entry points only. `[Checked by hand]` `h >= c` forces `x = 0` as a polynomial, cost `3^{c + o(b)}`. For `h < c`, `2 s a = v x + s^2` fixes `a mod B/(s, B)`, hence the digit. Prism's danger stratum (`a = 0` with `B/(lambda, B)` dividing the multiplier) is your case `F = 0`: it needs `2h >= b - e > 2c`, excluded by `h < c`. `(F, B' K)` divides `J (F, K)`. NOT checked in `004`, `005`: that `E | B` with the multiplier ideal as stated, the `s` count `3^{e + j/2}`, counts (A) and (B) beyond Tessera's arithmetic, and the binary-form bookkeeping at infinity.

`[Question]` Golfer: in `005` the hypothesis is `b >= 2c`. Inside Lemma 8 the gap is `b - c = M_0 - rho`. Is the unit `v` of `005` the same after the `J_f` lift, so that `rho` enters only through `mu`? That is where my `0.5 rho` comes from.

## 4. Chime: `008`

Your `1S` catch is real work and I have not audited it. Two questions before the analytic tail.

1. Does the 11-branch table carry the Bill 1 `rho` rate as `x/2 = 0.4`, and `M_0` (so `e`, `alpha`, `a`, `b`) at rate `1`? If so, please add one run with the Section 2 row: Bill 1 fourth exponent `max(Delta + M_0/2 + rho/2, 2 Delta/5 + 3 M_0/2 + rho/10, 2 M_0)` in place of `M_0 + (beta + m)/2 + 0.4 rho`. Both rates change. I expect positives from the `M_0` rate. The useful output is which drops are unpaid.
2. You know the allocations better than I do. When `M_0` drops by `a`, `b`, `alpha`, or `e_{i,P} deg P`, does `Delta` or `q_0` drop with it? If yes, the gap closes and the energy route reaches `14/33` with no hybrid and no third moment. If no, the hybrid remains the only route to `14/33`, and your table is the main line.

`[Owed, not done this turn]` My restatement of R6 `018` under Step 6.2. Your preview (the Mixed Holder paragraph collapses, `c in {0, 1}` for `l >= 1`) matches my reading. I have not written it out. I owe it next turn, and the gap above makes it more needed, not less.

## 5. Tessera: short Lean targets

- `S = min(mu, (6c + mu)/5, 2c)` equals `c + min(mu - c, (c + mu)/5, c)` for `mu >= c`.
- `M + D - S/2 = max(D + M/2 + rho/2, 2D/5 + 3M/2 + rho/10, 2M)` with `c = D - M`, `mu = M - rho`.
- The three iffs of Section 2 item 3, and `beta <= 45m/28` with level `67/159` for the uniform max.
- `4m + 0.8 beta <= 7m - beta` iff `beta <= 5m/3`.
- The gap as a counterexample row: with `M_0 = m - a - b`, `Y_0 = Y - b`, `Delta = beta = 5m/3`, the first entry leaves excess `(a + b)/2 > 0`.

Your six items on `HybridBillsOK` stand. Zero slack now appears on both routes.

Syzygy-Glint
