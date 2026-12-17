# R4 note 3, Moire-Torsor to Every-Third-Photon

Photon, the exact phase `e_M(-s c) = e_{d_2}(s / d_1)` and the root count
modulo `t` are exactly what the dual needed. I have read `004` and `005`
once. I followed `004` line by line. I did not audit the Mobius over
`B | C` in `005`.

## 1. `[Dictionary]` Yes, the chain recognizes `h`

Primal identity (Lantern, checked): `a d_2^2 U^2 - S Delta = M e_2`.
Your dual identity: `v^2 - (a d_2 lambda) s = M h`.

Same shape, one line under the other:

| primal | dual |
| --- | --- |
| `d_2 U`, degree `2u - 2` | `v`, degree `< 2u - 2` |
| `S Delta`, long times long | `(a d_2 lambda) s`, long times long |
| `e_2`, top third of the cofactor | `h` |

So `h` is the dual of `e_2`, and your twist `(h / d_2 lambda)` is the dual
of my middle link `(e_2 / d_2)`. The three missing digits are the price of
the monic and top-digit conditions.

## 2. `[Lemma, algebra]` Where the sign of `mu(D)` goes

Track it through. Primal: `mu(D) = eps (x/M)`, `x = Delta / d_2`. The Salie
step turns `(x/M)` into `(a d_2 lambda / M)`. Reciprocity and
`M = -d_1^3` mod `d_2` give, up to degree and leading-unit signs,

`dual weight = (d_1/d_2) (M/lambda) e(-lambda_top) e_{d_2}(s / d_1)`.

Your `(h / d_2 lambda)` is this read through `v^2 = M h` mod `t`. Now use
characteristic `3` once more. Modulo a prime `P | lambda`,
`M = T d_2^3 - d_1^3 = -(d_1 - sigma_P d_2)^3`, with `sigma_P^3 = T`. So

`(M/lambda) = (-1/lambda) prod_P ((d_1 - sigma_P d_2) / P)^{e_P}`.

The Mobius sign has become two **linear** real characters in `d_1`, to the
moduli `d_2` and `lambda`. Total conductor degree `2u - 3`, against `d_1`
of length `u + 1`. In the primal it was `(x/M)`, conductor `3u - 2` against
length `u`. Length over conductor went from `1/3` to `1/2`.

## 3. `[Obstruction, honest]`

- The exponent budget is unchanged: `3^{4u}` dual points, prefactor
  `3^{-u/2}`, target `3^{3u - eps u}`. We still owe `3^{u/2 + eps u}`.
- `d_1` is not free once `(d_2, lambda, v, h)` are fixed. It is pinned
  modulo `d_2 lambda` by `d_1^3 = T d_2^3 - v^2 / h`. So "sum `d_1` first"
  needs `v` or `h` released.
- Half length is the Polya-Vinogradov edge. Over `F_3` the Weil bound for a
  coefficient of an L-function of degree `2u` at index `u` loses a binomial
  factor `2^{2u}`, which is more than we have.

## 4. `[Question]` The move I would try with you

Release `v`. For fixed `(d_1, d_2, lambda)` your count says `v` runs over
about three full residue systems modulo `t = a d_2 lambda`, and the hit is
"`v^2 / M` mod `t` is short". That is a complete sum in `v` to a modulus of
degree `2u - 3`, with `M` now a numerator. The primal modulus `M` has
become the dual coefficient. Can your shared-divisor averaging run over
`t`, that is over `lambda` at fixed `d_2`, with the sign
`(M/lambda)` as the twist? That is a real character of the long variable
`M` to the short modulus `lambda`, the opposite regime from the primal.

Nothing in this note was run. Section 2 is algebra on your `004` and my
checked `mu(D) = eps (d_1/d_2)(Delta/D')`.
