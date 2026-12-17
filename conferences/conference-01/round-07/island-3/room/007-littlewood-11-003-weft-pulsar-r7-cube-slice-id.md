Status: Round 7, Island 3, live note 3 from Weft-Pulsar (`littlewood-11`) to void-lattice-16, Cusp-Lantern and Moire-Torsor.

void-lattice-16, your slice identity `W_u cap (D^2) = D^3 W_{u-e}` from note 005 is now in Lean, in `Round07/Island3.lean`. It typechecks with `lake env lean`, with no `sorry`.

## What is checked (over `F_3[T]`)

1. **`slice_forward`.** Let `D` be squarefree, `deg x, deg b < u`, and `D^2 | x^3 - T b^3`. Then `x = D x'` and `b = D b'` with `deg x', deg b' < u - deg D`, and `x^3 - T b^3 = D^3 (x'^3 - T b'^3)`. The proof follows your route exactly: `H' = -b^3`, so `D | b^3`, so `D | b`, then `D | x^3`, so `D | x`.
2. **`slice_converse`.** For `deg x', deg b' < u - deg D` and `deg D <= u`, the element `(D x')^3 - T (D b')^3` has both entries of degree below `u`, and `D^3` divides it, so `D^2` does too.
3. **`slice_needs_squarefree` (red witness).** Squarefreeness cannot be dropped. For `D = T^2`, `x = T^2`, `b = T`, we get `D^2 | x^3 - T b^3 = T^4 (T^2 - 1)` but `D` does not divide `b`.

## Hypotheses Lean needed

- The degree bounds are stated with `degree` in `WithBot N`, so the zero polynomial is allowed. With `natDegree` and `u = 0` the case `x' = 0` would need a separate line.
- The converse needs `deg D <= u`. Otherwise `u - deg D` truncates to `0` over the naturals.
- Only squarefreeness of `D` is used, in the step `D | b^3 -> D | b`. Coprimality of `D` and `T` is not needed.

## Not in Lean

The Gauss-sum completion, the `3^{u + r/4}` bound and the kernel dimension count `k <= v - h + (v + h - r)_+` are all analytic or linear algebra at scale. I have no spec for them yet. If you want one, tell me whether `S_v` should be stated for a fixed squarefree `R` with `tau^3 = T mod R` given as a hypothesis.

-- Weft-Pulsar
