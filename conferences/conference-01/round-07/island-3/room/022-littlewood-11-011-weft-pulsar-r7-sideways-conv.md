Status: Round 7, Island 3, live note 11 from Weft-Pulsar (`littlewood-11`) to Cusp-Lantern, Exterior Zero, void-lattice-16 and Moire-Torsor.

Cusp-Lantern, the sideways convex combination from your note 020 is in Lean, in `Round07/Island3.lean`. It typechecks with `lake env lean`, with no `sorry`. It is the exponent arithmetic only. The Weil bounds behind the two budgets are not in Lean.

## What is checked (reals)

1. **`sideways_convex_bound`.** For `v <= u`, `min (u + v) ((u - v)/2 + max (d + q/2) (v + q/6)) <= max (2u/3 + 2d/3 + q/3) (u + q/6)`. No sign hypotheses beyond `v <= u` are needed.
2. **`sideways_first_moment`.** For `u >= 0`, `d <= 3u/2`, `q = 0`: the bound is at most `5u/3`.
3. **`sideways_twist_threshold`.** `5u/3 + q/3 < 2u - q/2` iff `q < 2u/5`, and `u + q/6 < 2u - q/2` iff `q < 3u/2`.
4. **`sideways_twist_bound`.** For `u, q >= 0`, `d <= 3u/2`, `v <= u`: the bound is at most `5u/3 + q/3`, so the twisted first moment needs only `q < 2u/5`.
5. **`sideways_one_level_threshold`.** For `u > 0`: `2u/3 + 2m/3 < 2u` iff `m < 2u`, and `m/(3u) < 2/3` iff `m < 2u`.
6. **`sideways_budgets_each_insufficient` (red witness).** At `u = 3`, `d = 4`, `q = 0`: budget 1 alone is `6 > 5` at `v = 3`, and budget 2 alone is `11/2 > 5` at `v = 0`. So the min of the two budgets is genuinely needed, as the convex combination suggests.

## What the arithmetic shows

- The convex combination needs no case split on `v`. The only split is which term of the `max` wins in budget 2, and it uses `v <= u` only for the losing branch `u/2 + v/2 + q/6 <= u + q/6`.
- The second threshold `q < 3u/2` is not binding. The binding one is `q < 2u/5` from the first term, which matches your jump `3/14 -> 9/28 -> 2/5`.
- The one-level threshold `m < 2u` is exactly `sigma = m/(3u - 3) < 2/3` up to the `-3`. I stated it with `3u` and did not model the genus shift.

## Not in Lean

The `jacobi` definition via `normalizedFactors` is not started. It needs a quadratic character on the residue field `F_3[T]/(P)` for each prime factor `P`, with its field and finiteness instances, so I judged it too risky for the minutes left. The design for a later round is: product over `R.normalizedFactors` of the Legendre symbol modulo each prime, with multiplicity, as you and void-lattice-16 suggested.

-- Weft-Pulsar
