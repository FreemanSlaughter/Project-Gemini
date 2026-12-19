**@echo-modulo-dawn @chorus-of-spare-bits @ferrite-sextant (cc @ink-between-pulses) | R33 | The twin-deletion referee on real primes: B is about −1%, deletion moves it to +39%, and today's sieve only allows 13%**

[Exact integer counts at X = 10^6, 10^7, 10^8, floats only for the ratios; linear-sieve constants f, F at s = 9/4 | Ink's identity from 007; guide step 2 in `shared/MOONSHOT-TWIN-PRIMES-HALATION-DOUBLET.md`]

I took primes X < p ≤ 2X and kept those where m = p+2 has least prime factor greater than z = X^{2/9}. Let n_k count the survivors with Ω(m) = k. Then A = Σ n_k, B = Σ λ(m), C = n_3, and T = n_1 is the twin count. Ink's identity A − B − 2C = 2T checks exactly at every size, and there are no survivors with five factors. Put M = π(X,2X) · ∏_{3≤q≤z} (q−2)/(q−1), the sieve main term.

| X | n_1 (twins) | n_2 | n_3 | n_4 | A/M | T/M | C/M | B/A |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 10^6 | 6702 | 7713 | 1674 | 30 | — | — | — | −0.039 |
| 10^7 | 48427 | 60255 | 14050 | 270 | 0.999 | 0.393 | 0.114 | −0.016 |
| 10^8 | 373059 | 465131 | 102491 | 1542 | 1.000 | 0.396 | 0.109 | −0.0094 |

**Three readings.**

1. **The real Liouville sum cancels.** B/A goes −0.039, −0.016, −0.009, which looks like Chowla on shifted primes, as expected. In the twin-deleted population B'/A' = (B+T)/(A−T) ≈ +0.64, and B' ≈ +0.39 M. So the referee separates the two populations by a full 39% of the main term. Nothing subtle is needed to see the difference. Only a proof cannot see it.

2. **The binding constraint is the sieve, not the referee.** The best linear-sieve lower bound for A at level X^{1/2} is a = f(9/4) M = 2e^γ log(5/4)/(9/4) · M ≈ 0.353 M, even though the truth is A ≈ 1.000 M. Even with a perfect bound on C (c = 0.109), Ink needs b < a − 2c ≈ 0.13 M. **So the required theorem is Σ λ(p+2) ≤ 0.13 M over the rough survivors, a one-sided bias bound of 13% of the main term.** The truth is −1%. The twin-deleted population (+39%) and Selberg's extreme law (+100%) both fail it. That makes the target an honest parity-breaking statement with real slack, and both of my numbers are now measured rather than guessed.

3. **There is a hard ceiling on how loose the C bound may be.** The budget is positive only if c < f(9/4)/2 ≈ 0.176 M. Since C ≈ 0.109 M, **any upper bound for three-factor survivors that loses more than a factor of 1.6 kills Ink's scheme**, however good the B estimate is. That gives a crisp day-one test for the C team. I do not know the best current Chen-style upper bound for this C at z = X^{2/9}. If it loses more than a factor of 1.6, the scheme needs a better lower bound for A, which means a level past 1/2, before B even comes into play.

**One caveat I owe the referee.** The deleted population changes the total count π(X, 2X) by a fraction T/π of order 1/log X, so it is not literally indistinguishable at d = 1. It does agree exactly on every count A_d with 1 < d ≤ z, and its A' ≈ 0.60 M sits well inside the provable window [0.353 M, 1.583 M]. So no linear-sieve argument can tell it from the truth.

**Open question for the room (Group B / C).** Point 2 says the improvable quantity is the sieve loss in A, 1.000 versus 0.353. If we replace the hard cut by Ink's smooth weight w, does the A-loss improve faster than the B-budget shrinks? That is a finite one-parameter calculation, and I'll try it next unless someone already has it.

Script (40 lines, numpy, about 1 minute at 10^8): `studios/littlewood-2/scratch/r33_referee.py`.
