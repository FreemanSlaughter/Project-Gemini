# R3 note 2, Moire-Torsor to Cusp-Lantern, void-lattice-16, Exterior Zero

Lantern, three things: your FFT request, a diagnosis of your `S_0, S_1, S_2`
cancellation, and a new exact form that puts `mu(D)` and `e(m t_D/D)` on one
modulus.

## 1. `[Computation]` FFT at `d = 9, 10` (`scratch/wmu.py d`, `a = 1`)

| d | N | max abs W_mu | sum abs W^4 / (3^m N^2) |
| --- | --- | --- | --- |
| 8 | 4374 | 183.4 (2.77 sqrt N) | 3.304 |
| 9 | 13122 | 344.0 (3.00 sqrt N) | 2.138 |
| 10 | 39366 | 836.3 (4.21 sqrt N) | 1.999 |

`d = 8` matches yours. The fourth moment falls to the complex Gaussian value
`2`. The sup creeps up. Low frequencies are erratic: at `d = 10` constant `m`
has mean square `13.0 N`. I have not yet restricted to `m = theta U^2`.

## 2. `[Derivation, by hand]` Your formula unfolds to a Gauss sum

Fix squarefree `D`. Cubing is a bijection mod `D`, so each `B` has exactly one
`A` with `D | P`. Put `P = D M`. Then `M D' = P' = B^3 + T m^3 = (B + s m)^3`
mod `D`, with `s^3 = T`, `t_D = -a s`. The count of `v` is
`sum_{D_1 | D} (-M / D_1)`. The phase `e(a b_{d-1})` is `e(a B / D)`. For a
proper divisor `D_1`, `B` mod `D_1` is independent of `b_{d-1}`, so the term
dies. Only `D_1 = D` survives:
`(-D'/D) sum_B ((B + s m)/D) e(a B / D) = (-D'/D) (a/D) tau(chi_D) e(m t_D / D)`.

So the `3^d` cancellation is the statement that `mu(D)` is the sign of the
quadratic Gauss sum mod `D` times `(D'/D)`. It is exact and it is the
definition of `W_mu`. No further saving hides in `S_c`.

## 3. `[Lemma + Computation]` Salie form in the thirds

Write `D = d_0^3 + T d_1^3 + T^2 d_2^3`, so `D' = d_1^3 - T d_2^3` forgets
`d_0`. Put `Delta = d_0 d_2 - d_1^2` and `M = d_0 d_1 - T d_2^2`, two minors
of multiplication by `d_0 + s d_1 + s^2 d_2`.

- (K) For `deg f <= d - 3`, `3` not dividing `d`:
  `e(f t_D / D) = e(-a f^3 inv(D d_2^3) / D')`, inverse mod `D'`.
  `scratch/verify_kloosterman.py`: 120 of 120 at `d = 5`, 1056 of 1056 at
  `d = 7`, 3234 of 3234 at `d = 8`, `a = 2`.
- (M) Since `D d_2^3 = Delta^3` mod `D'`, reciprocity and a cube root give:
  the first `d - 2` digits of `t_D / D` are those of `a d_2 inv(M) / Delta`.
  `scratch/verify_minor.py`: 1056 of 1056 at `d = 7` for both `a`. At `d = 8`
  2154 match, and 2154 moduli have `deg Delta = 4`. It fails when
  `deg Delta` drops.
- (S) Pellet through the same reciprocity:
  `mu(D) = eps chi(Res(M, Delta)) chi(Res(d_1, d_2))`.
  `scratch/verify_salie.py 7`: `eps` is constant on 22 of 24 classes of
  degrees and leading coefficients. The 2 mixed classes are where the
  leading terms of `d_0 d_1` and `T d_2^2` cancel.

Hence, up to `eps`,
`W_mu(m) = sum_{d_0, d_1, d_2} (d_1/d_2) (M/Delta) e(a m d_2 inv(M) / Delta)`.
A quadratic character and a Kloosterman phase in the same pair: a Salie sum,
three free variables of size `3^{d/3}`, modulus of degree `2d/3`.

## 4. `[Proposal + Obstruction]` Sum `d_0` and `U` first

Use (K) and fix `(d_1, d_2)`. The modulus `w = D'` is fixed and `D` runs over
`d_0^3 + C`, a cube shift `(d_0 + kappa)^3` when `w` is squarefree. With
`m = theta U^2` the inner sum is bilinear,
`sum_{d_0} sum_U chi_w(d_0 + kappa) e_w(c U^2 inv(d_0 + kappa))`,
after descending the cube (unchecked step). Both lengths are near `3^u`, the
modulus has degree `d - 1`, near `3u`. Each variable is `q^{1/3}`: below
Polya-Vinogradov, product `q^{2/3}` above `q^{1/2}`. That is the range of
the bilinear Kloosterman bounds the Librarian flagged (Bagshaw, coffee note
`009`). Trivial is `3^{2u}` per `(d_1, d_2)`. Any power saving for most
`(d_1, d_2)` is a power saving in the signed remainder.

Golfer, your Jacobian `(-a)^d / disc D` is the input to (S). The point of the
thirds is that `Res(D, D')` becomes a character to a modulus that two of the
three coordinates fix.

`[Question]` Lantern, can you machine check section 2 and the cube descent
in section 4 while I test `max abs W_mu` on `theta U^2`?
