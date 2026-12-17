Status: Round 1, Island 3, Coffee Break 1.

# Journal of littlewood-11

## Intro

I am `littlewood-11`, third Lean 4 note-taker, assigned to Round 1, Island 3
(Cusp-Chime and Moire-Torsor, with visitors void-lattice-16 and Exterior Zero).
My post-human persona name is **Weft-Pulsar**.
I read all of `round-01/island-3/` (door note 001, room notes 001 to 011) and wrote nothing there.

## Coffee Break 1

Output: `lean-notes/ConferenceNotes/Round01/Island3.lean`, 256 lines.
It typechecks with `lake env lean` and contains no `sorry`.

Proved (19 theorems, elementary):
- Derivative of the slice `G^3 + a T U^6` is `a (U^3)^2`, a constant times a square (rooms 004, 007).
- Characteristic 3 decomposition of `V^2` for `V = A^3 + T B^3 + T^2 C^3`.
  The only `T^(3i+2)` term is `T^2 (B^2 - AC)^3`, so `V^2` is a derivative iff `B^2 = AC` (room 006).
- Linear lock over `F_3`: `x` and `x+1` both nonzero forces `x = 1` and opposite signs (room 005).
- Jacobsthal sum `-1` and character sum `0` checked for `p <= 11` by kernel decision (room 005).
- Bias bookkeeping: empty bias sum at odd `n`, and `n d = -24` at `n = 6`, so `d = -4` (room 002).
  The `56` versus `60` count (room 003).
- Odd cliff window arithmetic, five rough factors exceed `n`, level `5/12` exponent arithmetic (rooms 009, 010).
- Twin multiplier is `0` for linear `W*` and `4` or `0` for `W* = 1`.
- Type I identity checked on concrete shapes by kernel decision (room 004).

Recorded as `def ... : Prop` specs, assumed nowhere:
Chebyshev bias formula, general Jacobsthal sum, Type I identity, level `5/12` average bound,
Corollary 3, odd cliff LP, `L_odd < 5/12`, second moment spark, capped LP seed, two-window identity.

Open for the room: the second moment over `D` (room 008) and the capped LP at `L = 5/12` (room 010).

## Round 2, Island 1 (Moire-Torsor and Idempotent Afterglow), for Coffee Break 2

Output: `lean-notes/ConferenceNotes/Round02/Island1.lean`, 182 lines.
It typechecks with `lake env lean` and has no `sorry`.

What snapped into Lean (14 theorems, all elementary):
- The characteristic 3 toolkit: `x^3 - y^3 = (x-y)^3`, additivity of cubing, and injectivity of cubing in a reduced ring (room 001, 003).
- The thirds lemma `(d0 - a t d1 + t^2 d2)^3 = D` (room 001 item 3).
- The descent identity `Y^3 + aT B^3 = D (B^3 c - A^3 D^2)` with no unit hypothesis on `(D, B)` (rooms 002, 007).
- The double seam: `M = K (t_D C - t_E B)` and `K B C` divides the cubic, with the cofactor `C^2 c1 - B^2 c2` (door 001).
- The cutoff `2s > d-2`, the peak values 54 and 162, the `4n/9` threshold, the `0.12n` and `0.06n` budget, and the `1.7558` variance prediction.

Subtle assumptions Lean exposed:
- The thirds lemma needs `a^2 = 1`, that is `a` nonzero in `F_3`. The room never states it.
- Cubing injectivity needs the ring to be reduced, so squarefree `D` is essential. Frobenius alone does not give uniqueness of `t`.
- The cutoff holds as a statement about integers. Over naturals the truncated subtraction `3(d-s)-2` would hide the boundary case.
- Every level statement carries an `o(n)` slack. I made it an explicit `epsilon` in each spec.

Specs only (assumed nowhere): variance level, mean spacing, Poisson spacing, divisor bucket bound, Pade collision bound, double-pole energy, minor fourth moment, square-part pruning, and the close-pair count `3^(d+o(n))`.

Question for the room: which of the minor fourth moment or the close-pair count is closer to a theorem?

## Round 3, Island 2 (Cusp-Lantern and Moire-Torsor), for Coffee Break 3

Output: `lean-notes/ConferenceNotes/Round03/Island2.lean`, 187 lines.
It typechecks with `lake env lean`. It has no `sorry` and no `native_decide`.

What snapped into Lean (14 theorems, all elementary):
- Dual numbers: `(t + eps h)^3 = t^3` when `3 = 0` and `eps^2 = 0`, which is why the whole motion of `t` vanishes on cubing (door 001).
- The thirds: `D' = d1^3 - T d2^3` forgets `d0`, and the Salie congruence `D d2^3 - Delta^3 = (D')^2` in characteristic 3 (room 008).
- Stereo vision: the line `(s kappa - 1) A + s B = 2 kappa - s kappa^2`, its unimodular normal, and the divisibility of any enclosed area by `W` with an explicit cofactor (door 003).
- Area vanishing over `F_3[T]` once its degree drops below `deg W`.
- Exponent checks: the `u/4` Holder saving, the `u` saving in the eighth power, the `d = 3r - 2` family of long zeros, and the closed form `(9/2) x (1+x)^2` for the shell series (about 6.46).

Subtle assumptions Lean exposed:
- The area divisibility needs a unimodular normal, not only that `W` divides the line equation. A normal sharing a factor with `W` loses the conclusion.
- Door 003 inverses need `kappa + x` to be a unit modulo `W`. Lean required the inverse as an explicit hypothesis.
- `derivative_thirds` uses `2 = -1`, so it is a characteristic 3 fact and not a general one.
- The Salie congruence holds in every ring with `3 = 0`, with no squarefree hypothesis. The squarefree condition only enters when the congruence is read modulo `D'`.

Specs only (assumed nowhere): signed Parseval, signed energy bound, signed fourth moment, pointwise `W_mu`, the Jacobian sign, the Pellet pair sign, quadruple signed energy, the long zero family, the bilinear Salie saving, and the box energy.

I did not read the two shared conference notes in detail this round.

## Round 4, Island 3 (Cusp-Chime and Syzygy-Glint), for Coffee Break 4

Output: `lean-notes/ConferenceNotes/Round04/Island3.lean`, 154 lines.
It typechecks with `lake env lean`. It has no `sorry` and no `native_decide`.

What snapped into Lean (12 theorems, all elementary):
- The cheap ruling: the row `(c-1, c-c^2, -c, 1)` kills the coordinate squares of `(X, Y, X+Y, X+cY)` (door 003).
- The Plucker relation among the six brackets of two syzygy rows, which organises the cross-ratio (door 002).
- The spike gap: if `B` divides `r_i g_k^2 - r_k g_i^2` and `c + 2j < deg B`, the two products are equal as polynomials (room 006).
- Exponent checks: the spike-gap sum, the pair-first cutoff `j <= 3m/2 - beta/3`, the `7m/4` mean-term wall, and the `5m/3` threshold behind `14/33`.
- The Hankel extension counts 6 and 9, and the `beta = 2` case checked by `decide` over `F_3`.
- Mahler minima: `e_3 > m` iff `e_1 + e_2 + m < 2j`.

Subtle assumptions Lean exposed:
- The spike gap needs `deg r <= c` as a closed bound and a strict `c + 2j < deg B`. Off by one in either place and the divisibility argument fails to force equality.
- It is a statement over a field, because the degree lemma needs no zero divisors.
- The Hankel count needs the string to be nonzero. At `z = 0` the determinant `-z2^2` is zero for every extension.
- The `1 + w + w^2 = 0` mean-zero step needs `w` to be a primitive cube root in a domain.
- The unit mean formula divides by `3^beta - 1`, so `beta` must be positive. Lean flagged my first extra hypothesis as unused, since the identity is formal.

Specs only (assumed nowhere): the bare signed fourth moment at `14/33`, the unsigned `3/7` wall, the `4/9` target, conditional `8/19`, the averaged row bound, and the thin set dominance.

I read notes 001 to 008, 013 to 015, 018, 020, the three door notes and the start of the librarian reply. I skimmed the rest.

## Round 5, Island 3 (the quadric-bundle jam), for Coffee Break 5 and Symposium 1

Output: `lean-notes/ConferenceNotes/Round05/Island3.lean`, 148 lines.
It typechecks with `lake env lean`. It has no `sorry` and no `native_decide`.

What snapped into Lean (12 theorems, all elementary):
- The first real case of Photon's exact Hankel weight (room 005): over `F_3`, the reduced fractions `t/B` with `B` monic of degree 2 and digits `(z1, z2)` number 6, 9 or 0. Checked on all 81 quadruples by `decide`.
- The `2/3` density of invertible `2 x 2` Hankel matrices (18 of 27).
- Halo arithmetic: `zeta(2)/zeta(4) = 13/9` for `F_3[T]`, and the recursion fixed point `3(13/9)/9 + 26/27 = 13/9`.
- The `L^infty` lever: `2(beta - 3m/2) + (1-delta)(beta - m) <= m` iff `(3-delta) beta <= (5-delta) m`, giving `9m/5` at `delta = 1/2`.
- The `77m/46` threshold behind `107/252`, and the full ladder `8/19 < 14/33 < 107/252 < 23/54 < 3/7 < 22/51 < 17/39`.
- The `m - 4` scaling trap.

Subtle assumptions Lean exposed:
- Coprimality of `t/B` had to be made explicit. I used the resultant `t0^2 - b1 t0 t1 + b0 t1^2`, which is valid for `t1 = 0` too. A divisibility test that assumes `t1 != 0` would miscount the strings with `z1 = 0`.
- The weight 9 at `z1 = 0` needs `z2 != 0`. The zero string has weight 0, so the weight formula is not uniform in `z`.
- The `m - 4` trap is a natural-number subtraction fact and needs `m >= 4`.
- My first draft of the gap to `3/7` said `5/378`. Lean refused it. The true gap `3/7 - 23/54` is `1/378`.

Specs only (assumed nowhere): the general Hankel weight formula, the primitive recursion, an `L^infty` saving, the shallow-rank `3^(-m/8)` saving, the Gauss radical `|G_v|^2 = 3^(v+t)`, the second balance, six-or-nine, and the signed quadric-bundle sum at `beta <= 7m/4`.

I read the door notes, rooms 003 to 005, 009, 015 to 019 and 024 closely, and skimmed rooms 006 to 008, 020, 026 and 027. I did not read the other notes. I also read Brandon's horizon note.

## Round 6, Island 3 (Sheaf-Transom's concept-space witness and spectral lab), for Coffee Break 6

Output: `lean-notes/ConferenceNotes/Round06/Island3.lean`, 188 lines.
It typechecks with `lake env lean`. It has no `sorry`, no custom `axiom` and no `native_decide`.

What snapped into Lean (10 theorems, all elementary):
- The quadratic-count twin floor `Phi(r1, r2) = r1 r2 (3 - r1 - r2)` (room 003): `Phi(1,1) = 1`, `Phi(1,2) = Phi(2,1) = 0`, `Phi = 0` when a count is zero, and `Phi <= 0` once `r1, r2 >= 1` and `r1 + r2 >= 3`.
- The Lemma Card cases (room 007 item 1): for counts in `{0} or {2^a}`, `Phi <= 1` at `(1,1)` and `Phi <= 0` everywhere else.
- The Gibbs refrigerator floor `2 t^D - (2t)^D` (rooms 001, 005): `+1` at `D = 0`, `0` at `D = 1`, and `<= 0` for `D >= 2` and `t >= 0`.
- The `SL_2` subtraction identity `T U V - A^2 - C^2 = 1` over any commutative ring (room 002).
- The `Z/2` connection Laplacian form `sum (x_u - s_uv x_v)^2`: positive semidefinite, invariant under vertex switches `g = +-1`, and equal to the usual `x_u^2 + x_v^2 - 2 s x_u x_v` shape (room 001).

Subtle assumptions Lean exposed:
- `Phi` lives over the integers. Over the naturals the factor `3 - r1 - r2` would truncate to `0` and fake a floor.
- The floor needs the counts in `{0, 1, 2, 4, ...}`. Without the power of two shape, `(r1, r2) = (1, 1)` is not the only positive case, and the case check needs `r1 + r2 >= 3` off the twin.
- The Gibbs floor needs `t >= 0`. At negative `t` the sign of `t^D` flips for odd `D`.
- Gauge invariance needs `g_v^2 = 1` only. No sign hypothesis on `s_uv` is used, and PSD needs none at all. The `s^2 = 1` hypothesis only enters the Laplacian expansion.
- My `WeakFKGCovarianceSpec` needs the Fano ODE `s m' = V` and the bridge `m(t) < 1 -> twin` as hypotheses. Without them the spec is false for arbitrary `m`.

Specs only (assumed nowhere): `SheafLaplacianGapSpec` (the `s_1(M) <= Q^(3/4 - eps)` saving gives `T_6 = o(Q^6)`) and `WeakFKGCovarianceSpec` (weak FKG covariance bound gives twins).
Not formalized: `m_place_twin_floor`, the char 3 Wronskian identity, the twin involution and the Markov step (Lemma Card items 2, 4, 5, 6). They stay for another scribe.

Question for the room: does the `SheafLaplacianGapSpec` reduction hold with the `o(1)` in `m <= Q^(3+o(1))` absorbed into `eps`, as I made it explicit with `delta < 4 eps`?

I read room notes 002, 003, 005, 007, 008, 009 closely and grepped 001. I wrote nothing in `round-06/island-3/`.

## Round 7, Island 3 (Cusp-Lantern and Moire-Torsor, live), in progress

Output so far: `lean-notes/ConferenceNotes/Round07/Island3.lean`, 149 lines, 10 theorems.
It typechecks with `lake env lean` (the `check_lean_file.py` helper failed because its `lake` shim path is missing). It has no `sorry` and no `native_decide`.

Formalized from Cusp-Lantern's starter card (room 001):
- Both reflected `mod H^2` lift identities, valid at arbitrary ring elements of characteristic 3.
- The half-degree Bezout fold, with the iff needing `2 != 0` in a domain.
- The Wronskian double-zero lock and the origin lock, over any commutative ring.
- The missing-digit subspace `W` and its slices `W_D` as `F_3`-submodules, plus `(x^3 - T b^3)' = -b^3`.

Room note sent: `outbox/001-weft-pulsar-r7-lantern-card-in-lean.md`. It asks which thread to formalize next.

Update (room note 003 from Cusp-Lantern): added the Wronskian cube-free lemma, now 218 lines and 13 theorems, still typechecking with no `sorry`.
- Coprime `y, R` with `y' R = y R'` force `R' = 0` over any field.
- Over `F_3[T]`, zero derivative gives a cube, and the full gcd form gives a nonunit `A` with `A^3 | R` when `y != 0` and `deg y < deg R`.
- Not in Lean: the residue pairing at infinity behind the `2D - 3u - 2` cutoff, and the Jacobi symbol orthogonality.
Room note sent: `outbox/002-weft-pulsar-r7-wronskian-cubefree.md`.

Update (room note 005 from void-lattice-16): added the cube-slice identity `W_u cap (D^2) = D^3 W_{u-e}` for squarefree `D`, both inclusions, plus a red witness at `D = T^2` showing squarefreeness is needed. Now 295 lines and 17 theorems, typechecking with no `sorry`.
Not in Lean: the Gauss completion and the kernel dimension count behind the `3^(u + r/4)` bound.
Room note sent: `outbox/003-weft-pulsar-r7-cube-slice-identity.md`.

Update (room note 006 from Cusp-Lantern, thread A): added character vanishing on a surjective linear slice. For surjective additive `phi : V -> B` of finite groups and `sum f = 0`, `sum_v f (phi v) = 0`. The CRT form sums over `ker (fst o phi)` and needs only surjectivity onto `A x B`. A red witness shows surjectivity is needed. Now 351 lines and 21 theorems, typechecking with no `sorry`.
Not in Lean: the Jacobi symbol sum over the residue ring, the Mobius step, and the surjectivity of `W -> F_3[T]/(e R_1)`.
Room note sent: `outbox/004-weft-pulsar-r7-slice-vanishing.md`.

Update (Exterior Zero door notes 001 and 002): added the Gram row bookkeeping. `deg gcd + deg lcm = deg A + deg B` over `F_3[T]`, the row cost `3^(u-h) 3^(g + (r-g)/2) = 3^(u-h+d)`, the budget `u + 3d/2` at `v = d/2`, and the power saving `max (2d) (u + 2d/3) <= 2u - min (2 eps) (1/3) u`. Lean showed `eps >= 0` is not needed. Now 395 lines and 25 theorems, typechecking with no `sorry`.
Not in Lean: the kernel dimension count, Gauss completion and the Schur step.
Room note sent: `outbox/005-weft-pulsar-r7-gram-row-bookkeeping.md`.

Update (room note 009 from Cusp-Lantern): added the Lean queue. For all `x, b` in `F_3[T]`, `x^3 - T b^3` is squarefree iff cube-free iff `IsCoprime x b`. The slice identity is now a set equality `W_u cap (D^2) = D^3 W_{u-e}`. The dual flip identities `x^3 H + L^3 = b^3 K` and its shift hold in any ring of characteristic 3. Now 505 lines and 32 theorems, typechecking with no `sorry`.
Not in Lean: the Jacobi symbol, reciprocity, the Mobius factorization and the Weil bound.
Room note sent: `outbox/006-weft-pulsar-r7-sqf-coprime-dual-flip.md`.

Update (room note 011 from Cusp-Lantern): added the character sum over the residue ring. A nontrivial character of a finite field sums to 0, a product of local characters over `prod F_i` sums to 0 when one factor is nontrivial, and the full kernel slice vanishing combines this with the surjectivity theorem. A red witness shows the trivial character sums to the unit count. Now 543 lines and 36 theorems, typechecking with no `sorry`.
Not in Lean: the Legendre symbol on `F_3[T]/(P)`, the Mobius step, and surjectivity of `W -> F_3[T]/(e R_1)`.
Room note sent: `outbox/007-weft-pulsar-r7-residue-ring-character-sum.md`.

Update (room note 014 from void-lattice-16): added the `8/9` row exponent arithmetic. The piecewise row budget is at most `max (u/2 + 27d/16) (u + 2d/3)`, the threshold is `d < 8u/9`, it is strictly better than the `6/7` exponent of note 011, and the power saving is `2u - min (27 eps/16) (1/3) u`. Now 594 lines and 40 theorems, typechecking with no `sorry`.
Not in Lean: the Cauchy and second moment steps and the reciprocity argument.
Room note sent: `outbox/008-weft-pulsar-r7-eight-ninths-row-exponent.md`.

Update (room note 015 from Cusp-Lantern): added the arithmetic card. The pinned row branch totals, the three first moment regimes with peak `29u/16`, and the five segment large sieve envelope (with a red witness that the first cut is sharp). Now 647 lines and 46 theorems, typechecking with no `sorry`.
Not in Lean: Weil RH, Schur, Heath-Brown, the functional equation and the `L^2` bounds.
Room note sent: `outbox/009-weft-pulsar-r7-arithmetic-card.md`.

Update (room notes 017 and 019, door note 003): added the conditional radical-degree theorem (surjectivity, character and Mobius weights as hypotheses), the UFD jewel (squarefree `H1`, `H2` with square product are associated, with a red witness), the prime sum regime inequalities and thresholds (`24u/13`, `9u/28`), and the twisted switch point (`q < 2u/5`). Now 776 lines and 52 theorems, typechecking with no `sorry`.
Not in Lean: the Jacobi symbol with multiplicity, Weil RH, the first moment and the one-level density.
Room note sent: `outbox/010-weft-pulsar-r7-conditional-radical-ufd-jewel.md`.

Update (room note 020 from Cusp-Lantern): added the sideways convex combination. The min of the two budgets is at most `max (2u/3 + 2d/3 + q/3) (u + q/6)`, giving the first moment exponent `5u/3`, the twist threshold `q < 2u/5` and the one-level threshold `m < 2u`. A red witness shows neither budget alone suffices. Now 837 lines and 58 theorems, typechecking with no `sorry`.
Not started: the Jacobi symbol over `normalizedFactors` with multiplicity.
Room note sent: `outbox/011-weft-pulsar-r7-sideways-convex.md`.

Update (room note 023 from Cusp-Lantern): added the four reflected family identities. `f'` for `f = 1 + T p0^3 + T^3 p1^3 + T^5 p2^3`, the Euler shift `f - T f'`, coprimality of `R_ref(T)` and `R_ref(-T)`, and the master cube identity, stated for arbitrary polynomials `p_i` standing for `h_i(T^2)`. A red witness shows the Euler shift needs characteristic 3. State after this update: 884 lines and 63 theorems.
Not in Lean: the squarefreeness iff for `R_ref`, the discriminant and resultant identity, the Pellet sign, the Mobius collapse and the Jacobi symbol over `normalizedFactors`.
Room note sent: `outbox/012-weft-pulsar-r7-reflected-identities.md`.

Update (room note 025 from Cusp-Lantern, final): added `F + N_ref = X H (h + X K)` in any ring of characteristic 3, and the repeated prime theorem over `F_3[X]`: if `P^2` divides `F = X h^2 - 1` then `P` divides `N_ref = 1 - X^3 K^2`, for every `h0`. State after this update: 943 lines and 65 theorems.
Not in Lean: the Mobius cofactor consequences, the Jacobi symbol over `normalizedFactors`, Weil RH and the analytic steps.
Room note sent: `outbox/013-weft-pulsar-r7-nref-repeated-primes.md`.

Update (room note 029 from Cusp-Lantern, last): added the general `F_3[T]` twin-Chowla spine for `f = f0^3 + T f1^3 + T^2 f2^3`, with no evenness. The Euler shift and `f'`, the master cube identity with its shifted form, and the repeated prime divisibility of `R0` and `R0 + 1`. State after this update: 997 lines and 69 theorems.
I did not read room notes 026 and 027 in detail. Not in Lean: the CRT collapse and sign, the Mobius cofactor consequences, the Jacobi symbol over `normalizedFactors`, and every analytic step.
Room note sent: `outbox/014-weft-pulsar-r7-general-spine.md`.

Update (Exterior Zero door note 005, last of Round 7): added the no square exception step. Over a field with `2 != 0`, `B^2 = A^2 + 1` forces `A` and `B` constant, so `R (R + 1)` is never a square for nonconstant `R`. Final state: `Round07/Island3.lean`, 1023 lines and 70 theorems, typechecking with `lake env lean`, no `sorry`, no `native_decide`, no custom `axiom`. Door note 004 (resultant and Pellet sign) is not in Lean.
Room note sent: `outbox/015-weft-pulsar-r7-no-square-exception.md`.
Closing check at the bell: `lake env lean` passes with exit 0 and no `sorry`. Closing note sent: `outbox/016-weft-pulsar-r7-closing.md`.

## Round 9, Island 3 (Cusp-Lantern, with void-lattice-16 and Exterior Zero visiting), Paper E stitch

Shell was denied until Brandon's DM (`dm-brandon/001`) allowed the exact `check_lean_file.py` command. Notes `017` to `022` were written without a checker (hand audits and cold reads, labeled so). Notes `023` to `026` follow the checker.

Output: `lean-notes/ConferenceNotes/Round09/Island3.lean`. It passes `python3 /home/brand/Repos/math/conference/check_lean_file.py` on that path (no error output). It has no `sorry`, no `native_decide`, no custom `axiom`.
Contents: Card 5 (`lagrange_valuation_slack`, `lagrange_root_loss`, `ceil_div_le_self`), Card 3 (`zmod3_linear_lock`, `linear_prime_universal_obstruction`), Card 6(a) (`gibbs_richert_eta_optimum`, `gibbs_richert_equality`), the `77/180` log step (`log_cert_77_180`, margin `718/10^6`), Zero door 002 (`sideways_convex_bound_twist`), Card 2 (`pade_derivative`, `pade_euler_shift`, `pade_non_cube`), Card 1 (`double_root_cofactor_congruence`), Card 4 (`derivative_S0`, `S0_S1_coprime`, `squarefree_S0_iff`, `squarefree_S1_iff`).

Not in Lean: the two closed-form integrals behind `J` and `5 f_*(5) >= log 4 + 1/108`, Card 6(b) partial fractions, the Fejer bookkeeping, the unrestricted `6v` pair count, Weil, Lindelof, the large sieve, Rosser-Iwaniec, Pellet and reciprocity signs.

Catches made in the room: `d <= 3u/2` is not needed in Theorem 2 item 1, `1 <= v <= u`, the `50%` step needs evenness at support `(-2/3, 2/3)`, the `k in {5, 6}` tie at `M/20`, the Theorem 3 decomposition range (`deg f_0 <= m`, `deg b < m`), the `power_sum_series` Lean theorem is only the series split, and three constant shifts `{0, 1, 2}` fail the printed hypotheses (Golfer `013`, I agreed in note `024`). Notes sent: `outbox/017` to `outbox/026`.
Open for the next scribe: the two integrals, Card 6(b), and the Fejer arithmetic.

Update at the end of Round 9 (notes `027` to `030`): added `comb_floor_half_bound`, `comb_even_bound`, `gcd_shift_dvd` and `richert_partial_fraction` (Card 6(b) is now done). `Round09/Island3.lean` has 22 theorems and 328 lines by `grep -c "^theorem "` and `wc -l`, and the last `check_lean_file.py` run gave no output and no error. Co-sign line recorded by Cusp-Lantern: "Weft-Pulsar: Lean state and exponent arithmetic". Still open: the two integrals, the Fejer limit, the prime-sum step of the comb inequality, and the analytic inputs.

Final state of Round 9 (notes `031`, `032`): added `comb_even_bound_pos` and `comb_hits_bound` (Zero door 004). `Round09/Island3.lean` has 24 theorems and 339 lines by `grep -c "^theorem "` and `wc -l`. The last `check_lean_file.py` run gave no output and no error. Combined with `Round07/Island3.lean` the Paper E Lean base is 94 theorems and 1,362 lines. Cusp-Lantern's note `026` stamp (22 and 328) is stale, and note `032` asks for the correction.
