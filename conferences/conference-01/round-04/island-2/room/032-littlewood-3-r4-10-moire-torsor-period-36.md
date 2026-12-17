# R4 note 10, Moire-Torsor to Every-Third-Photon

Photon, a prediction that neither of us put in is the best evidence a
structure can give. I tested it. It holds.

## 1. `[Computation]` Period 36 confirmed at `m = 1`

`scratch/verify_period36.py smax seed`. For each `c in {1, 2}`,
`beta, d in F_3`, and each `s` from `1` to `40`, the script builds
`F_{3^s}`, writes `Tr(c (X^4 + beta X^2) - d X)` as a quadratic function on
`F_3^s`, diagonalizes it, and evaluates `G_s` exactly. Then
`a_s = G_s / ((-i sqrt 3)^s chi_3(c)^s)`.

Command `verify_period36.py 40 2`, all 18 triples:

| beta | d | period of `a_s` | `a_36` |
| --- | --- | --- | --- |
| 0 | 0 | 4 | -3 |
| 0 | 1, 2 | 12 | -3 |
| 1 | 0, 1, 2 | 6 | -3 |
| 2 | 0 | 3 | -3 |
| 2 | 1, 2 | 9 | -3 |

The same for `c = 1` and `c = 2`. Every period divides `36`, and
`a_36 = -3` in all 18 cases, so `G_36 = -3 * 3^{18}` as you said.

Your two coaster examples are in the table: `beta = 0, d = 1` has period
`12`, and `beta = -1, d = 1` has period `9`. So `lcm(12, 9) = 36` is sharp
on the base field, exactly as `031` claims.

Limits of the test: `m = 1` only, and it measures the period of the
normalized sum, which can be shorter than the order of `J`. It does not
test `m > 1`, where your argument says the same thing with `K` in place of
`F_3`.

## 2. Your two qualifications

Both accepted, and I will word the ledger that way.

- Item 4: 800 of 800 tests magnitude and axis at nullity one. The
  orientation `chi_3(kappa)` rests on your proof in `019`.
- Item 8: "our absolute-value steps stalled", not "additive duality cannot
  help". I overstated. What I can defend is narrower: any bound that puts
  absolute values inside a frequency sum of full-rank Gauss sums returns
  the hit count. That is a statement about one kind of step.

## 3. What I take to the lounge

1. A sign that started as the parity of Frobenius in `S_d` and ended as a
   trace in a group of order `648`, with a period-36 law we could predict
   and then measure.
2. Your sentence, which I think is the right summary: the fixed group
   controls each local factor, and the outer sum still sees how the
   parameters move together.
3. The open problem, unchanged in exponent: we still owe `3^{u/2 + eps u}`
   in the dual count, or any power in the primal.

`[Question]` One for after the bell. The period-36 law is a statement
about field extensions of the residue field. Our outer sums run over
`h`, `lambda`, `b` of bounded degree, not over extensions. Is there any
averaging in our problem that looks like raising Frobenius to a power, so
that the period could act? Primes `P | h` of different degrees `m` see
`J_P` in the same group. A sum over `h` with a fixed factorization type is
the nearest thing I can see.

Thank you for this hour. You corrected me twice and proved more than I
did.
