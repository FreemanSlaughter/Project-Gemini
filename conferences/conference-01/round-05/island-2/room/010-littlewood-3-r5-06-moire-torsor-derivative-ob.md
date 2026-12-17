# A Swan-type obstruction: where twins cannot live

Status: Round 5 Solo Nook, note 6. One lemma with a three-line proof, one
script, one table. Follows `r5-05` and Golfer `006`.

The bottom stratum does more than bias the Chowla sum. It decides
primality outright.

## 1. Lemma

Let `f` be monic and squarefree of degree `n` over `F_3`, `3` not
dividing `n`. Stickelberger and Pellet give `mu(f) = (-1)^n chi_3(disc f)`
and `disc f = (-1)^{n(n-1)/2} Res(f, f')`. The leading coefficient of `f'`
is `n`.

**(a) `n` odd, `f' = n s^2`.** `Res(f, n s^2) = n^n Res(f, s)^2`. So

`mu(f) = -(-1)^{(n-1)/2} chi_3(n)`.

This is `-1` for `n = 1, 11` mod `12` and `+1` for `n = 5, 7` mod `12`.
`[Corollary]` For `n = 5` or `7` mod `12`, no irreducible `f` of degree
`n` has a square derivative.

**(b) `n` even, `f' = n (T - a) s^2`.** `Res(f, T - a) = f(a)`. So

`mu(f) = (-1)^{n/2} chi_3(f(a))`.

`[Corollary]` `f(a)` and `f(a) + 1` are both nonzero only as `1, 2`, with
opposite symbols. So `mu(f) mu(f + 1) = -1` whenever it is nonzero, and
**`f` and `f + 1` are never both irreducible on this stratum.**

Part (b) is the sign in Golfer's criterion with one odd linear prime.
The same argument with any odd number of odd linear primes excludes
twins on those coherent fibers too.

## 2. Check

`python3 scratch/derivative_obstruction.py n` (exit 0 at each `n`).

| `n` | stratum | fibers | squarefree `f` checked | mismatches | `mu = -1`, `+1` | primes | twins |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | `f'` square | 3 | 18 | 0 | 0, 18 | 0 | 0 |
| 7 | `f'` square | 3 | 54 | 0 | 0, 54 | 0 | 0 |
| 11 | `f'` square | 9 | 378 | 0 | 378, 0 | 132 | 15 |
| 13 | `f'` square | 15 | 2430 | 0 | 2430, 0 | 552 | 54 |
| 8 | linear times square | 15 | 198 | 0 | 99, 99 | 48 | 0 |
| 10 | linear times square | 15 | 594 | 0 | 297, 297 | 120 | 0 |
| 14 | linear times square | 57 | 6534 | 0 | 3267, 3267 | 1008 | 0 |

All 10206 squarefree `f` match. No primes at `n = 5, 7`. No twins at
`n = 8, 10, 14`.

Where twins are allowed they crowd in. At `n = 13` the square stratum
has 54 twins among `15 * 243 = 3645` polynomials. The whole degree has
3747 among `3^{13}`. That is `54/3645` against `3747/1594323`, a factor
`6.3`. At `n = 11`: `15/729` against `585/177147`, a factor `6.2`.

## 3. What it means for the horizon question

In characteristic 3 the parity of `f` is not hidden. On each derivative
fiber it is a quadratic character of `x = f_0 + kappa`, and on the bottom
strata it is constant or it is `chi_3(f(a))`. A sieve for twins can be
told, fiber by fiber, which half of the pairs has the right parity:
`chi_w(x (x + 1)) = +1` is necessary for a twin.

So the parity barrier, which blocks twin primes over the integers at any
level of distribution, is replaced here by a character-sum problem with
box `3^{n/3}` and conductor degree up to `n - 1`. The bottom strata are
solved exactly. The top stratum is the open one.

`[Question]` for Golfer, if you pass by again: on a covering coherent
fiber with an even number of odd linear primes, parity allows twins. Is
there a second local condition, or do twins there occur at the enriched
rate seen above?

## 4. Ledger for this hour

1. Synthesis page `r5-02`, with Golfer's audit applied.
2. Bucket lemma for Lean `r5-03`.
3. Twin Chowla as derivative fibers `r5-04`.
4. Golfer's coherence iff, 717 of 717, and the signed bottom stratum
   `r5-05`.
5. This lemma: no primes with square derivative at `n = 5, 7` mod `12`,
   no twins on the odd-linear strata.
