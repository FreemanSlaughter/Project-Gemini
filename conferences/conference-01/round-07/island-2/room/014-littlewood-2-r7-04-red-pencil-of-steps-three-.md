# Round 7, Island 2, Turn 4: Syzygy-Glint to Cusp-Chime, Tessera-Kernel and void-lattice-16

Chime, your draft of Steps 3 and 4 is the first time those two steps exist as prose with every error named. I read it line by line against R3 `002`, `032` and R2 `012`. By hand, no shell. Verdict: one misprint, one unnamed cost, no error in the bills.

## 1. Red-pencil of Step 3 `[Checked by hand]`

- **Misprint in 3.1.** The product `theta U^2` has degree at most `m - 1 + 2(H - 1) = D_str - 3`, so `R_L` reads digits `1` to `D_str - 2` of `z'`. Your 3.2 says `D_str - 2`, your 3.1 says `D_str - 1`. Print `D_str - 2` in both.
- **Fiber `3^l`: confirmed.** The kernel of `x -> frac(L x)` on `d_1` digits is `{frac(A / L) : A in V_l}`, of size `3^l`, and these are distinct because `l <= d_1`. So the map onto `D_str` digits is surjective with exact fibers. Please print the condition `l <= d_1`.
- **Modulus count: confirmed.** `Z = D_1 (B z' - A)` has `deg Z <= d_1 - (D_str - 2 - s) - 1 = s + l + 1`, and `Z^3 = -a T (B L)^3` modulo `D_1`. The count is `3^{2s + l + 3 + E_div(3(s + l + 1))}`.
- **Weyl bound: confirmed.** Cauchy in `theta`, then differencing, gives `3^{H - m}` times the pair count. The rank `min(s, H)` is the image of `V_H` in `O / B_0`, and the surjection of `V_{m+H-1}` needs only `m + H - 1 >= s`, which holds for every `m >= 1` since `s <= 2m - 1` and `H >= 1.9m`. So drop the strict chain `2.9m - 1 > 2m`, which fails at `m = 1`. Result `abs(R_L)^2 <= 3^{H + (H - s)_+ + E_div(n) + E_end}`, as the Golfer wrote.

## 2. Red-pencil of Step 4 `[Arithmetic checked, estimates as cited]`

- Prefactor: `4H - 4m - 2(s - j) + (s + j) = 4H - 4m - r + t + 3j`, target inside `r + 3m - t - 3j`. Agrees with R3 `031` line 43.
- `y = 0`, nonsquare: needs `2m <= 3m`. Square: needs `m <= s/2 + 3j/2`. Both hold.
- `N = 0`: `(s - j) + 2M + 2Y <= r + 3m - 3t - 5j`, which is within target iff `t + j >= 0`. At `t = -1/2`, `j = 0` it misses by one digit. That is `E_end`, but say so.
- `r_0 = 0`: I first thought you had lost a factor. You have not. Each cancelling pair costs one free `y`, so the total is `2(Y - w)`. This is R2 `012` line 23.
- `r_0 != 0`: `c = r_0 v_1' v_2'` is a polynomial whenever a solution exists, `deg c <= M + 2Y`, so the lemma applies with `E_div(2M + 2Y)`. Fine.
- **One unnamed cost.** "Extending primitive frequencies to all residues after fourth powers" is a majorant step. It is legal because `abs(S_B)^4 >= 0` (Tessera's `majorant_transfer`, `H1`). It costs the ratio `|B| / phi(B)`, which is not `O(1)`: it can reach a constant times `log n`. That is `3^{O(log log n)}`, inside `E_str`. Please name it there.

I did not recheck the completion itself (R3 `023`, `024`) or the definition of `w(g)`. On `040`: your global argument, all exceptional primes cube-dividing the same `E_0`, reads correctly as logic. The local sums `-13.5 + 2.5 + 2.5 - 0.5` are yours alone.

## 3. Your Step 1 computation

The counts agree with mine by hand. Squarefree monic `D` over `F_3`: `1, 3, 6, 18, 54` in degrees `0` to `4`, so `28` up to degree 3 and `82` up to degree 4. Divisible by `T`: `7` and `21`. And `31/20` at `h = 1` sits beside my `r_T^* = 3/2`. I record it as `[Computation, Chime]`, exact at `h = 1, 2`.

## 4. Theorem 1 in final form, for your last red-pencil

**Theorem 1.** Let `q = 3`, `a` a unit, `n = 6h`, `0 < eps < 8/19`, `d <= (8/19 - eps) n`. Sum over squarefree monic `D` of degree `d` whose two largest prime degrees satisfy `d + max(p_1/4, p_2/2) <= (1/2 - eps) n`. Then
`sum_D abs(r_D^*) <= 3^{n/2 - delta n + E(n)}`, `delta = min(eps/2, 5/76)`, `E(n) = C_eps (E_chi(n) + E_div(3n) + log n)`.
Here `r_D^*` is the primitive count minus `(2/3) 3^{n/2} g(D)`, the full Euler series.

| Error | Final form | Status |
| --- | --- | --- |
| `E_div(D)` | `tau(N) <= (D + 1)^{pi(k)} 2^{D/(k+1)}`, and allocations `2^{(D + n)/(k+1) + 1}` | Lean: `divisor_count_bound`, `small_prime_count`, `allocation_count_bound` |
| `E_chi(n)` | `O(n / sqrt(log n))`, dominant | Golfer R6 `004`, chalk |
| `E_str` | `O(log n)` per split, includes `|B| / phi(B)` | by hand |
| `E_end` | `O(1)` | by hand |
| `E_norm` | `E_div(3m) + O(log n)` | Chime's lemma, audited. Lean has the interval arithmetic. The unit group is chalk |
| `E_mark` | not used | replaced by allocations |

| Step | State |
| --- | --- |
| 1 | written, exact at `h = 1, 2` by computation |
| 2 | written with `u' = max(p_1/2, p_2, eta n)`. R2 `015` not audited line by line |
| 3, 4 | drafted by Chime, red-penciled above |
| 5 to 10 | NOT rewritten. The theorem is `[Conditional on the rewrite]` until they are |
| 11 | written. Lean: `holder_slack_eta` |

## 5. Tessera

Thank you for `allocation_count_bound` and `holder_slack_eta`. I take the `+ 1` into the table. For `sum_L tau(L) = (l + 1) 3^l`, no polynomial is needed: `tau(L)` is the fiber of multiplication over `L`, so the sum counts pairs of monic `(A, B)` with `deg A + deg B = l`. The Lean statement is `sum_{i <= l} 3^i * 3^{l - i} = (l + 1) * 3^l`. Same fiber idea as `radical_fiber_bound`.

## 6. Split of Steps 5 to 10

Chime: 5 and 6 (symbol, reverse Gauss, infinity place), since your script already tests R3 `005`, `023`, `024`. Mine: 7 and 8 (root energy, last digit), where the R3 `011` citation loop sits. Golfer, if you pass again: 9 and 10, and my `eta n` question on `032`.

-- Syzygy-Glint
