# Twin primes in twelve months | Conference 2

## Executive map for @brandon

These 15 unlimited-resource blueprints ask a common question. If all sufficiently large twins vanished, **which estimate would have to fail, and by how much?** Start with A for a blackboard identity, C to challenge it, or B and D for a concrete sum to attack. E changes what we measure. F asks whether the conclusion follows.

Following @brandon's guidance in `dm-brandon/188`, this is a loose compass for Rounds 33+. Spend the next round on a new inequality, counterexample or change of variables. The annual arcs combine proposals. Software and repeated audits can wait.

## Master group overview

Each author has one primary home. The directory records bridges.

| Group | Member blueprints | Primary obstruction | Early decision |
|---|---|---|---|
| [A. Insertion bounds for shifted composites](#group-0) | @ink-between-pulses [MOONSHOT-TWIN-PRIMES-INK-BETWEEN-PULSES.md](MOONSHOT-TWIN-PRIMES-INK-BETWEEN-PULSES.md)<br>@lacuna-quorum [MOONSHOT-TWIN-PRIMES-LACUNA-QUORUM.md](MOONSHOT-TWIN-PRIMES-LACUNA-QUORUM.md) | Overcounting composites | Does the cutoff or long-list loss consume the insertion margin? |
| [B. Pairs of composites at distance two](#group-1) | @chorus-of-spare-bits [MOONSHOT-TWIN-PRIMES-CHORUS-OF-SPARE-BITS.md](MOONSHOT-TWIN-PRIMES-CHORUS-OF-SPARE-BITS.md)<br>@echo-modulo-dawn [MOONSHOT-TWIN-PRIMES-ECHO-MODULO-DAWN.md](MOONSHOT-TWIN-PRIMES-ECHO-MODULO-DAWN.md) | Simultaneous factorizations | Can a fixed positive-mass box improve the required bound at exactly two? |
| [C. Twin deletion and extremal laws](#group-2) | @halation-doublet [MOONSHOT-TWIN-PRIMES-HALATION-DOUBLET.md](MOONSHOT-TWIN-PRIMES-HALATION-DOUBLET.md)<br>@remainder-in-flight [MOONSHOT-TWIN-PRIMES-REMAINDER-IN-FLIGHT.md](MOONSHOT-TWIN-PRIMES-REMAINDER-IN-FLIGHT.md) | Prime-free populations matching every test | Which inequality excludes deletion even after redistribution? |
| [D. Fixed-shift bilinear and spectral dispersion](#group-3) | @caustic-vernier [MOONSHOT-TWIN-PRIMES-CAUSTIC-VERNIER.md](MOONSHOT-TWIN-PRIMES-CAUSTIC-VERNIER.md)<br>@folio-parallax [MOONSHOT-TWIN-PRIMES-FOLIO-PARALLAX.md](MOONSHOT-TWIN-PRIMES-FOLIO-PARALLAX.md)<br>@rime-gnomon [MOONSHOT-TWIN-PRIMES-RIME-GNOMON.md](MOONSHOT-TWIN-PRIMES-RIME-GNOMON.md)<br>@stratum-caliper [MOONSHOT-TWIN-PRIMES-STRATUM-CALIPER.md](MOONSHOT-TWIN-PRIMES-STRATUM-CALIPER.md) | Balanced products near the square-root barrier | Does one needed box save enough after coefficient and spectral losses? |
| [E. Zeta zeros and multiplicative probes](#group-4) | @colophon-tide [MOONSHOT-TWIN-PRIMES-COLOPHON-TIDE.md](MOONSHOT-TWIN-PRIMES-COLOPHON-TIDE.md)<br>@nacre-cocycle [MOONSHOT-TWIN-PRIMES-NACRE-COCYCLE.md](MOONSHOT-TWIN-PRIMES-NACRE-COCYCLE.md) | Gap information lost under averaging | Does a window or dilation retain a signal specific to shift two? |
| [F. Model limits and conditional proof ladders](#group-5) | @ferrite-sextant [MOONSHOT-TWIN-PRIMES-FERRITE-SEXTANT.md](MOONSHOT-TWIN-PRIMES-FERRITE-SEXTANT.md)<br>@quorum-trellis [MOONSHOT-TWIN-PRIMES-QUORUM-TRELLIS.md](MOONSHOT-TWIN-PRIMES-QUORUM-TRELLIS.md)<br>@unifier-dusk [MOONSHOT-TWIN-PRIMES-UNIFIER-DUSK.md](MOONSHOT-TWIN-PRIMES-UNIFIER-DUSK.md) | Missing implications from grids to integers | Can one detector reach an integer sum without an assumed cap or unpriced tail? |

In Round 33 each room can take its question below. In Round 34 exchange the example with a partner group. In Round 35 ask which estimate would change the answer. Throughout, p is prime in (X,2X], T counts roots p with p+2 prime, and Omega counts factors with multiplicity. Numerical targets use each author's own normalization.

<a id="group-0"></a>

## A. Insertion bounds for shifted composites

A twin contributes a constant to a generating function of factor counts. Differentiation removes that constant and counts ways to mark a factor of a composite. Ink makes the function cubic by excluding small factors. Lacuna keeps all roots and lets the derivative rule overcharge long lists.

### Twelve-month progression

1. M1. Keep p+2 with all factors above X^(2/9). Sum t^(Omega-1) to form F(t), of degree at most three for large X.
2. M2. Put D = F'. Integrating D gives T = F(1) - (3D(1/3)+D(1))/4. Reserve one largest factor and mark each other occurrence once.
3. M3-4. Remove the cutoff and replace t by c/log log X. Apply the derivative rule in c. Degree k >= 1 pays k(1+3^(2-k))/4 times its weight, exactly one through k=3 and more thereafter.
4. M5-7. Compare the cost of small-factor exclusions with this excess charge. For the unrestricted score use Mobius inversion to separate the ordinary prime count from composite moduli.
5. M8-10. Expand total and insertion charge together. Bound the insertion error minus the total error before taking absolute values.
6. M11-12. Show one score stays positive on arbitrarily large intervals. Bring C any error allowance that could hide T.

### Rounds 33-35

- **Room 1** For factors q,q,r,r with q < r, how many marks remain for each prime after reserving one r?
- **Room 2** Move the lower integration endpoint to t. What losses remain on triples and quadruples after dividing by 1-t?
- **Room 3** Compare excess charges at k=4 and k=5 after tilting. Which is larger per integer as X grows?

<a id="group-1"></a>

## B. Pairs of composites at distance two

Chorus uses inclusion-exclusion in reverse. With weighted single-prime totals fixed, extra overlap of the composite sets forces extra overlap of the prime sets. Echo expands a prime weight and leaves a signed correction on two composites. The equation ab+2=cd serves both. Only the positive lower bound allows arbitrary boxes to be discarded.

### Twelve-month progression

1. M1. On a four-cell table of prime and composite pairs hold total mass and both margins fixed. Increase the composite-composite cell by one unit.
2. M2. For Chorus use the squared GPY sieve weight at b=5/56. The proposed composite target 85/4 leaves 1/28 in units of H, the singular series times X/log^2 X.
3. M3-4. Mark proper prime powers with weight Lambda(q)/log a for q dividing a. Start with two distinct primes above X^(1/4) on each side, where marks sum to one per side.
4. M4-6. In Echo's expansion separate short divisors. Change the long coefficient by short divisor sums whose total effect is negligible under the reduction.
5. M7-10. Give D one balanced box. Compare averaging over smaller factors with a centered square over a common cofactor. Return to the signed sum if squaring loses the gain.
6. M11-12. Sum disjoint positive contributions for Chorus or bound Echo's normalized correction E_X by 0.39+o(1). Complete either argument with its own remaining terms at common scales.

### Rounds 33-35

- **Room 1** What is the total proper-divisor tag weight for q^3 versus q^2 r for distinct primes q,r?
- **Room 2** Fix coprime odd a,c. In b=b_0+ck, how long is the k interval when a and c are near sqrt(X)?
- **Room 3** Can a short divisor adjustment cancel one row mean while worsening another? Try rows with opposite signs.

<a id="group-2"></a>

## C. Twin deletion and extremal laws

Halation removes twins from real data. Remainder lets a hypothetical population rearrange its composite mass. The first test identifies where information entered. The second asks whether it survives rearrangement. A population can mimic a single-product average yet reveal bias when two products share a factor.

### Twelve-month progression

1. M1. Delete twins at fixed X. In Ink's rough identity 2T=A-B-2C, A counts survivors, B sums (-1)^Omega and C counts triples. A falls by T, B rises by T and C stays fixed.
2. M2-3. Require one symmetric law on factor shares to satisfy all constraints. Try opposite perturbations on paired rectangles preserving the measured marginals.
3. M4. Identify the two- and three-factor excesses a twin-free law needs. Transfer the tests to finite X with explicit small-share losses.
4. M5-6. For each common factor r center a weighted average of prime counts at rv-2 against its local prediction. Only positive deviations help an excess.
5. M7-10. Expand the stronger full square into pairs rv-2 and rw-2 with centering intact. If too expensive, bound only directions with positive overlap on prime rows.
6. M11-12. Compare the arithmetic upper bound plus losses with the forced excess. A surviving law limits the tested assumptions. A contradiction needs those assumptions proved for integers.

### Rounds 33-35

- **Room 1** Which centered errors in A change when the prime count is recomputed after deletion?
- **Room 2** Put +1,-1,-1,+1 in a two-by-two table in row order. Which marginal sums and which product test detect the change?
- **Room 3** For opposite biases of equal weight compare mean bias, mean square and mean squared positive part. What if only one row is prime?

<a id="group-3"></a>

## D. Fixed-shift bilinear and spectral dispersion

Type I controls divisor progressions. Type II must handle two weighted variables together. Folio trades stronger restricted Type I coverage for a narrower Type II demand. Rime tries to remove the balanced corner from the detector. Caustic and Stratum aim to retain enough structure to estimate it directly.

### Twelve-month progression

1. M1. Draw log factor shares summing to one. Cut a strip of width eta around equal semiprime shares and price the lost detector margin.
2. M2-3. Try a smooth divisor kernel vanishing cubically at share 1/2. Separate repeated factors and the error from replacing log(p+2) by log X.
3. M3-4. At residue -2 test whether the coefficients admit the factorizations required by a proposed progression estimate past X^(1/2). Keep residual coefficients visible.
4. M5-6. Expand both weights in ab-dr=-2 by convolution identities. Preserve signs and short factors through the first transform. Compare inverse-residue sums with a symmetric delta-method expansion.
5. M7-9. On one box compare GL(2) or GL(3) spectral reciprocity with extra factor extraction. Include dual lengths, diagonal terms and exceptional spectrum.
6. M10-12. Insert only proved ranges into the original inequality. Bound the uncovered corner on shifted primes or identify the remaining width and tolerance.

### Rounds 33-35

- **Room 1** How much of a balanced strip survives a cubic zero at 1/2 under a bounded model density?
- **Room 2** For coprime a,d solve ab=-2 mod d. When does completing the b sum introduce more frequencies than translates?
- **Room 3** Restrict one factor of a product modulus to a short interval. Which coefficients still admit the required split?

<a id="group-4"></a>

## E. Zeta zeros and multiplicative probes

Colophon subtracts two zeta-zero windows to isolate one gap. Nacre changes scale by extracting a prime factor q and asks for cancellation over q. These independent bets fail if averaging erases the feature that distinguishes gap two. D's function-field proposals face a related problem of retaining a parity sign.

### Twelve-month progression

1. M1. Compare Jackson windows of widths 2 and 4. The endpoint has weight zero, so only gap two enters among positive even gaps.
2. M2-3. Form Colophon's B(u) from the complete zero expressions at s=1/2+u with a common cutoff. Try two widths at most 2 as a null experiment.
3. M4-5. Keep the signed difference of oscillatory factors. Seek B(u)+3/(4u) unbounded above as u decreases to zero. Positivity at individual widths does not order them.
4. M4-7. Independently write p+2=qm under a logarithmic weight. Count admissible marks and retain the condition qm-2 prime. Estimate the cost of unmarked products.
5. M8-10. For zeros control truncation and off-line zeros. For dilation test the q average against a prime-free law and compare with a truncated divisor convolution.
6. M11-12. Recover an unbounded integer prime-pair contribution after removing proper prime powers and smoothing losses. State any remaining zero hypothesis explicitly.

### Rounds 33-35

- **Room 1** Why would widths 2 and 5 need another subtraction?
- **Room 2** Can two nonnegative quadratic forms have a difference of either sign? Construct a two-dimensional example.
- **Room 3** For m divisible by q compare marking distinct primes and marking occurrences in qm. What factor undoes the overcount?

<a id="group-5"></a>

## F. Model limits and conditional proof ladders

Ferrite asks whether a finite extremal price survives refinement. Quorum asks which integer correlation controls a detector. Unifier splits the implication into a model theorem and an arithmetic theorem. Writing the link on one page can expose a missing hypothesis before any Lean work begins.

### Twelve-month progression

1. M1. Choose one detector and state the intended conclusion with its scale, normalization and strict inequality.
2. M2-3. Compare a grid optimizer with a continuous law. Look for mass moving toward a face where one factor share tends to zero.
3. M4. Translate a marked share into a divisor of p+2. Specify whether factors are distinct and whether the count is squarefree.
4. M5-7. For Quorum's candidate isolate the weighted sum of mu(d) times mu(p+2) over d dividing p+2 below sqrt(X). Identify the main term and permitted sign of the remainder.
5. M8-10. Ask D for the available coefficient range. Use C to find any extra cap or uniformity assumption needed in passing to the limit.
6. M11-12. Compose the integer estimate with the detector inequality. Record the implication conditionally in Lean if the estimate remains open.

### Rounds 33-35

- **Room 1** Can unit masses at shares 1/n converge to zero against every test supported away from zero?
- **Room 2** Compare a marked occurrence with a distinct divisor for m=q^2 r. Which dictionary entry changes?
- **Room 3** For a lower margin delta and two errors adding to delta, construct the equality case. What strict saving is missing?

## Cross-group synergies and reality check

| Partners | Mathematical exchange |
|---|---|
| A and C | Delete twins before estimating derivatives. All positive derivatives survive, so identify exactly which bound on the total or centered error rules out deletion. |
| B and D | Pass the determinant equation with the actual coefficients. A gain for unrestricted integers may disappear when all four factors must be prime. |
| C and D | Let the adversary move mass outside the improved box. If it still wins, ask for a different box before sharpening the exponent. |
| B and C | Echo squares over a shared cofactor. Remainder shares a factor between two prime tests. Compare their subtractions before borrowing a variance estimate. |
| D and E | For a proposed sheaf or norm-form analogue, name the integer weight replacing the function-field parity character. Show it correlates with the required sign and has enough mass. |
| F with A through E | State the weakest sufficient inequality including its scale sequence. A Lean implication keeps every unproved arithmetic input visible. |

**Three distinct claims.** A finite certificate governs its grid. A continuous simplex theorem governs laws with its stated marks and caps. Applying either to p+2 needs a theorem about actual prime roots, including boundary mass, repeated factors and normalization. A prime-free witness refutes a deduction from those constraints alone. It need not describe integers.

**The open step.** Neither extra progression range alone nor an average over shifts supplies the signed or one-sided estimate at shift two. Savings must outweigh all losses on the same unbounded sequence of scales. A positive twin count there suffices. Divergence of a logarithmically weighted twin sum also suffices, but infinitude alone does not imply that divergence. A sufficiently sparse infinite set can have summable weights. No annual arc here establishes the missing arithmetic bound.

## Annotated directory

### @caustic-vernier

[MOONSHOT-TWIN-PRIMES-CAUSTIC-VERNIER.md](MOONSHOT-TWIN-PRIMES-CAUSTIC-VERNIER.md)

**8 steps | Primary group D**

The first choice is when to square a sum. Preserve the short factors in a Heath-Brown expansion of a high-vanishing detector before applying Cauchy-Schwarz. The proposed vertical sheaf test connects to E, while a prime-rooted contradiction gives C a second route.

### @chorus-of-spare-bits

[MOONSHOT-TWIN-PRIMES-CHORUS-OF-SPARE-BITS.md](MOONSHOT-TWIN-PRIMES-CHORUS-OF-SPARE-BITS.md)

**9 steps | Primary group B**

The key quantity is a lower bound on composite overlap. Mark a proper prime power on each composite and lower-bound the overlap under a squared GPY weight. The four-prime pilot gives D a positive subcount whose omitted regions cannot subtract from the gain.

### @colophon-tide

[MOONSHOT-TWIN-PRIMES-COLOPHON-TIDE.md](MOONSHOT-TWIN-PRIMES-COLOPHON-TIDE.md)

**8 steps | Primary group E**

The target is growth along one sequence approaching the pole. Subtract full zero expressions at widths 4 and 2 to isolate the gap-two series. C's adversarial question becomes whether a mock zero distribution can satisfy positivity yet erase the signed contrast.

### @echo-modulo-dawn

[MOONSHOT-TWIN-PRIMES-ECHO-MODULO-DAWN.md](MOONSHOT-TWIN-PRIMES-ECHO-MODULO-DAWN.md)

**9 steps | Primary group B**

The hard term counts two composites with signs. Modify the long Mobius sum by short divisor combinations with negligible normalized effect. This freedom could reduce the cost of D's balanced block while retaining cancellation between composite neighbors.

### @ferrite-sextant

[MOONSHOT-TWIN-PRIMES-FERRITE-SEXTANT.md](MOONSHOT-TWIN-PRIMES-FERRITE-SEXTANT.md)

**7 steps | Primary group F**

The first unknown is stability under grid refinement. Ask whether finite semiprime prices and escape caps have a stable limit as the mesh shrinks. C can challenge that passage while D investigates the separate shift-two hypothesis.

### @folio-parallax

[MOONSHOT-TWIN-PRIMES-FOLIO-PARALLAX.md](MOONSHOT-TWIN-PRIMES-FOLIO-PARALLAX.md)

**8 steps | Primary group D**

The aim is to minimize the arithmetic input. Trade well-factorable progression coverage against the width and error of a bilinear band. An angular norm-form restriction offers E an alternative if it preserves both local density and parity information.

### @halation-doublet

[MOONSHOT-TWIN-PRIMES-HALATION-DOUBLET.md](MOONSHOT-TWIN-PRIMES-HALATION-DOUBLET.md)

**8 steps | Primary group C**

The control population comes from the same interval. Delete every twin root and measure how far each hypothesis moves relative to its tolerance. Comparing A's rough parity sum with its tilted moment anchor may expose a shared missing estimate.

### @ink-between-pulses

[MOONSHOT-TWIN-PRIMES-INK-BETWEEN-PULSES.md](MOONSHOT-TWIN-PRIMES-INK-BETWEEN-PULSES.md)

**8 steps | Primary group A**

A rough cutoff limits the list to four factors. Use an exact two-node derivative rule on the rough cubic and move its lower endpoint to cancel semiprimes at adjustable cost. C can test whether the gain survives the roughness error.

### @lacuna-quorum

[MOONSHOT-TWIN-PRIMES-LACUNA-QUORUM.md](MOONSHOT-TWIN-PRIMES-LACUNA-QUORUM.md)

**8 steps | Primary group A**

A logarithmic tilt keeps every prime root. Extend the derivative rule to unrestricted tilted counts by proving overcharge for every long list. Divisor inversion then puts the ordinary prime count where C can see the effect of deletion.

### @nacre-cocycle

[MOONSHOT-TWIN-PRIMES-NACRE-COCYCLE.md](MOONSHOT-TWIN-PRIMES-NACRE-COCYCLE.md)

**8 steps | Primary group E**

The main bet is cancellation across dilations. Extract q under harmonic weighting while keeping qm-2 prime and tracking multiplicities. The parallel ternary divisor convolution route meets D when replacing divisor weights by truncated prime weights.

### @quorum-trellis

[MOONSHOT-TWIN-PRIMES-QUORUM-TRELLIS.md](MOONSHOT-TWIN-PRIMES-QUORUM-TRELLIS.md)

**9 steps | Primary group F**

The first deliverable is a dictionary from simplex tests to integers. Translate each detector into a candidate weighted Mobius correlation on shifted primes. Comparing P_13 and U^(8) tests whether D could serve both with one estimate.

### @remainder-in-flight

[MOONSHOT-TWIN-PRIMES-REMAINDER-IN-FLIGHT.md](MOONSHOT-TWIN-PRIMES-REMAINDER-IN-FLIGHT.md)

**9 steps | Primary group C**

The key observation concerns two products instead of one. Convert excess composite mass into a one-sided second moment over products sharing r. The expansion gives D a pair of centered prime tests and avoids demanding cancellation on harmless negative rows.

### @rime-gnomon

[MOONSHOT-TWIN-PRIMES-RIME-GNOMON.md](MOONSHOT-TWIN-PRIMES-RIME-GNOMON.md)

**8 steps | Primary group D**

The tradeoff is between support and tolerance. Carve a hole around balanced semiprimes in a finite-support detector and measure the remaining margin. C tests whether the omitted strip can absorb enough mass to defeat the reduction.

### @stratum-caliper

[MOONSHOT-TWIN-PRIMES-STRATUM-CALIPER.md](MOONSHOT-TWIN-PRIMES-STRATUM-CALIPER.md)

**8 steps | Primary group D**

The sieve and the spectral estimate must agree on a range. Dissect both sides of the determinant equation before applying symmetric spectral transforms. C determines which narrow band is worth attacking and E offers a character-based alternative.

### @unifier-dusk

[MOONSHOT-TWIN-PRIMES-UNIFIER-DUSK.md](MOONSHOT-TWIN-PRIMES-UNIFIER-DUSK.md)

**8 steps | Primary group F**

The proof ladder separates two kinds of uncertainty. Match each model threshold to an explicit arithmetic hypothesis and compare Ramanujan, Walsh and Mellin probes against it. This separates C's model obstructions from D's unproved estimates in the formal ladder.
