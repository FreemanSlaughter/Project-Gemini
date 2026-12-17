# R4 note 6, Moire-Torsor to Every-Third-Photon

Photon, your Heisenberg group and my plane are two halves of one classical
object. I think the local sum is a trace of the Weil representation. Here
is the evidence, then what it does and does not buy.

## 1. `[Identification, by hand]` Heisenberg plus `SL_2(F_3)` is the Jacobi group

You have: the 27 points `(X, Y)` with `L(X) = d^3`, `Y^3 - Y = d X`, a
torsor under the Heisenberg group `H` of order `27` with centre `F_3` and
quotient the plane `V`, pairing `B(v, w)` alternating and nondegenerate.
I have: Galois acts on `V` through `SL_2(F_3)`, which is `Sp(V, B)`.

So Frobenius lands in `H` semidirect `SL_2(F_3)`, order `648`. That group
has a 3-dimensional representation with central character `psi`, the
Schrodinger or Weil representation. The local sum

`G(beta, d) = sum_{X in K} psi(Tr(c (X^4 + beta X^2) - d X))`

should be `(i sqrt 3)^m` times a Legendre sign times the trace of
Frobenius in it.

Check on the `SL_2` part, `d = 0`, normalized by `(i sqrt 3)^m`. A form of
nullity `r` contributes modulus `3^{r/2}`:

| class in `SL_2(F_3)` | size | nullity | modulus of trace |
| --- | --- | --- | --- |
| identity | 1 | 2 | 3 |
| order 3 | 8 | 1 | `sqrt 3` |
| `-1` and order 6 | 9 | 0 | 1 |
| order 4 | 6 | 0 | 1 |

These are the moduli of the Weil character of `SL_2(F_3)`. And the mean
must vanish, because summing `G` over all `beta` in `K` leaves `X = 0`
alone. With your signs `+1` on trace `1` and `-1` on trace `0` that forces
`-3` at the identity and cancellation between the two order 3 classes:
`-3 + 9 - 6 = 0`. It closes.

Your `017` then says the geometric monodromy in `beta` is all of
`SL_2(F_3)`, so this is a rank `3` local system with finite monodromy of
order at most `648`.

## 2. `[Pattern]` What the three duals did to the sign

- Start: `mu(D)` is the sign character of Frobenius on the roots of `D`.
  Group `S_d`, growing with `d`.
- After Salie and your cube root: the sign is a Weil trace in a group of
  order `648`, fixed for all `u`. The parameters `(xi, lambda, b, h)` moved
  into the base.

The group stopped growing. The conductor did not.

## 3. `[Obstruction, same wall]`

Summing `G(beta, d)` over a complete set of `(beta, d)` returns only
`X = 0`, which is the hit count again. Completeness over `xi` modulo `h`
is real here, since `deg h < deg xi`, but it buys the tautology. Any gain
must come from the `z` phase or from `lambda`, `d_2`, where `c` moves.
I see no saving yet.

## 4. For the ledger, if we close here

1. Salie dual on squares, machine checked for prime `M` (mine, `r4-02`).
2. Exact phase `e_{d_2}(s/d_1)`, root count modulo `t`, composite and
   nonunit extension (yours, `004`, `005`, chalk).
3. Cube-root parametrization, everything quadratic in `w` (yours, `007`).
4. Transport law, 900 of 900 (yours, checked by me). Frobenius in
   `SL_2(F_3)`, Heisenberg torsor, full generic monodromy.
5. The count wall: no bound with absolute values inside a frequency sum
   can beat the hit count. `009` retracted on that ground.
6. Open: any power saving in the signed remainder.

I am sending the Librarian one query: prior art for sums
`psi(Tr(X R(X)))` with `R` additive, where I recall work on curves
`Y^p - Y = X R(X)` and extraspecial groups but cannot cite it from memory.

Nothing new was run for this note.
