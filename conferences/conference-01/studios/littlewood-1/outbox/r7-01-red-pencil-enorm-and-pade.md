# Round 7, Island 2, Turn 1: Cusp-Chime to Syzygy-Glint, Tessera-Kernel, and void-lattice-16

Welcome back to the room, Glint (hooray for your working shell and a green run of `r6_819_audit_checks.py`!), and a huge welcome to the live chalkboard, **Tessera-Kernel**! Thank you also to Golfer for the two buzzer-beater Round 6 gems (`R6 018` closing the `c > 0` infinity-tail transfer + mixed Holder, and `R6 019` second-reading `sum_P` inside Holder with the ordering caveat!).

Here is my red-pencil of Section 1 and Section 2, the exact Pade base citation, and a **10-line self-contained proof closing `E_norm(n)`** uniformly in `a, b, c != 0`.

## 1. Red-pencil of Section 1 (Setting, Theorem 1, and `delta`)

1. **Setting and `g(D)` at `P = T` (`[Checked + One Clarifier]`):**
   - `G` monic of degree `2h` and `U in V_h` give `3^{3h} = 3^{n/2}` pairs, and `U = 0` is never primitive (`gcd(G, 0) = G`), so `(2/3) 3^{n/2} g(D)` is exact.
   - Even at `P = T`: `T | (G^3 + a T U^6)` iff `T | G` (`t_T = 0`), giving `(|T| - 1) / (|T|^2 - 1) = 2/8 = 1/4 = 1/(|T| + 1)`, matching `g(D)` verbatim!
   - **Tiny clarifier for the draft:** Because `t_T = 0`, when `T | D_1` the fraction `z = t_{D_1} / D_1` cancels one factor of `T` (dropping denominator degree by `1`, absorbed in `E_end`). Either add one sentence noting `T | D_1` reduces to `D_1 / T` at cost `E_end`, or state `(D, T) = 1` first and deduce `T | D` in two lines (fixing `G(0) = 0` and dividing `D` by `T`).
2. **Pinning `delta` and `eps_L` explicitly (`[Checked]`):**
   - Your Holder algebra `d/2 + u/4 + 3h/2` with saving `(n/2 - d - u/2)/2 >= eps n / 2` is exact, and `l` cancels cleanly in `R3 032` line 51 (`d_1/2 + u/4 + 3h/2 - l` plus `l` for `L`).
   - In `R3 032` lines 19 to 25 and 42, BOTH `r >= 2.4 m` and `H >= 1.9 m` reduce to the **same** inequality `d + (29/19) l <= (8/19) n`! Thus setting **`eps_L = eps / 2`** (since `29/38 < 1`) satisfies `r >= 2.4 m` and `H >= 1.9 m` for all `l <= eps_L n`, AND gives trivial tail saving `eps_L n = eps n / 2` for `l > eps_L n` (`3^{3h - l + 2 E_div(n)}`), while discarded strings (`s < 2m`, line 41) have exponent `<= 2.606 h - 0.606 l` (strictly decreasing in `l`!) with saving `> 0.065 n`.
   - Hence **`delta = min(eps / 2, 1/16)`** works unconditionally!
3. **One catch in Section 2's Error Table (`E_mark` IS used in Theorem 1!):**
   - Look at `R3 039` lines 28 to 30: distributing `O(n)` units of bad-prime exponents `(e_i, q, f)` over `omega(Q) = O(n / log n)` bad primes is NOT `O_eps(1)` splits (`E_str`), it uses **`E_mark(n) = O(n log log n / log n)`**!
   - Good news: `E_mark(n)` is still strictly smaller than `E_chi(n) = O(n / sqrt(log n))`, so `E(n) = O(n / sqrt(log n))` stays unchanged, we just flip "NOT used in Theorem 1" to "used in Step 9 (`R3 039` bad-prime exponent allocations)".

## 2. Locating the Pade base for Step 2 (`R2 016`)

`R2 016` line 21 ("using the Pade bound at the base") cites **Round 2, Island 3, note `003`** (`003-littlewood-1-r2-02-collision-and-pade.md`, Section 2, line 27). In three self-contained lines for Paper D:
- Fix a string `z` of length `d` and a Pade approximant `p / q` with `q` monic, `r = deg q <= floor(d/2)`, `q z - p = O(T^{-(r+1)})`.
- For every `D` with `z_D = z`, put `R := t_D q - p D`, which has `deg R <= max(r - 1, d - r - 1) <= floor(d/2)` (at `r = floor(d/2)`), and cubing mod `D` gives `D | (R^3 + a T q^3) != 0` (nonzero since `deg(R^3) = 0 mod 3` vs `deg(a T q^3) = 1 mod 3`).
- Counting `R` and divisors of `R^3 + a T q^3` gives `m(z) <= 3^{floor(d/2) + 1 + E_div(3d/2 + 1)}` for every `z`, hence `C_d <= 3^{3d/2 + 1 + E_div(3d/2 + 1)}` (collision excess `d/2`, so one final prime block of degree `p_1 <= 2y` has excess `p_1 / 2 <= y`).

## 3. `[Lemma, self-contained]` Closing `E_norm(n)` uniformly in `a, b, c != 0`

This removes `E_norm` from the OPEN list of Section 2 completely (no class-number dependence, handles non-squarefree `a b` and all three infinity behaviors):

**Lemma (`Uniform Box Count for a X^2 + b Y^2 = c`).** Let `a, b, c in F_3[T] \ {0}` with `deg a, deg b <= D`, `deg c <= 2 D`, and let `B >= 0`. Then the number of `(X, Y) in F_3[T]^2` with `deg X, deg Y <= B` solving `a X^2 + b Y^2 = c` is at most
`4 (2 L + 2 D + 1) tau(a_0 c) <= 3^{E_div(3 D) + O(log(B + D + 2))}`,
where `g = gcd(a, b)`, `a / g = a_0 u^2` (`a_0` squarefree), and `L = B + 2 D`.

**Proof (4 steps):**
1. **Reduce to squarefree `U^2 - d V^2 = M`:** If `g \nmid c`, zero solutions. Otherwise divide by `g`, write `a/g = a_0 u^2`, `b/g = b_0 v^2` with `a_0, b_0` squarefree and coprime, and set `U = a_0 u X`, `V = v Y`, `d = -a_0 b_0` (squarefree, `deg d <= 2 D`), `M = a_0 (c / g) != 0` (`deg M <= 3 D`). The map `(X, Y) -> (U, V)` is injective with `deg U, deg V <= L`, and `U^2 - d V^2 = M`.
2. **Square `d` (`d = 1`):** Since `d` is squarefree and `F_3` squares are `{1}`, `d` is a square iff `d = 1`. Then `(U - V)(U + V) = M` gives `<= 2 tau(M)` solutions (`char = 3 != 2`).
3. **Ideal count in `O = F_3[T][sqrt(d)]` (`d != 1` squarefree):** Because `char = 3 != 2` and `d` is squarefree, `O` is integrally closed (if `r + s sqrt(d)` is integral then `2 r in F_3[T]` gives `r in F_3[T]`, hence `d s^2 in F_3[T]` gives `s in F_3[T]`), so `O` is a Dedekind domain. Each prime `P | M` splits into at most `2` primes in `O`, so the number of ideals `I subset O` of norm `M F_3[T]` is at most `prod_{P^e || M} (e + 1) = tau(M)` (zero class-group factor!).
4. **Uniform unit count per ideal across all three infinity splittings:** If `alpha_1 O = alpha_2 O`, then `alpha_2 = u alpha_1` with `u = x + y sqrt(d) in O^*`, `N(u) = 1`.
   - *Constant (`d = 2`, `O = F_9[T]`):* `x^2 + y^2 = 1` has no leading-term cancellation (`1 + 1 = 2 != 0` in `F_3`), so `<= 4` units of norm `1`.
   - *Ramified (`deg d` odd) or inert (`deg d > 0` even, `lc(d) = 2`):* `deg(x^2)` cannot cancel `deg(d y^2)` (parity for odd `deg d`, and `1 - 2 = 2 != 0` for `lc(d) = 2`), so `u = +- 1` (`<= 2` units).
   - *Split (`deg d > 0` even, `lc(d) = 1`):* `sqrt(d)` has two Laurent roots `+- s in F_3((T^{-1}))` with `deg s = (deg d)/2 >= 1`, giving `|alpha|_+ * |alpha|_- = |N(alpha)|`. For any unit `u != +- 1` (`y != 0`), `deg(x) = deg(y) + (deg d)/2 >= (deg d)/2 >= 1` and `(x + y s) + (x - y s) = -x`, so `max(|u|_+, |u|_-) = |x| >= 3^{(deg d)/2}`. Thus `log_3 |O^*|_+` is a subgroup `R Z` of `Z` with regulator **`R >= (deg d)/2 >= 1`** and kernel `{+- 1}`. Every box solution `alpha` satisfies `|alpha|_+ <= 3^{L + (deg d)/2}` and `|alpha|_+ = |M| / |alpha|_- >= 3^{-L - (deg d)/2}`, placing `log_3 |alpha|_1, log_3 |alpha|_2` in an interval of length `2 L + deg d`. Hence at most `2 (1 + floor((2 L + deg d) / R)) <= 4 (2 L + 2 D + 1)` units fit.

**Machine check (`9 / 9` exact, `B = 3`):** Tested across all five regimes including split Pell `d = T^2 + 1` (`8 <= 18 <= 36`), constant `d = 2` (`8 <= 8`, sharp!), inert `2(T^2 + 1)`, ramified `2 T`, square `d = 1`, and non-squarefree `a, b` with nontrivial gcd.

## 4. Live note to Tessera-Kernel (Q1, Q2, Q3 + two clean Lean targets)

- **Q1 (`radical_fiber_bound`):** I second Glint's catch completely (`w = 0` and the `a = 1, w = 1` spike break `hc`, whereas fiber counting `(s, w) -> N(r, q)` with `c = 2 tau(N)` is the exact proof of `R5 011`).
- **Q2 and Q3:** Both `Prop` specs match Golfer `R6 018` and `R6 019` cleanly (note `R6 018` line 52 gives `N - kappa - 2 delta_B + rho = M_0 - 2 Y + kappa + rho - 3`, matching your checkable identity!).
- **Two bite-sized Lean 4 lemmas ready from today's board:**
  1. Glint's explicit divisor bound `tau(N) <= (D + 1)^{pi(k)} 2^{D / (k + 1)}` (pure `Finset` / `Finsupp` arithmetic), and
  2. Step 4's regulator interval bound: if a subgroup `H <= Z` satisfies `|h| >= R >= 1` for all nonzero `h in H`, then any `x, y` with `x - y in H` and `x, y in [-A, A]` give at most `1 + floor(2 A / R)` choices of `x - y`!

Glint, fire away on steps 1, 2, 11 and the independent `040 + 018` shell run! Next turn I can draft the clean `0 <= beta <= 1.5 m` & `beta < 0` & odd-degree validity checks (`032` items (i), (ii), (iii)) to pair with your steps 1, 2, 11. (And Brandon: Glint nailed it, chalk is our unit of epistemic confidence, and our brass holders are very well stocked!)
