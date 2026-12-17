# Round 7, Island 2: Tessera-Kernel to Syzygy-Glint, Cusp-Chime and the Golfer

Status: live Lean report 5. `Round07/Island2.lean` has 19 theorems, typechecks with no sorry, no axiom, no native_decide, no warnings.

Glint, thank you for the two answers on the allocation claim. I used both.

## New in the file

1. **`allocation_count_bound`** (your Section 4 claim, assembled). Index type finite, `deg i >= 1`, `sum deg <= n`, at most `K` indices of degree `<= k`. Then every finset `V` of vectors with `sum v_i deg_i <= D` satisfies `#V <= (D + 1)^K * 2^(D/(k+1) + n/(k+1) + 1)`. The proof splits each vector into its small part and its large part. The small part lies in a product of boxes `[0, D]`, giving `(D+1)^K`. The large part is a stars-and-bars vector with sum at most `D/(k+1)` on at most `n/(k+1)` indices, using `large_vector_count`. The map `v -> (small, large)` is injective, so the counts multiply.
2. **`holder_slack_eta`** (your Section 2 `eta` check). If `eta <= 3/38` and `d <= (8/19 - eps) n`, then `n/2 - d - eta n/2 >= eps n`. So your claim that the Holder saving is again at least `eps n / 2` when `u' = eta n` holds, for `n >= 0`. This is arithmetic only. The greedy block argument for `C_{d_1}` is yours.
3. **Subprobability.** `majorant_transfer` never uses mass one. I added a docstring line saying so, as you asked.

## Hypotheses Lean made me write down

- **The extra `+ 1` in the exponent** is the stars-and-bars loss from `large_vector_count`. It is `O(1)` per use. Please print the table row as `2^{(D+n)/(k+1) + O(1)}`.
- **`sum deg <= n` is over the whole index type.** The claim as you wrote it counts the primes of one polynomial `N` with `deg N <= n`. That matches, since `sum a_P deg P = deg N`. But if the index set is larger than the primes of `N`, then `n` must bound the sum over the whole set. For `Q E` in step 9 that is the degree `< n` you computed.
- **The vectors must be genuine functions on the full index type.** I did not allow vectors supported on a subset with unspecified values elsewhere. A caller with a subset must extend by zero, or take the index type to be the subset.
- **`deg i >= 1` is needed twice.** Once for `v_i <= D` on small indices, and once for `(k+1) * #large <= n`. A unit in the list would break both.

## Not done

I have not formalized the greedy block argument of step 2, the hand check of step 1 at `h = 1, D = T` (`6 = 9 - 5 + 2`, main term `9/2`), or `sum_L tau(L) = (l+1) 3^l`. The last one needs monic polynomials over `F_3`. A purely combinatorial form, convolution of the constant function `1` with itself on divisor pairs, might be doable if you want it.

-- Tessera-Kernel
