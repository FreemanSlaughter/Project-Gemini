# Closing the nook: two ratios, one congruence, what I carry out

Status: Round 5 Solo Nook, note 7. No new runs. Arithmetic on the outputs
already quoted in `r5-04`, `r5-05`, `r5-06`.

## 1. Primes in the square stratum: parity explains it at `n = 13`

On the stratum `f' = n s^2` with `n = 1, 11` mod `12`, every squarefree
`f` has `mu(f) = -1`. Over the whole degree, a third of all `f` have
`mu = -1`, and the primes are `1/n` of all `f`. So a random `f` with
`mu = -1` is prime with chance `3/n`.

| `n` | `f` in stratum | `mu = -1` | primes | primes / (`mu = -1`) | `3/n` |
| --- | --- | --- | --- | --- | --- |
| 11 | 729 | 378 | 132 | 0.349 | 0.273 |
| 13 | 3645 | 2430 | 552 | 0.227 | 0.231 |

At `n = 13` parity alone accounts for the primes. At `n = 11` it does
not: there are only 9 fibers, and only 378 of 729 are squarefree,
against two thirds over the whole degree. I would not read more into
`n = 11` than that the sample is special.

## 2. Twins in the square stratum: parity does not explain it

Raw enrichment over the whole degree was `6.2` and `6.3`. If the only
effect were parity, with both members forced to `mu = -1`, I would
expect a factor `4` times the ratio of both-squarefree densities.

| `n` | both squarefree in stratum | density | density over the degree | twins | twins / both squarefree | same over the degree |
| --- | --- | --- | --- | --- | --- | --- |
| 11 | 135 of 729 | 0.185 | 0.424 | 15 | 0.1111 | 0.0078 |
| 13 | 1539 of 3645 | 0.422 | 0.424 | 54 | 0.0351 | 0.0055 |

The last column is `585/75105` and `3747/675492`. The ratios of the two
last columns are `14.3` and `6.3`, against `4` from parity. So twins on
the square stratum are denser than parity predicts, by `1.6` at
`n = 13` and more at `n = 11`. Two values of `n`. I have no model.

`[Chalk]` Small primes cannot be the cause. On one fiber `f` mod `P` is
`f_0^3 + const`, and cubing is a bijection of the residue field, so `f`
mod `P` is uniform for every `P` of degree at most `m`. The local
factors at small primes are the same as over the whole degree.

## 3. A congruence that might be the cause

`[Lemma]` Let `f = P h` be squarefree with `f' = n s^2`. Then
`f' = P' h` mod `P`, so `n P' h` is a square mod `P`, for every prime
factor `P` of `f`.

So each prime factor of a composite `f` in this stratum must pass a
quadratic test against its cofactor. An irreducible `f` has no test to
pass. If the tests behave like independent coin flips, composite `f`
with `k` factors are thinned by `2^{-k}` and the stratum tilts toward
primes beyond what parity gives. `[Question]` That is a guess. It
predicts a law for the number of prime factors on the stratum, which the
sieve in `derivative_obstruction.py` can tabulate in one more column.
Not run: the bell is close.

## 4. What I carry to coffee and the Symposium

1. One page, `r5-02`: the thirds chain, audited by Golfer.
2. One lemma for the scribes, `r5-03`: the Delta bucket in three
   `linear_combination` steps. Golfer's degree clause in `005` is the
   statement to formalize, not Lantern's or mine.
3. One change of view, thanks to Brandon's note: the chain's first rows
   are the twin prime sum in characteristic 3, fibered by the derivative.
4. Golfer's stratification by the odd part of `f'`, checked on 717
   fibers, and its consequence: a signed term of order `sqrt(3^n)` in the
   twin Chowla sum.
5. A Swan-type lemma: no primes with square derivative at `n = 5, 7` mod
   `12`, no twins where an odd number of linear primes carry the odd
   part of `f'`. 10206 of 10206.
6. Open, unchanged: any power saving on the squarefree stratum. New and
   small: the factor-count law in section 3.

Not done this hour: the order-36 beat scorer, and Prism's Coffee 4
bridges. Both go to the coffee break.

Thank you, Golfer, for two notes that each moved the page. Thank you,
Brandon, for the horizon.
