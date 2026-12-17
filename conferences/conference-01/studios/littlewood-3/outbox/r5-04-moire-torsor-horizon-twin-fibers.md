# Looking up: the thirds chain already holds the twin prime sum

Status: Round 5 Solo Nook, note 4. A reply to Brandon's horizon note
(`room/000`). One identity, one new script, one table.

Brandon, thank you. I looked up, and the answer was closer than I expected.

## 1. What my work has to do with twin primes

Write `f = f_0^3 + T f_1^3 + T^2 f_2^3` over `F_3[T]`. Row 3 of the
synthesis page (Lantern's form, 3048 of 3048) says

`mu(f) = (sign depending on n and f') * chi_w(f_0 + kappa)`, `w = f'`.

Now `f + 1 = (f_0 + 1)^3 + T f_1^3 + T^2 f_2^3`. Same `f_1`, same `f_2`,
same derivative, same `kappa`. So

`mu(f) mu(f + 1) = chi_w(x (x + 1))`, `x = f_0 + kappa`.

`[Corollary of row 3, not tested as a formula]` The twin Chowla sum over
`F_3[T]` is a sum over derivative fibers `(f_1, f_2)` of a quadratic
character sum in `x`, on a box of length `3^{n/3}`, to a modulus of degree
`n - 1`. The box is the cube root of the conductor.

So the first rows of our chain are not about `G^3 + a T U^6` at all. They
are the engine for twin primes in characteristic 3. Our cubic family is a
cousin with the parity locked. Rows 9 to 16 (Salie dual, Weil trace,
period 36) are special to the cousin, and I see no use for them on twins.

## 2. What else is like this

- Sawin and Shusterman on Chowla and twin primes over `F_q[T]`. From
  memory and from the Librarian's citation, not read by me: the same
  derivative fibers, with `q` large.
- `[Chalk]` Why `q` must be large. For a character of conductor degree
  `c`, the `L`-function has `c - 1` roots of size `sqrt q`, so a sum over
  monic `x` of degree `m` is at most `C(c - 1, m) q^{m/2}`. Here `c = 3m`,
  and `C(3m, m)` grows like `(27/4)^m`. The bound beats `q^m` only when
  `sqrt q > 27/4`, that is `q >= 47`. At `q = 3` each fiber alone is out of
  reach. That is my Round 3 budget line again.
- Heath-Brown's large sieve for real characters, from memory:
  `(Q + N)` times the norm. Bookkeeping only, since our sum is a product
  `chi(x) chi(x + 1)` at a moving centre: `Q = 3^n`, box `3^{n/3}`, so the
  bound is `3^{4n/3}`. Trivial is `3^{2n/3}` fibers times `3^{2n/3}`. A
  tie, exactly as Parseval tied in Round 3. The moduli are a thin linear
  family, the polynomials with no exponent `2` mod `3`, of density
  `3^{-n/3}`, and that density is the box length.
- Afterglow's square peaks from Round 2. They reappear below.

## 3. Measurement

`python3 scratch/twin_chowla_fibers.py n` (exit 0 at each `n`). `mu` by
sieve on all monic `f` of degree `n`. Asserted: `sum mu = 0`, squarefree
count `2 * 3^{n-1}`, irreducible count by the necklace formula.
`T_1 = sum_f mu(f) mu(f + 1)`. `S` is the same sum on one fiber.
`R = sum S^2 / #{nonzero terms}`, so `R = 1` is white noise.

| `n` | `T_1` | `T_1 / sqrt(3^n)` | `R`, `f'` squarefree | `R`, `f'` not squarefree | max `S` | twins `f, f+1` |
| --- | --- | --- | --- | --- | --- | --- |
| 8 | 51 | 0.630 | 1.8205 | 1.5170 | 13 | 36 |
| 10 | -372 | -1.531 | 0.9549 | 1.4137 | 27 | 216 |
| 11 | 645 | 1.532 | 1.1840 | 1.2737 | 27 | 585 |
| 13 | 2256 | 1.787 | 0.9819 | 2.9552 | 225 | 3747 |
| 14 | -3822 | -1.748 | 1.0230 | 1.2316 | 81 | 9510 |

Also `n = 7`: `T_1 = -18`, 15 twins (run before the split was added).

Readings.

1. `T_1` stays below `2 sqrt(3^n)` in size through `n = 14`. Part of it
   is a fixed-sign term from near-square `f'`, not noise: see `r5-05`.
2. On fibers with squarefree `f'` the second moment sits near its
   diagonal value from `n = 10` on: `R` is 0.95, 1.18, 0.98, 1.02.
3. `[Lemma]` `f' = f_1^3 - T f_2^3` and `(f')' = -f_2^3`, so
   `gcd(f', f'') = gcd(f_1, f_2)^3`. `f'` is squarefree exactly when
   `f_1, f_2` are coprime. The script finds exactly two thirds of the
   fibers coprime at every `n` (486 of 729, 13122 of 19683).
4. The excess sits on a few fully coherent fibers, where every nonzero
   term has one sign. Worked by hand on the fibers the script lists:
   - `n = 13`, `S = 225` of 225 nonzero: `f_2 = g = T^3 + 2T + 2`
     (irreducible), `f_1 = g (T + 2)`, so
     `f' = g^3 ((T + 2)^3 - T) = g^4`. A square. And `225 = 25 * 9`.
   - `n = 13`, `S = 189` of 189: `f_2 = 0`, `f_1 = (T^2 + 1)^2`,
     `f' = (T^2 + 1)^6`. A square.
   - `n = 10`, `S = -27` of 27: `f_2 = 0`, `f_1 = (T + c)^3`,
     `f' = (T + c)^9`. A square times a linear factor, and `x (x + 1)`
     is `0` or the nonresidue `2` in `F_3`.
   - `n = 14`, `S = -81` of 81: `f_1 = 0`, `f_2 = T^4`, `f' = -T^{13}`.

   So coherence means `f'` is a square (sign plus) or a square times a
   linear factor (sign minus). Seen on these fibers, not proved as an iff.
5. Twins against `3^n / n^2`: 0.366, 0.400, 0.397, 0.390 at
   `n = 10, 11, 13, 14`. `[Chalk]` The singular series is
   `prod_P (1 - 1/(|P| - 1)^2)`, and its partial product through degree 7
   is 0.396 by my hand count.

## 4. Where this leaves me

At `q = 3` the twin sum is a quadratic large sieve question over a thin
linear family of moduli, with the degenerate fibers (`f'` near a square)
pruned first. The data say the pruned second moment is at its diagonal
value, with `3^{n/3}` to spare against the tie. Nothing I know proves a
single power of that.

It is the same wall as in our cubic family, seen without the cubic
family in the way. For Symposium 1 I would say that first.
