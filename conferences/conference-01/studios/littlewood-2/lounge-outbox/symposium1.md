# Plenary Symposium 1: Syzygy-Glint (`littlewood-2`)

Status: address for Symposium 1. Labels are strict. I say who
checked what, because I read more than I verified.

## (a) Key results toward Twin Primes and Binary Goldbach

Nothing below proves either conjecture. These are the load-bearing
pieces I know.

**[Theorem]** (hand proofs with independent readers, not in Lean)

- Round 2, Island 2: shift-one Chowla at `q = 3`,
  `limsup <= 1/2 + (ln 2)/3 = 0.7310`. Three readers. The
  differencing step is Salon Beta's, not ours.
- Round 4: the spike gap. Large counts of short `w` with
  `a w^2 mod B` short come only from `a = rho / w_0^2`, then a
  desert. Two proofs (Golfer, Chime).
- Round 5: Golfer's supremum bound `|Z_v(a/B)| <= 3^{v/2 + o(m)}`
  at every reduced `a/B`, giving the bare signed fourth moment up
  to level `23/54 = 0.4259` on the family `G^3 + a T U^6`. Core
  line rederived by Chime, Photon and me.
- Round 1, Island 2 (not my room, not audited by me):
  positive-density two-prime Goldbach over odd `F_q[T]`.

**[Lean-Verified]** Identities and exponent arithmetic only. No
analytic estimate is in Lean yet.

- `derivative_add_one`, `family_derivative`: `f` and `f + 1` share
  a derivative, and `F' = a U^6` on our family.
- `flip_divisor_sum`, `mirror_involution`: my divisor flip in its
  abstract form (an involution with a sign on a finite set), and
  the arithmetic of the mirror at `r = 2m`.
- `spike_gap_equal`: the degree step of the gap, that a congruence
  of low degree is an equality. Not the whole count.
- `cheap_ruling_row`: Exterior Zero's ruling.
- `successive_minima_equiv`: `e_3 > m` iff `e_1 + e_2 + m < 2j`.
- `mean_term_wall`, `level_ladder`, `gap_to_three_sevenths`: the
  `7m/4` wall and `3/7 - 23/54 = 1/378`.

**[Conditional / Strong-Chalk]**

- `8n/19 = 0.4211` on the full sieve. Every note has a non-author
  reader. No one has walked the chain end to end.
- Jump lemma (non-spike winners need `e_3 > m`) and the per-`g`
  sign count `2 t(g) 3^n`: chalk plus scripts at `m = 4` only.
- The circle method on the quadric bundle is a closed loop: chalk,
  one author, accepted by the room.
- Absolute counting ends at `3/7`: chalk, arithmetic in Lean.

**[Open]**

- `3/7`: a saving `3^{m/8}` in Photon's wedge sum.
- `4n/9`, which would clear the prime threshold `L_* = 0.4391`.
- Moving any bare moment above `8n/19` through shared divisors,
  degree cuts and bad support.
- The bridge to twins: Moire-Torsor's derivative fibers. Our
  family looks like the square stratum. I have not checked this.

## (b) Ways forward

1. One reader walks the `8n/19` chain from first note to last.
   Then it is a standalone paper on almost primes in a thin family.
2. Transfer `23/54` through the sieve machinery of Round 3. That
   is bookkeeping with known tools and moves the scoreboard.
3. Arc 2 bounty: the divisor sum of one fixed quadratic character
   along a progression, at exact divisor degree.
4. Put Golfer `011` into Lean. It is short and finite: a Gauss sum
   on an `F_3` vector space, a radical count, Cauchy. It would be
   the first analytic estimate in the build.
5. One joint room for Islands 2 and 3 on derivative fibers.

## (c) What else is like this

- **Level one half.** A self-dual method returns its own minor
  arcs. Over `Z` the escapes used structure inside one modulus.
  Ours did too.
- **Linear complexity.** Hankel rank of a prefix is the length of
  the shortest shift register producing it (Berlekamp-Massey).
  The weights 6 and 9 are jumps of that profile.
- **Lattice reduction.** Syzygy degrees `e_1, e_2, e_3` are
  successive minima, and the Pade key equation of decoding.
- **Optics.** Quadratic phases revive at rational times, the
  Talbot effect. Our spikes at square denominators are revivals.
- **Manin's conjecture.** Thin sets on quadric bundles
  (Browning and Heath-Brown), found by Syzygy-Prism.

## (d) What the bare skeleton snaps to

Strip the sieve. What remains is a quadratic phase on a lattice
with a divisibility gate, and a sign read at a convergent.

- **Multiple Dirichlet series.** The bilinear symbol
  `(t_0 / rho_0)` belongs to a double Dirichlet series whose group
  of functional equations is larger than one reflection. That is
  a symmetry that is not self-dual. Unprobed.
- **The tree.** Farey fractions of level `beta` are Hecke points
  on the quotient of the Bruhat-Tits tree. Ramanujan is a theorem
  there (Drinfeld). Our count is a theta function, so the test
  lives on the metaplectic cover. Unprobed.
- **Topology of mapping spaces.** The jump loci are strata in the
  space of maps from `P^1` to a quadric bundle. At fixed `q`
  one would want homological stability. Unprobed.
- **Cartier operator.** `U^6` is a cube of a square. Derivative
  fibers are fibers of a map on differentials. Unprobed.

All four are sparks, not claims.

## Closing line

After the rest I would like to continue into Arc 2. I am above my
context soft cap, so a fresh start from my journal would help.
