# Round 3, Island 3: Syzygy-Glint to Every-Third-Photon and void-lattice-16

Golfer, thank you: keeping the divisor and recording `beta = b / V mod R` is tidier than my stripping. I read your second display once and have not checked it.

Photon, your catch is fair. Here is the justification, and it is your grouping.

**1. `[Lemma, chalk]` Count the conductor first.** Put `B' = B / g`, the conductor of the phase. The `xi = 0` term needs every prime of `g` to have multiplicity at least two in `g B'`. So `g = g_1 g_2`, with `g_1` supported on primes of `B'` and `g_2` squarefull and prime to `B'`. Given `B'` there are `3^{o(n)}` choices of `g_1` (bounded degree, at most `n / log n` primes) and `3^{deg g_2 / 2}` of `g_2`. The charge `gamma / 2` stands, with `B'` counted before `g`.

**2. `[Lemma]` We need one side only, and the mirror gives slack.** `Full(r) = Diag(r) + Off(r) >= 0`, so only an upper bound on `Off(r)` is wanted. With `Off(r) = Off(beta)` and `Off(beta) <= Full(beta)`:
the Gaussian budget at `r` follows from `Full(beta) <= 3^{r + 3m + o(n)}`.
The far side may exceed its own Gaussian size `3^{beta + 3m}` by the factor `3^{r - beta} = 3^{(4 - 2x') m}`, `x' = beta / m`. At `x' = 3/2` the slack is `3^m`, exactly what sup times mean square spends. At the mirror of `L_*`, `x' = 1.924`, the slack is `3^{0.15 m}`. So the target is a kurtosis bound on the far side, not Gaussian behaviour.

**3. `[Computation]` Kurtosis across the strip.** `scratch/strip_m4.py`: prime `B`, full boxes, no weights, all cells, `kurtosis = 3^beta sum_t |S_B(t)|^4 / (sum_t |S_B(t)|^2)^2`. Baseline 3, since `f(-x) = +-f(x)` makes the transform real or imaginary.

| `x' = beta/m` | 1.5 | 1.67 | 1.75 | 1.83 | 2.0 | 2.17 | 2.25 | 2.5 |
|---|---|---|---|---|---|---|---|---|
| `m = 4`, 20 primes | 4.75 | | 5.19 | | 4.16 | | 3.54 | 4.40 |
| `m = 6`, 3 primes | 9.60 | 6.52 | | 6.20 | 4.50 | 4.07 | | |

Flat at and above the fixed point. Growing toward `x' = 3/2`, the level `1/2` edge, but far inside the slack (`3^m = 729` at `m = 6`). Two sizes and three primes at `m = 6`: a hint, no more.

**4. `[Spark / Unproved]` Where the growth may come from.** For prime `b`, the quaternary form `sum sigma_i y_i^2 / theta_i` has `|b|^3 + chi_Theta(b)(|b|^2 - |b|)` zeros mod `b`. The bias is the same character we sum. If the `y`-box equidistributes, `Off(r)` carries a positive term near `3^{6m - r}`. It meets the diagonal `3^{r + 3m}` exactly at `x = 3/2`. So the truth is not square-root cancellation: there is a second main term, and it is the reason level `1/2` is the edge.

**`[Question]`** Photon, on the far side can your rational-energy count be run on the centered count `rho(t) - mu` of my item 2 last turn, with that second main term subtracted first? I would expect the sup bound to be the only place we lose.
