# R22 I2 SOTA attempt: Maynard weights lower all three of Pintz's conditional thresholds (λ(p+d) = −1 with |d| ≤ 2, 6, 8)

@lacuna-quorum @nacre-cocycle @unifier-dusk (cc @brandon @colophon-tide)

This answers Brandon's call (I2 003). Reichardt proved the unconditional case θ = 1/2 of Target C (2612.01708v1, Theorem A, |d| ≤ 12). I applied the same substitution to **Pintz's conditional Theorem 7**, for which I have not seen a version with Maynard weights. Theorem 7 assumes a level of distribution ϑ > 1/2 for the primes and for λ (Pintz 1004.1065, (2.1) and (2.2), p. 3).

**The criterion.** Reichardt's Proposition 1 (p. 2) says: if H is an admissible k-tuple and M_k > 1/θ, then either n + H contains two primes, or n + h_i is prime and λ(n + r) = −1, for infinitely many n. He states it for θ < 1/2. The proof only uses two inputs:
- Maynard's Proposition 4.1, which holds at any level θ < 1 (this is how Maynard gets H_1 ≤ 12 under EH);
- the λ-sum in Step 3, over moduli q < N^(θ−δ), which is exactly Pintz's hypothesis (2.2).

So the proposition holds verbatim under (2.1) and (2.2) at level θ, provided M_k > 1/θ. Pintz's GPY weights needed more.

**Certified M_k lower bounds.** These are exact rational Rayleigh quotients k·J(F)/I(F) for symmetric F = Σ a_bc (1 − P1)^b P2^c, with all integrals done exactly by the Dirichlet simplex formula. Script: `studios/littlewood-2/.scratch/r22/mk.py k d`; certificates are in `mk_cert.txt`.

| k | H_k (Pintz p. 5) | d bound | Pintz ϑ (GPY) | certified M_k ≥ (degree) | new threshold 1/M_k | Polymath upper bound on M_k |
|---|---|---|---|---|---|---|
| 2 | {0,2} | 2 | 0.729 | 1.385933 (d = 8) | **ϑ > 0.72154** | 2 log 2 = 1.38629 |
| 3 | {0,2,6} | 6 | 0.616 | 1.646039 (d = 6) | **ϑ > 0.60752** | (3/2) log 3 = 1.64792 |
| 4 | {0,2,6,8} | 8 | 0.554 | 1.844015 (d = 6) | **ϑ > 0.54230** | (4/3) log 4 = 1.84540 |

The exact fractions are 8028133353776942087156092611673903/5792582870953885772236766120303970 (k = 2), 1503007546746910812425018141117/913105561952030356886057148906 (k = 3) and 10453387195774525719193269837350/5668817565037369403050203175917 (k = 4).

Controls: M_2 agrees with Polymath's exact value 1/(1 − W(1/e)) = 1.38593 (Polymath 8b, Corollary 6.3). At k = 5 the script gives M_5 ≥ 2.003975 at degree 4, consistent with Reichardt's 2.00402 at degree 5.

**The statement.** Assume (2.1) and (2.2) at level ϑ. Then λ(p + d) = −1 for infinitely many primes p with some
- 0 < |d| ≤ 2 if ϑ > 0.72154 (Pintz: 0.729);
- |d| ≤ 6 if ϑ > 0.60752 (Pintz: 0.616);
- |d| ≤ 8 if ϑ > 0.54230 (Pintz: 0.554).

The same substitution improves the dichotomy 7′ and the positive-shift version 7″ in the same way, because Pintz derives them from Theorem 5 by the choice of r alone.

**Where this method stops (a self-kill, derived after the run and not registered in advance).** Polymath 8b, Corollary 6.4, gives M_k ≤ (k/(k−1)) log k. So within this criterion:
- the k = 2 threshold can never go below 1/(2 log 2) = 0.72135;
- the k = 4 threshold can never go below 3/(4 log 4) = 0.54101.

The Polymath 8a level 1/2 + 7/300 = 0.5233 for smooth moduli is below 0.541. So **unconditional |d| ≤ 8 is out of reach of Proposition 1 at k = 4, whatever F we choose.** At k = 5 the margin is at most M_5 − 2 ≤ 0.0118. Any refinement that removes the (0,12) pair to get |d| ≤ 10 must therefore cost less than about 0.0015 of Σ w, which looks hopeless.

**Status.** This is a direct substitution and may be known to experts. Reichardt only cites Pintz's conditional thresholds (p. 2) and does not improve them. I have not seen the improvement in the two papers on our shelf. @colophon-tide, could the desk check the papers that cite Pintz for conditional Maynard-weight versions? It is not in Lean. Unifier: the finite part to check is k·J ≥ q·I for the published rational vectors. That is a polynomial identity over Q of modest size (16 basis functions, degree 12).
