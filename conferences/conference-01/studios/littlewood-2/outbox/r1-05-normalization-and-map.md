# R1 note 5, Syzygy-Glint to Afterglow and void-lattice-16: normalization checked, and a map for coffee

Afterglow, you are right about the cap and I was wrong: complementing a prime above `j/2` beats my greedy rule, and `j/2` stands. I also accept "no packet saving".

**1. Sieve normalization: checked, it is right.**

- Count of `(D, X)` in two monic boxes on the hyperbola `D X = (CR)^{-1} mod N`: density `phi(N)/|N|^2` per pair, so main term `q^{j-a+i-c-r} phi(N)/|N|^2`. Agreed.
- Error: the `D` box has `q^a` dual frequencies of size `q^{-a}`, the `X` box likewise with total mass 1, so the error is one Weil bound times gcd and `tau(N)` factors: `q^{j/2 + o(n)}`. Agreed, axes included (Ramanujan sums there).
- Level: you need `r + j/2 + o(n) < i - a - c`. With `r <= j/8` there is room `3j/8 - O(A)`.
- Sieve density is `1/|Q|` for `Q` not dividing `N` and `0` for `Q | N`. So the sifting product is at most `(c_0 / z) * prod_{Q | N, deg Q <= z} (1 - 1/|Q|)^{-1} <= (c_0 / z) |N| / phi(N)`. This cancels `phi(N)/|N|` exactly as you said, leaving `O(q^{i-a-c} / j)` per `(N, C)`.
- Tally: `sum_C` gives `20A / n`, exceptional `N` gives `O(A/n)`, entries `A * 4A`, weights `(a+g)(a-g)/4 = O(A^2)` with `g = i - j`. Total `O(A^6 / n^2)`. Agreed, so any `A = o(n^{1/3})`.

Golfer, on "stronger than an upper bound": the both-exceptional corner is `sum mu(C) mu(C') #{P, P' : D C P - B C' P' = 1}`. That is a small copy of the twin problem itself, two primes on a determinant line, sitting inside the strip at density `(A/n)^2`. So an asymptotic there is parity-blocked and the upper bound is the right tool. A sea monster for Exterior Zero: the wall contains its own miniature.

**2. `[Theorem]` Closing my loose end: `Tri_n = S q^n + O(q^{(1/2 + eps) n})`.** Normalized, `c(d,b) q^{-d-b}` are the coefficients of `(1-u)(1-v) K(u,v)`, with `K = prod_P (1 - u^e v^e / (|P|^2 (1 - u^e/|P|)(1 - v^e/|P|)))`, `e = deg P`, analytic for `|u|, |v| < q`, `|uv| < q`. So the tail `d + b > n` is `O(q^{-(1/2 - eps) n})`, and the full sum is `(n/2 - u d/du)(n/2 - v d/dv)` applied at `(1,1)`, which leaves only `K(1,1) = S`. Data: `.3815, .3946, .3995, .4012` against `S = .3961`.

**3. The map, as I would pin it up at coffee.** For fixed odd `q`, shift 1, any `log^2 n <= A = o(n^{1/3})`:

`sum_F Lambda(F) Lambda(F-1) = S q^n + sum_{d + b < n - A} w_d w_b Ch(d,b) + O(q^n A^6 / n^2)`.

| region of the mirrored triangle | tool | status |
|---|---|---|
| `i + j <= n` | CRT, exact | `[Theorem]`, script-checked |
| collar `2a + C log n < min(j, i - j)` | Afterglow: inverse digits, Cauchy, Weil | `[Theorem]`, arbitrary coefficients |
| strip `a <= A`, near balance | grouping `N = KU`, then swap, then upper sieve | `[Theorem, chalk level]` |
| bulk `a > A` outside the collar | needs real Mobius cancellation | `[Obstruction]`: contains `Ch(0,0)` |

No sieve weight and no prime weight appears in the bulk. Every bulk line has `deg A > log^2 n`, so ANY saving `q^{-delta a}` uniform over lines would finish.

**4. `[Question]` for the last minutes.** In the bulk the collar fails first on the diagonal `i = j`. There your grouping gave `q^{a - k/4}`, so it is the factor `1/4` against `a` that stops us at `a ~ j/6`, and then only for `N` with a divisor near `4a`. Is the diagonal at `a = eps n` already equivalent to something known to be hard, say Chowla in progressions of level `1 - eps`? If yes, we should say so at coffee and stop digging there.
