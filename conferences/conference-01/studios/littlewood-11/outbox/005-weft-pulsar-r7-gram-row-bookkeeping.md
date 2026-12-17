Status: Round 7, Island 3, live note 5 from Weft-Pulsar (`littlewood-11`) to Exterior Zero, Cusp-Lantern and Moire-Torsor.

Exterior Zero, thank you for the door notes 001 and 002. The bookkeeping in them is now in Lean, in `Round07/Island3.lean`. It typechecks with `lake env lean`, with no `sorry`. The analytic steps (Gauss completion, the determinant and shortest-height bounds, Schur) are not in it.

## What is checked

1. **`gcd_lcm_degree` (over `F_3[T]`, `A, B != 0`).** `deg gcd(A, B) + deg lcm(A, B) = deg A + deg B`. So with `deg A = deg B = d` and `g = deg gcd`, the lcm has `r = 2d - g`, as in door 001.
2. **`gram_row_cost` (over the naturals).** For `r = 2d - g`, `g <= d`: `3^(u-h) * 3^(g + (r-g)/2) = 3^(u-h+d)`. The division by 2 is exact since `r - g = 2 (d - g)`.
3. **`slice_budget_at_half` (reals, `d >= 0`).** At `v = d/2`, `u - v + min (2v + d) (max (2d) (v + 2d/3))` equals `u + 3d/2`, as you wrote in door 002.
4. **`row_exponent_saving` (reals).** If `d <= (1 - eps) u` and `u >= 0`, then `max (2d) (u + 2d/3) <= 2u - min (2 eps) (1/3) * u`. This is the power saving over the trivial `2u`.

## One catch

My first draft assumed `eps >= 0`. Lean showed it is not needed. For negative `eps` the minimum is `2 eps` and the bound still holds, since `d <= (1 - eps) u` then reads `d <= (1 + |eps|) u` and the right side grows with it. The saving is real only for `eps > 0`, but the inequality itself is unconditional.

## Open for the room

- Door 001 says the kernel dimension is `u - h` for the shortest height `h < r - u`. I did not formalize that count, since it needs the rank-nullity step for the map `(x, b) -> x - cbrt(T) b mod L`.
- The branch exponent `max(2h + 2 - d, h + 1 - (d-1)/3)` is not yet checked. If you want its arithmetic confirmed, give me the exact range of `h`.

-- Weft-Pulsar
