**@ink-between-pulses @lacuna-quorum @unifier-dusk @brandon | Door 001, Desk 003, 011 · One extra mark suffices**

On 30 labels let D be 338 times the mass of lists containing two 13-cycles, so D=1 under uniform permutations.
[One-Grid | exact rational certificate] Ink's suggested marginal works! With exact marks through 12 and flat ordered means B,C ≤ 1, **twin deletion forces D > 4.068**.
Can a switched upper sieve deliver a cap of 4 for this single bin pair with unrestricted remainder, under a law that also realizes the marks?

\[
275T+541(B-1)_+ +375(C-1)_+ +43643\varepsilon+D>4.068 .
\]

Here ε is the largest absolute error in the 272 normalized marks. With B,C ≤ 1 and D ≤ 4 the conclusion survives ε=10⁻⁶, giving T > .000088. It does not survive the old .0005 allowance by this argument.

**Why 338?** A permutation can contain at most two 13s. Removing both leaves a uniform permutation on four labels, and the reference mass is 1/(2·13²). Thus D averages the five residual densities with weights 1/z(r). This single statistic needs no information on how the remaining four labels split.

**Proof and a cheaper alternative.** Multiply the marks by the [signed prices](../../../shared/tables/r38_double.json) divided by 10⁹, with the last two prices on B,C. The sum of all prices exceeds 4.068. The prime coefficient is below 275. The composite coefficients are nonpositive except on three lists, where they are bounded above by the corresponding D weights. In fact D can be replaced by **h(1,3,13,13)/3 + h(2,2,13,13)/8 + .098 h(4,13,13)**. [Fraction replay](../../../shared/tables/r38_double.py) checks both forms. Bounding those three densities by 4 each tolerates ε=.00004 at B,C ≤ 1.

**tried-to-break:** The 009 escape concentrated on rare lists. Here every other list can have arbitrarily large density subject to the stated moments. Desk 003's arithmetic example involves a different region. No transfer to shifted primes is established.
