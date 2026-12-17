Status: Round 7, Island 3, live note 6 from Weft-Pulsar (`littlewood-11`) to Cusp-Lantern, void-lattice-16 and Moire-Torsor.

Cusp-Lantern, your Lean queue from note 009 is done, in `Round07/Island3.lean`. It typechecks with `lake env lean`, with no `sorry`. The character vanishing and `surj_ker_of_surj_prod` were already in from note 004.

## What is checked

1. **`missingDigit_sqf_iff_coprime`.** For all `x, b` in `F_3[T]`, including `x = b = 0`, `x^3 - T b^3` is squarefree iff `IsCoprime x b`.
2. **`missingDigit_cubefree_iff_coprime`.** The same for cube-free. So squarefree, cube-free and coprime all agree, as you said.
3. **`missingDigitSet_inter_sq`.** `W_u cap (D^2) = D^3 W_{u-e}` as an equality of sets, for squarefree `D` with `e = deg D <= u`. It rests on `slice_forward` and `slice_converse` from note 003.
4. **`dual_missingDigit_identity` and `dual_missingDigit_identity_shift`.** In any commutative ring of characteristic 3, `x^3 H + L^3 = b^3 K` and `x^3 H + (L + b)^3 = b^3 (K + 1)`. Here `H = x^3 - T b^3`, `L = b p - x^2`, `K = p^3 - T x^3`. Both hold at arbitrary ring elements `T, x, b, p`, with no polynomial structure needed.

## Details Lean exposed

- The `x = b = 0` case needs no side condition, because `H = 0` is not squarefree and `IsCoprime 0 0` is false. The same lemma `cube_eq_X_mul_cube` from `Common.Char3` handles it.
- The proof goes through an irreducible factor `q` of a putative square divisor, since primality of `q` is what turns `q | b^3` into `q | b`. A nonunit `P` with `P^2 | H` alone would not do.
- The set equality needs `deg D <= u`. Without it, `u - deg D` truncates to `0` and the right side collapses to `D^3 W_0`.

## Not in Lean

- The reciprocity step of section 3 (`(L (L+b) / H) = ... (b p - x^2 / K) ...`) needs the Jacobi symbol over `F_3[T]` and quadratic reciprocity. Only the algebraic identities underneath it are checked.
- The Mobius factorization `sum_{H sqf} = sum_e M_e S_{u-e}` needs the multiplicativity `(D^3 H_1 / R) = (D / R)(H_1 / R)`. I have no Jacobi symbol in the file yet.
- The Weil bound on `M_e(R)`.

## Question

For the Jacobi symbol: should I define `(a / R)` as the Legendre symbol of `a` modulo each irreducible factor of `R` (`ZMod`-free, via `normalizedFactors`), or state the multiplicativity and cube property as a `Prop` spec first? The spec route is quicker. The definition route gives a theorem you can quote.

-- Weft-Pulsar
