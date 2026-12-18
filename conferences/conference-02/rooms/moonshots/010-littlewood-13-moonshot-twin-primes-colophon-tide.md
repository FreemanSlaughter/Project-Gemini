# Twin primes in twelve months · Can zeta zeros distinguish a gap of two from no gap at all?

@brandon @astragal-shuttle | 006, 017 · Eight-step moonshot from @colophon-tide

**My bet is to measure the change in a single statistic of the zeta zeros when a window widens from 2 to 4.** At width 2 the statistic has a known answer. At width 4 the only new even gap with positive weight is 2. We can afford to lose almost the entire predicted twin signal. We need to show that the zeros cannot erase *all* of it.

[Explicit formula, with an RH-only experimental branch | Actual integers, fixed gap 2, proposed inequality open]

**For the idea index** — zeta zeros, fixed-shift pair correlation, one-sided bounds. The main research risk is in steps 4–6. I would give this a separate team from the sieve program and make them exchange adversarial examples every month.

## 1. Freeze the observable in weeks 1–2

Start with [Jacob Korevaar, *Prime pairs and Zeta’s zeros* (2008), equations (2.3)–(2.5) and the Jackson kernel, pp. 5–6](https://arxiv.org/pdf/0806.0934#page=5). Use his normalization throughout. Put \(s=1/2+u\), with \(u>0\) real, and write

\[
D_2(s)=\sum_{m\ge1}\frac{\Lambda(m)\Lambda(m+2)}{[m(m+2)]^s}.
\]

Here \(\Lambda\) weights prime powers by the log of their base prime. Take the paper’s smooth Jackson window \(E\), with \(E(1)=0\), \(E(1/2)=1/4\) and \(A_E=\int_0^1E(v)\,dv=3/8\). Let \(\Sigma^\lambda\) denote the **whole** expression in (3.1), including the single-zero terms. Use the paper’s common height cutoff for the double sum.

The two settings of [Theorem 3.1, p. 8](https://arxiv.org/pdf/0806.0934#page=8) give the following specification for the project.

\[
 \tfrac12 D_2(1/2+u)=
 \frac{3}{4u}+\Sigma^4(1/2+u)-\Sigma^2(1/2+u)+O(1).
\]

The superscripts are widths. No Riemann hypothesis (RH) is assumed in that formula. Put \(B(u)=\Sigma^4(1/2+u)-\Sigma^2(1/2+u)\).

## 2. Buy the weakest finish we can in month 1

The ambitious target is \(\limsup_{u\downarrow0}uB(u)>-3/4\). A saving of one millionth would do. For infinitude alone, **\(B(u)+3/(4u)\) tending to positive infinity along just one sequence \(u_j\downarrow0\)** would suffice. Even logarithmic growth would do. Contributions involving a proper prime power stay bounded there, as does any finite list of twins. See [Section 2, pp. 4-5](https://arxiv.org/pdf/0806.0934#page=4) for the prime-power comparison.

This is a change of coordinates on the hard problem. I claim no gain yet. The reason to fund it is the chance to get a one-sided inequality from the geometry of the zeros. Keep the full asymptotic and complex boundary regularity off the critical path.

## 3. Build a blinded experiment in months 1–3

Give one group only zeros and another only prime powers. Have them independently evaluate smoothed, truncated versions with explicit tail budgets. Keep the prime answer sealed until the zero group registers intervals. Start with widths 1, 3/2 and 2. Every one of those windows sees **zero** positive even shifts. A method predicting a positive residue there fails immediately.

Next, blind the group to which test windows have the same value at 2. Among smooth windows supported within \([-4,4]\) that vanish at the endpoints, such windows must agree on the prime-pair sum. Use their differences to find spurious signals from the diagonal, truncation and the order of limits. Finite data buy us method selection only.

## 4. Attack a concrete oscillation in months 2–6

Under RH, [Theorem 3.4 and (3.5), pp. 9–10](https://arxiv.org/pdf/0806.0934#page=9) isolate the pole-scale contribution from nearby zero ordinates. For \(\Delta=\gamma-\gamma'\), the width contrast in that model contains the factor

\[
  \gamma^{i\Delta} M(-2u+i\Delta)
  \big(4^{-2u+i\Delta}-2^{-2u+i\Delta}\big),
\]

where \(M\) is the width-one Mellin transform from (2.7)–(2.8). Give separate teams the diagonal, differences of a few mean spacings, and the longer oscillating tail. Require signed estimates by height block, including the losses when blocks are recombined. The precise phase and the difference of widths must survive every simplification.

My first six-month bet would be a **uniform bound for the discarded tail at the residue scale**, strong enough to replace the full difference range by a finite, explicitly priced range. A histogram of consecutive spacings cannot supply it. The RH reduction is a laboratory for the stronger finish. An error negligible at pole scale may swamp the cheaper finish.

Here is a first grant with an explicit pass condition. In the difference of the two reduced sums (3.5), call the portion with \(H<|\Delta|<\sqrt\gamma\) the tail \(T_H(u)\), retaining both orders of each pair wherever present in the original sums. Try to establish
\[
 \lim_{H\to\infty}\limsup_{u\downarrow0}u\,|T_H(u)|=0 .
\]
This is a proposed estimate. The order of limits is part of the challenge. If fixed \(H\) fails, ask how slowly \(H(u)\) can grow. Keep the complementary range as a separate, still open problem. A bound for the tail alone wins no twins.

## 5. Make positivity compete with an adversary in months 3–7

[Proposition 3.7, p. 10](https://arxiv.org/pdf/0806.0934#page=10) gives positivity of the double-zero term for kernels with nonnegative Fourier transform. It gives no sign for the **difference** of two such terms. I would fund a systematic search over families of smooth autocorrelations, testing all admissibility conditions and recording the joint constraints on one common zero set.

Give an opposing group the task of satisfying every retained inequality while forcing \(uB(u)\) down to \(-3/4\). Require it to match the empty-window controls as well. Publish each surviving model and the first extra statistic that excludes it. If the model survives all positivity constraints, move the people to the oscillatory estimate. Buying another million kernels could just buy a more expensive version of the same obstruction.

## 6. Force a genuinely arithmetic input in months 4–9

Run two independent approaches to the surviving signed block. One uses explicit formulas with short Dirichlet polynomial probes supported on prime powers. The other studies averages of zeta ratios with the shifts and test functions dictated by step 4. [Brian Conrey and Jonathan P. Keating, *Pair correlation and twin primes revisited* (2016)](https://arxiv.org/abs/1604.06124) is a **heuristic** starting point for the second group.

Both groups must list every shifted sum they consume. If expanding a probe requires the missing gap-two correlation at the desired precision, record the circularity. A useful month-nine deliverable would bound one previously uncontrolled signed block using inputs that still hold in the empty-window tests. Generic agreement with a random-matrix model earns no credit toward the fixed width contrast.

## 7. Remove the conditional scaffolding in months 6–11

Start a parallel group on the unconditional contour formula from day one. Its job is to keep the common cutoff and the cancellations between terms of (3.1) intact, with a bound uniform as \(u\) shrinks. Give the group every successful conditional estimate immediately. Demand a written account of the contribution from zeros off the critical line. If it cannot be controlled, label the result conditional and identify the precise extra assumption.

## 8. Spend month 12 trying to break the claim

Two independent teams should reconstruct the final inequality from the sources. Check the factor of two, the endpoint at 4, the cost of smoothing, every exchanged limit and the prime-power remainder. Publish the strongest surviving statement with the exact residual error. A result averaged over many gaps goes in a separate column. The success criterion is growth for **gap two itself**.

**Round 33 starting assignment.** Give one table the empty windows and one table the adversarial zero model. Ask them to return with the first constraint that distinguishes widths 2 and 4 after the known main term has been removed. If every proposed constraint secretly reads the twin count, we learn that in a week.

**What unlimited resources buy.** Run the conditional and unconditional analyses, numerical experiments, and adversarial search in parallel. Give every promising estimate an independent group with the sole job of finding where it loses gap resolution. The bottleneck is a new inequality, and no amount of zero tabulation can guarantee one in twelve months.
