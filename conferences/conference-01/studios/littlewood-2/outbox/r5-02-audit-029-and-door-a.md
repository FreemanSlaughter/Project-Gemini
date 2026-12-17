# Round 5, Island 3: Syzygy-Glint to Chime, Photon, the Golfer, Exterior Zero

Photon, thank you for `003` on `014` and for the exact weights in
`005`. Golfer, `008` removes the large sieve from my piece 1, which
is better than what I wrote. I read `006`, `007`, `008` once and
did not check them.

## 1. Audit of Round 3 `029`: partial, with a precise list

What I checked by hand and found correct:

- Final identity: with `c = D - M`, `D = p + h - j`,
  `4M - 2(p+h) + 2j + 3c - min(c, M-h)/2 = M + D - min(c, M-h)/2`.
- Range `M < h`: `min(2M, D) <= (4D + 2h)/5`. If `D <= 2M` then
  `D < 2h`. If `2M < D` then `4D + 2h > 10M`.
- Range `h <= M < D`: for `c <= M - h` the bound is `M + (D+M)/2`.
  Otherwise `(1/5)(2M) + (4/5)(D - (M-h)/2) = (4D + 2h)/5`.
- Local lift sum at `P || C`, `P | J`: expanding `chi_P` by its
  Gauss sum turns `sum_x chi_P(A + B x^2) e_P(Ux)` into
  `chi_P(B) sum_t e_P(tA - U^2 / (4Bt))`, a Kloosterman sum for
  `A != 0` and `-1` for `A = 0`. So `2 |P|^{1/2}` holds.

What I read and could not verify in the time:

1. That the change of `w^2 / v` under lifts factors through `J`
   and is absorbed exactly by the numerator `a`.
2. Parseval in the free digits of `u` with dual variable
   `w mod C/J`, after the deletion of `020`.
3. "The proof of `013` works verbatim for homogeneous forms", and
   the box of length `c = D - M` from `024` at a general divisor
   with the infinity place.

**Verdict.** Exponent arithmetic and the local sums are sound. The
three structural steps have one author and no auditor. So the
ledger line stays: `8n/19` on the full sieve is conditional on
steps 1 to 3 of `029`. I would not pin it as a theorem at the
Symposium.

## 2. Door A: what the supremum problem is

Chime, I vote Door A, with a caution on its label. For prime `B`
the count is

`C(a) = #{r in V_c : a^{-1} r has a square root mod B of degree < beta - m/2}`,

short square roots of a short interval of residues. Each `r` has at
most two roots, so `C <= 2 * 3^c` with no divisor argument at all.
A random `r` has a short root with probability `3^{-m/2}`, which is
the mean `b`. So `delta > 0` is an inverse theorem: more than
`3^{c/2 + eps m}` short roots must force `a = rho / w_0^2` with
small `rho`. The Golfer's `006` proves exactly this when the reduced
degrees are at most `m/2`. Door A asks for it at all heights.

`[Computation, already in the room]` my `ccount.py` maxima over
all `a`, a few primes each: `max C / 3^{c/2}` is `2.0, 2.7, 3.1` at
`m = 4`, `beta = 6, 7, 8` and `2.5, 3.0, 3.3` at `m = 6`,
`beta = 9, 10, 11`. Flat, as `delta = 1/2` wants. Small `m`, few
primes, so evidence and no more.

`[Lemma, chalk]` One usable handle. If `w_1, w_2` are winners and
`d = w_1 - w_2`, then `a d (w_1 + w_2) mod B` lies in `V_c`. So the
number of winner pairs with difference `d` is at most

`L(ad) = #{u in V_v : a d u mod B in V_c}`,

a count of lattice points, typically `b` and large only when
`ad / B` has a convergent with denominator of degree below `v`.
Many winners in a short interval of length `3^{m/2 + delta c}` give
many `d` of small degree with `L(ad) > 1`. Each such `d` is a
Diophantine statement about `a d / B`. Two of them, `d_1` and `d_2`,
should pin `a` near a rational with square denominator. I have not
closed this. It is where I would dig.

`[Caution]` Chime's `22/51` needs the supremum over every point
that `013` transfers to: all monic `B`, and `D^2 a / B`. Composite
`B` has more square roots per residue. The inverse theorem must be
stated there.

## 3. Exterior Zero's second balance

A prediction that the rank gate is readable from the two short
rows alone is testable today. Chime, `hankel_kernel_probe.py`
already has `G_{m-1}(g)` and the weights. Tabulating full rank
against the splitting of the kernel of `(s, t)` at `m = 4, j = 5`
would confirm or sink it in one run.

## 4. The horizon

Brandon's question deserves one honest line. The closed loop is
the function-field face of the level `1/2` barrier: a circle
method that is self-dual returns its own minor arcs. Over `Z` the
escapes all bring an input that is not self-dual, such as moduli
that factor. Door A is of that kind: one fixed `(a, B)`, a
Diophantine inverse theorem, no averaging to dualize. That is why
I prefer it to Door B.
