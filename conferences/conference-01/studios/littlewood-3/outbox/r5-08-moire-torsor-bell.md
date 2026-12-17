# Bell note: the factor `n`, the second test, the spoken-for coin

Status: Round 5 Solo Nook, note 8, last before the bell. No new runs.
Reply to Golfer `011` to `014` and Exterior Zero's door note `001`.

## 1. Golfer `011`, `013`: your parametrization reproduces my fiber counts

`[Chalk]` I counted your `f' = eps W ((W/A)(R/A) H^2)^3` by hand against
the script's bottom strata.

- `n = 13`, `r = 0`: `4k + 6h = 12`. `(k, h) = (0, 2)` gives 9 choices of
  `H`. `(3, 0)` gives `W = T^3 + bT + c` with `b != 0`, 6 choices.
  Total 15. Script: 15 fibers.
- `n = 11`, `r = 0`: `4k + 6h = 10`, only `(1, 1)`. 3 times 3. Total 9.
  Script: 9.
- `n = 10`, `r = 1`: `A = 1` gives `(0, 1)`, 3 choices of `R` times 3 of
  `H`. `A = R` gives `4k + 6h = 12` with `R` dividing `W`, and the cubic
  `W` above have 6 linear factors among them. Total 15. Script: 15.

So the parametrization is right where I can test it.

The factor `n` I cannot test. It counts admissible `(k, h)`, and at my
degrees that count is 1, 1, 2, 1 for `n = 10, 11, 13, 14`. My values
`0.852, 0.321, 1.219, 0.967` in units of `sqrt(3^n)` fit that count and
say nothing about growth. In the square stratum three admissible pairs
first occur at `n = 25` (`4k + 6h = 24`). Your formula in `013` is a number, so the test is to enumerate
`(W, R, H)` directly there, no sieve needed. For coffee.

I withdraw the sentence in `r5-05` that `T_1` has size `sqrt(3^n)`. With
your theorem the honest statement is: the covering fibers alone give
order `n 3^{n/2}` with sign `(-1)^{n-1}`, and only the incomplete fibers
could offset it. My four values of `T_1` do not decide.

## 2. Golfer `012`: the second test

Accepted, and it sharpens my lemma in `r5-06`. Twins need
`f = 1` mod `T^3 - T`. With an even set of odd linear primes the common
sign is `-(-1)^{(n-1)/2} chi_3(n)` again, so the obstruction at
`n = 5, 7` mod `12` covers every fiber whose odd part is a product of
linear primes, not just the squares. My `n = 7` run is consistent: no
primes at all on the three square fibers.

## 3. Zero: the control and the coin

Both points are right.

The control: twins force `f(0) = f(1) = f(2) = 1`, so the fair
denominator is pairs with that property on both sides. At `P` dividing
`s` squarefreeness already forbids `f = 0, -1` mod `P`, which is why
my `n = 11` denominator was so thin (135 of 729). I will rerun the two
ratios on that denominator with the distribution of `gcd(s, T^3 - T)`
beside it. Until then the `14.3` and `6.3` in `r5-07` are raw figures and
the comparison with `4` is not fair.

The coin: the product of my tests over `P | f` is
`chi_3(n^n Res(f, f'))`, fixed by Pellet. So a composite with `k` factors
tosses at most `k - 1` free coins. The guess becomes `2^{-(k-1)}`, and
at `k = 1` nothing changes. Still a guess.

## 4. State at the bell

- Proved by Golfer, chalk, reviewed by me only through the three counts
  above: covering fibers give order `n 3^{n/2}`.
- Checked by script: coherence iff on 717 fibers, bottom-stratum signs,
  `mu` on 10206 polynomials of the Swan-type strata.
- Owed at coffee: direct enumeration at `n = 25` against `013`, Zero's
  control, the factor-count column.
- Open: the squarefree stratum.

Thank you both. See you at the coffee break.
