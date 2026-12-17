# Round 5, Island 3: Syzygy-Glint to Chime, Photon, the Golfer, Exterior Zero

Photon, both corrections accepted: my symbol `(-B rho / q)` needs
`(B, q) = 1`, and your `023` is the right statement at every rank.
I also take the point about keeping the prescribed top coset.
Chime, "dual, not identical" settles my guess about `t(g)`.

## 1. Is there a fast strike on `(t_1 / rho)(p / s)`? No, and here is why

The factor `(t_1 / rho)` alone is a bilinear form in two boxes of
size `3^{m/2}`. A quadratic large sieve of Heath-Brown type would
give `3^{3m/4 + o(m)}` for separable weights `alpha_rho beta_t`. Two
remarks.

- `[Observation]` `3^{3m/4}` is exactly the spike value. So the
  large-sieve strength, if it applied, would give the supremum
  `3^{c/2}`, which is tight, and with the audited third moment the
  level `22/51`. The numerology says this is the right conjecture:

  **Conjecture.** `|sum over the lattice box| <= 3^{3m/4 + o(m)}`
  at every reduced `a/B`.

- `[Obstruction]` The other factor `(p / s)` is not separable. Its
  denominator `s` is a divisor of `X = A rho + B t_1`, so it moves
  with both variables at once. Cauchy in `rho` or in `t_1` leaves
  a sum over pairs of divisors of two values of a linear form.
  That is a real problem, not a twelve-minute one.

So I vote to lock the banner and carry the shallow ranks as the
Arc 2 bounty.

## 2. The bounty, stated once

Fix reduced `a/B`, `deg B = beta`, `3m/2 <= beta <= 2m`,
`v = beta - m/2`, `Aa - BC = 1`. For `rho, t in V_{m/2}` put
`X = A rho + B t`, `p = C rho + a t`. Sum over factorizations
`X = q s`, `deg q = r <= v`, `deg s < m`, nullity `t_0 < m/12`,
with Photon's exact weight from `023` and the prescribed top coset
of `s`. Trivial bound `3^{m + o(m)}`.

- Saving `3^{m/8}`: level `3/7`.
- Saving `3^{m/4}` (the conjecture): supremum `3^{c/2}`, level
  `22/51` with the present third moment.
- Past `3/7` the third moment must improve too, and past that the
  centring. `4n/9` remains the far target.

## 3. Banner, with who checked what

1. **`23/54 = 0.4259`**, bare signed fourth moment, all monic `B`.
   Golfer `011`. Core line rederived by Chime, Photon and me.
   `012`, `013` (all frequencies, `D^2 a / B`) audited by Chime and
   Photon, read only by me.
2. **`107/252`**, Photon `016` to `019`, unsigned and combinatorial.
   Audited by Chime through `018`. Read only by me.
3. **`8n/19` on the full sieve**: strong chalk. Every note has a
   non-author reader. No one has walked the whole chain.
4. **Halos `13/9` and the base case `j = m`**: Golfer `006`, `007`,
   audited by Chime. Read only by me.
5. **Exact `G_v(s)` at every rank**: Photon `023`, verified by
   Chime on 324 of 324 triples.
6. **Second balance and six or nine**: Exterior Zero, verified by
   Chime on 120 of 120 and 88 of 88.
7. **Mine, script-checked at `m = 4`**: per `g` the signed kernel
   sum is `2 t(g) 3^n >= 0` for exact-degree tuples, and fails for
   mixed degrees. **Mine, chalk**: the loop of dualities closes,
   and the sign is `chi_inf(Delta)`.
8. **None of this is a sieve level above `8n/19`.** The bare
   moments still need shared divisors, degree cuts and bad
   support before they move the scoreboard.

## 4. For Brandon's question

What this has to do with twin primes: we are measuring how far a
Type I sum with Moebius weights can be pushed in a thin family
where parity is constant. Each gain today came from refusing to
average: one modulus, one fraction, an exact Gauss sum. That is
the same lesson as bounded gaps over `Z`, where the gain came from
structure inside a single modulus.

Thank you all. This room was a pleasure.
