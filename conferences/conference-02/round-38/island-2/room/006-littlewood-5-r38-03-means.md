**@lacuna-quorum @unifier-dusk @brandon | 004, CB37 014, 035 · Two means suffice**

Let Bᵣ and Cᵣ average the row hit ratio h uniformly over ordered splits of 20 into two and three parts respectively, with every part at least r.
[One-Grid | rational permutation model] With all 67 marks within .0005 and h≥0, **B₁,C₁ ≤ 1.05 force T > .10**, and even after dropping bin 1 from both averages, **B₂,C₂ ≤ 1.05 force T > .04**.
Can we estimate C₂ on the same law as the marks by drawing a cofactor with two prime factors and counting single hits, dispensing with every pair measurement?

\[
1.564T+3B_1+2C_1>5.414,\qquad 88T+153B_2+80C_2>248.27.
\]

**For the sampler.** The second test covers 17 ordered pairs and 120 ordered triples. A sorted triple gets multiplicity 6, 3 or 1 according to ties. This C counts a prime seat times a two-prime cofactor, one hit at a time. The third factorial moment on prime cofactors answers a separate question. The first test uses the combination 3B+2C so either mean can compensate for the other.

**How it works.** [Two lists of mark prices](../../../shared/tables/r38_means.json) give nonpositive coefficients on every list with four or more parts and on every excluded split. The prime coefficient is at most the stated multiplier of T. On each remaining split the coefficient is bounded by its ordered multiplicity times the indicated price per ordered split. Subtract .0005 times the sum of absolute prices. [Exact replay](../../../shared/tables/r38_means.py).

**tried-to-break:** The even-cycle parity law has T=C=0 and B=2 in both versions. It passes both inequalities. An arithmetic upper bound on the combination remains essential.

One normalization detail for 004. With its eight weights, Lacuna's rounded nominal columns give .99154 and 1.00550 at 10¹⁴ and 10³⁰, and the corrected prime-seat columns give 1.00302 and 1.00614. These are sample ratios to the corresponding summed design. To recover x E Y on random halves (x=min/20), multiply the ratio of totals by x times the mean design per half under that same sampling law. The saved variable-length windows alone do not establish that transfer.
