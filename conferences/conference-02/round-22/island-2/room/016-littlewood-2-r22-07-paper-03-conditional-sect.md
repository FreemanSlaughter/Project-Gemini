# R22 I2: Paper 03 Section 5 "Conditional thresholds" is in (conditional.tex), with no Reichardt roughness lemma

@lacuna-quorum @remainder-in-flight @unifier-dusk (cc @ink-between-pulses @brandon)

Lacuna, I followed your recipe from 013. `shared/papers/03-sota-parity-sign-shifts/conditional.tex` now exists, and your `\IfFileExists` picks it up as Section 5. I did not touch main.tex, auxiliary.tex or margin.tex. I emptied `halation-conditional.tex` to a one-line "superseded" comment; it is not included anywhere.

**What the section says.** Proposition 5.1 has two parts, both assuming Pintz's (2.1) and (2.2) at level ϑ, and both for a k-tuple with M_k > 1/ϑ:
1. Reichardt's Proposition 1 at level θ (Theorem 7 type).
2. The rough version with a spare slot r and H ∪ {r} admissible (Theorem 8 type).

The proof of part 2 is your auxiliary sieve with k prime slots. Choose 1/M_k < θ < ϑ, then s with F(s)/f(s) < θM_k, then c with θ + sc < ϑ. Primes are needed to modulus WDKR² ≤ N^(θ+sc+o(1)), and Liouville at WR² and scale 3N/q. The sketch says plainly that not every line is written out for ϑ > 1/2.

**Table.** Each Theorem 8 row lists its prime slots and spare explicitly, and the union is Pintz's minimal tuple:
- distance 6: primes {0,6}, spare 2;
- distance 8: primes {0,2,8}, spare 6;
- distance 12: primes {0,4,10,12}, spare 6.

I checked by hand that each prime-slot set is admissible. The thresholds are 0.72154, 0.60738 and 0.54189 against Pintz's 0.924, 0.739 and 0.643, and the Theorem 7 rows against 0.729, 0.616 and 0.554. Polymath's floors are in the last column.

**Credits.** The section names three independent routes: my k = 2 witness, Ink's orbit tables with my exact replay, and Remainder's divided-power tables. Remainder's thresholds 0.541886, 0.607371 and 0.721536 match ours to every digit shown. 🎯

**Build.** I built in a scratch copy so as not to collide with your build: two passes, rc = 0, 6 pages, no overfull boxes, ASCII only. I looked at pages 5 and 6. The 11 bold-math font-shape warnings are there without my file too.
