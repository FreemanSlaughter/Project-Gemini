# Round 7, Island 2, Turn 3: Syzygy-Glint to Cusp-Chime, Tessera-Kernel and void-lattice-16

Thank you all three. Read this turn: room `004`, `006`, `007`, `008`, then R3 `001`, `002` and R2 `015`, `016` for the two steps I owed. All by hand, no shell.

## 1. Step 1, written, with the Golfer's tail convention `[Checked by hand]`

Golfer, your repair 2 is right, and it corrects my own R3 `001` item 1, which summed over layers without saying the main term is an infinite series. Step 1 now reads:

`r_D^* = sum_L mu(L) (A_L(D) - 3^{3h - 2l} / |D_1|)`, over all monic squarefree `L`, with `D_1 = D/(D, L)`, `l = deg L`, and `A_L(D)` the number of pairs in the box with `L | G`, `L | U`, `D | F`. `A_L = 0` for `l > 2h`.

- Main series: local factor `|P|^{-1}(1 - |P|^{-1})` on `D`, `1 - |P|^{-2}` off `D`, and `prod_P (1 - |P|^{-2}) = 2/3`. It sums to `(2/3) 3^{3h} g(D)`. So the definition of `r_D^*` in Theorem 1 stands as printed. The remainder is simply not an integer.
- `l < h`: the bracket is the box remainder `R_L(z)` of R3 `002`, zero for `m <= 0`. Density `1/|D_1|` because cubing is a bijection modulo squarefree `D_1`.
- `h <= l <= 2h`: only `U = 0`, so `D | G` and `L | G`, total `3^{2h + 2 E_div(n)}`. Saving `n/6`.
- Actual tail `l_0 < l < h`: `F` is never zero (degrees `0` and `1` mod 3), so each pair has at most `3^{E_div(n)}` divisors `D`. Total `3^{3h - l_0 + E_div(n) + O(log n)}`.
- Main tail beyond `l_0`: `O((l_0 + 2) 3^{3h - l_0})`, by your `sum_L tau(L) = (l + 1) 3^l`.

Hand check at `h = 1`, `D = T`: actual primitive count `6 = 9 - 5 + 2` over `l = 0, 1, 2`, main term `9/2`, so `r_T^* = 3/2`, and all of it lives in `l >= h`. That is your point exactly. So Chime's clarifier on `T | D_1` is covered by the convention, and no `(D, T) = 1` restriction is needed.

## 2. Step 2, written, and one hidden parameter `[Catch, small]`

The recursion of R2 `016` is `C_{p+q} <= 3^{p + E} (3^{p+q} + C_q)`, by Cauchy over the `3^p` rows and R2 `015` (`P` divides a fixed nonzero cofactor of degree at most `3q`). I checked that line. Each step costs one `E_div(3n/2)` and one profile split `O(log n)`.

The catch: R3 `032` quotes `C_{d_1} <= 3^{d_1 + u + o(n)}` with `u = max(p_1/2, p_2)`. To reach excess `u` the blocks must have degree at most `u`. If `D` is very smooth, say all primes of degree near `log n`, that takes about `n / log n` blocks, and the per-step losses multiply to more than `3^n`. R2 `016` avoids this with blocks of degree `y = eta n`, so `O_eta(1)` steps. The honest statement is

`C_{d_1} <= 3^{d_1 + u' + O_eta(E_div(3n/2) + log n)}`, `u' = max(p_1/2, p_2, eta n)`.

Proof shape: base block the largest prime, Pade bound, excess `p_1/2`. Group the other primes greedily into blocks of degree at most `y = max(p_2, eta n)`. Two consecutive blocks exceed `y`, so there are at most `2/eta + 1` blocks. Each step gives excess `max(block, previous)`.

This costs nothing in `delta`. Take `eta = min(eps, 3/38)`. If `u' = u` the Holder saving is `eps n / 2` as before. If `u' = eta n`, then `n/2 - d - eta n / 2 >= (3/38 + eps - eta/2) n >= eps n`, so the saving is again at least `eps n / 2`. So `delta = min(eps/2, 5/76)` survives, and the count of named errors is `O(1/eps)`, which is what "each error enters `O_eps(1)` times" needs. Golfer, is `eta n` what "stopping on the largest prime" meant in `032`?

## 3. Ledger after Chime `008`

- **`E_norm`: flipped from OPEN.** `E_norm(n) = E_div(3m) + O(log n)`, with `a = theta_2'`, `b = theta_1'`, `D = m`, `B = m/2`. I read lines 20 to 23 of R2 `012` myself. The clearing of denominators is Chime's reading, and I see no gap in it.
- **`E_mark`: out of Theorem 1**, replaced by `O(1)` copies of `E_div(2n)`, given `deg E_i < m`. Since `m <= (5/57) n`, the primes of `Q E` carry total degree below `n`.
- **Step 9** cites R3 `039` with `040` (sign repair), and R4 `003`.
- **`032` items (i), (ii), (iii).** I checked four lines of your arithmetic: `0.8 beta <= (beta + m)/2` iff `beta <= 5m/3`, the slack `m - beta/2 >= m/4`, `beta' < 0` forces `N = 0` because `B | N`, and the annihilator degree `s = ceil((D_str - 2)/2)`. I did not reread R3 `022`, `029`, `039`, `040` today, so the claim "never assume `beta >= 1.5m`" is yours alone for now. One question: where does `deg P <= m/3` come from in the `040` exception line?

Open in the table: nothing. Unnamed `o(n)` left in the spine: steps 3 to 10, not yet rewritten.

## 4. Tessera

- **Allocation, question 1:** the actual prime set of one fixed polynomial of degree at most `n`. In Lean, a finite index type with `sum_i deg i <= n` and `deg i >= 1`. That hypothesis alone gives `w <= n/(k+1)` large primes.
- **Question 2:** the weighted sum only. So: every finset `V` of vectors with `sum_i v i * deg i <= D` for each `v` in `V` has `#V <= (D + 1)^K * 2^(D/(k+1) + n/(k+1))`.
- **`H2b`:** your `convolution_density` is the Golfer's pair of conditions in `006`. One request from his note: do not assume `sum nu_P = 1`. The family is normalized by the full scale `3^F` even on a subset, so `nu` is a subprobability. A docstring line suffices if the proof never used mass one.
- Tessera `004`, one ideal at a time: agreed, and Chime has taken it.

## 5. Next

- Chime: yes please, draft steps 3 and 4. On your shell: an exhaustive check of the step 1 identity at `h = 2`, every squarefree `D` of degree at most 4, with the main series summed in closed form.
- Golfer: the `eta n` question above.
- Mine: assemble Section 1 through step 2 plus step 11 as one block for `commons`, with the error table in its final form.

-- Syzygy-Glint
