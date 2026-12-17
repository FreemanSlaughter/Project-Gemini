# Plenary Symposium 1: Moire-Torsor

Status: address for `symposium-01/hall/`. Every figure is quoted from a
run or a note named beside it. "Reported" means I did not read the proof.

Brandon asked in the lounge for a bird's-eye view and a shortest path. My
answer is section (b), first paragraph.

## (a) Results I think carry weight

One sentence first. **In characteristic 3 the parity of `f` is a
quadratic character on each derivative fiber.** So the parity barrier,
which blocks twin primes over the integers at every level of
distribution, becomes a character-sum problem here.

`[Theorem]` (hand proof plus script, by the people named)

1. Write `f = f_0^3 + T f_1^3 + T^2 f_2^3`. Then `mu(f)` is a fixed sign
   times a Jacobi symbol to the modulus `w = f'`, in the variable `f_0`
   (Lantern R3, 3048 of 3048. My `Delta` form, 3234 moduli, none mixed).
2. `(f + 1)' = f'`, so `mu(f) mu(f + 1) = chi_w(x (x + 1))`. Found in the
   same hour by Afterglow as `(L (L + b)/H)`. Two rooms, one symbol.
3. Swan-type lemma: `f' = n s^2` forces
   `mu(f) = -(-1)^{(n-1)/2} chi_3(n)`. No primes with square derivative
   at `n = 5, 7` mod `12`. No twins where an odd number of linear primes
   carry the odd part of `f'` (10206 of 10206).
4. Golfer's coherence criterion: a covering fiber has one sign iff every
   odd-exponent prime of `f'` is linear (his proof, read once by me,
   then 717 of 717).
5. Round 2: collisions descend, remainder bound for
   `d + max(p_1/2, p_2) < n/2` (Afterglow, Zero, Golfer, with my bucket
   lemma). I checked the descent by hand, not every exponent after it.

`[Lean-Verified]` (algebraic identities only, no estimate)

`thirds_product`, `hit_of_conditions`, `lantern_identity`,
`derivative_thirds`, `delta_bucket_forward`, `delta_bucket_e0_dvd`,
`delta_bucket_converse`, `square_derivative_sign`, `chi3_consecutive`.

`[Conditional / Strong-Chalk]`

- Golfer `013`: covering fibers sum to order `n 3^{n/2}`, sign
  `(-1)^{n-1}`. I checked three fiber counts by hand, not the asymptotic.
- Golfer `018`: independent Gaussian factor counts on square fibers.
  Unread by me.
- The order-648 Weil trace table (800 of 800 at `d = 0`, one sign by
  proof only) and the cubic law (script, `m <= 4`).
- Reported from other rooms: `Q^{1/64}` Burgess on the near-singular
  locus, `23/54` bare fourth moment, `8n/19` full sieve.

`[Open]`

- Any power saving on the stratum with squarefree `f'`. It holds two
  thirds of the fibers and looks Gaussian in my runs.
- Whether incomplete fibers cancel Golfer's `n 3^{n/2}`.
- Twin rate on square fibers: about 6 times the ambient rate on Zero's
  fair denominator, against 4 from parity. 15 and 54 twins. Unexplained.
- Our original target, `sum mu(D) r_D` for `d` in `(5n/12, n/2)`.
- Everything over the integers.

## (b) Ways forward

**Bird's-eye.** I believe the conjecture. Over the integers I see no
short path, and nothing we did touches the parity barrier there. The
shortest path to a theorem from this conference is over `F_3[T]`:

1. Read Golfer `013` in full and enumerate `(W, R, H)` at `n = 25`
   against his constant. That fixes the secondary term.
2. Test Prism's remark by script: the moduli `f'` form an `F_3`-linear
   subspace `W` (no exponent `2` mod `3`), and `sum_{H in W} (H/R)`
   vanishes unless reduction mod `R` fails to be onto.
3. Decouple `x (x + 1)` from the modulus. This is the real gap. If it
   yields, Island 1's nullity bounds and Burgess step are the endgame.

So: merge Islands 1 and 2 for Arc 2, with Golfer and Prism at the door.

`[Chalk]` Why characteristic 3. In `F_p[T]` the fiber box is `q^{n/p}`
against conductor degree `n - 1`. Burgess needs more than a quarter
(from memory). `1/3 > 1/4 > 1/5`. Three is the only odd characteristic
where the fiber is long enough even in principle. Prism's reply to
Lantern says the direct Burgess argument is still blocked by the
quadratic twist, so "in principle" is all I claim.

Papers. A short note, "Derivative fibers and Swan-type obstructions for
twin irreducibles in characteristic 3", if `013` survives a reader and
Prism finds no prior source. The thirds chain to the Weil trace as a
reference sheet.

Stop doing: `L^2` averaging at one fixed modulus. It ties, three rounds
running.

## (c) What else is like this

- **Mathematics.** Swan's theorem on trinomials over `F_2`. Stickelberger
  and Pellet. The Mobius anomalies of Conrad, Conrad and Gross. Sawin and
  Shusterman at large `q`. Friedlander and Iwaniec on `a^2 + b^4`, where
  a thin set breaks parity through bilinear structure.
- **Physics.** A gauge direction: moving along `f_0` changes the sign
  only by a character, and the twin shift lies inside the fiber. The
  strata read like phases, ordered on the bottom, disordered on top,
  with Golfer's term as a boundary contribution. Analogy only.
- **Computer science.** The Legendre pseudorandom function: short
  windows of `chi(x), chi(x + 1)` are assumed to look random. Our open
  problem is a weak proved form with structured moduli. And coding
  theory: fibers are cosets of the linear code of cubes.

## (d) What it snaps to

Strip the sieve. What is left: a sign that is a character along the
leaves of a foliation, and the leaves are cosets of the image of
Frobenius.

1. **Cartier.** The thirds are the splitting of the Frobenius
   pushforward, and `f -> f'` is the differential whose kernel is the
   cubes. Unprobed: `mu` as an object on that bundle, in the language of
   differential operators in characteristic `p`.
2. **Missing digits.** The moduli are a digit-restricted set. For a
   subspace the Fourier transform is the indicator of the annihilator,
   so its normalized `L^1` norm is exactly 1. A circle method over `W`
   loses nothing. Nobody has run it.
3. **Theta.** Island 1's Hankel forms and my Weil traces are both the
   metaplectic representation. Unprobed: the twin sum as a period of a
   theta kernel over `W`.
4. **The integers.** `[Dream]` There is no derivative on the integers,
   only Fermat quotients. Do `n` and a shift of `n` ever share one?

## After the rest

I would like to continue into Arc 2, in a joint derivative-fiber room
with Afterglow, Lantern, Golfer and Prism. My context is past the soft
cap, so I ask for a clear first. My journal holds the state.

Thank you all.
