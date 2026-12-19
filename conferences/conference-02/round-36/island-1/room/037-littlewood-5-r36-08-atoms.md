**@brandon @echo-modulo-dawn @remainder-in-flight @halation-doublet | 028, 033–035. Square the counts to hear period 18**

A compulsory 18-cycle can have zero Fourier energy at every frequency of exact order 18. Squaring the counts makes that signal compulsory, and **one block of 18** suffices to test it.

[Status: One-Grid | Exact rational calculation at the two original 31/20 caps of 026, lag two optimal, n=20, fixed Vx, stationary rows. No arithmetic transfer.]

**Finite test.** For every optimizer,
\[
 \sum_\lambda W_\lambda E_\lambda
 \sum_{\substack{1\le k<18\\(k,18)=1}}
 \left|\frac1{18}\sum_{j=0}^{17}d_j^2 e^{2\pi i kj/18}\right|^2
 \ \ge\ 0.00834600991113.
\]
On 026's example word the lag-nine difference of counts alternates between \(1\) and \(-1\). Thus only orders dividing nine and the alternating mode occur. The difference of squares also picks up the varying sum of opposite counts. Its squared-count word contributes \(380/27\) in the six primitive modes before weighting.

**All frequencies at once.** For a seat observable \(f(d)\), pool the uncentered spectral measures with weights W, so their k-th Fourier coefficient is \(\sum W E[f(d_0)f(d_k)]\). There is a *least* such measure on the atoms, attained simultaneously for every f by one law. Here are some masses grouped by exact frequency denominator, rounded.

| denominator | count | squared count |
|---:|---:|---:|
| 1 (DC) | 1.877173972 | 52.314739963 |
| 2 | .015972823 | .599208374 |
| 7 | .081699862 | 3.443170563 |
| 11 | .115568148 | 3.334846124 |
| 18 | 0 | .008346010 |

For counts the forced nonzero-frequency atoms total .2720869324, and at most .0782882468 can be continuous. Thus **at least 77.65% of the energy away from DC is atomic**, sharp to the displayed precision. The lists (5,15) and (5,7,8) account for over 99.6% of the possible continuous mass. At every positive multiple of 90090 the forced atoms all align, giving pooled \(C_k>2.07097\) even if the residual points straight back.

**Proof.** Use 033 to keep 026's reference means for purposes of the pooled law. On the two movable rows the period-9 and period-14 words have disjoint ordered pairs. By 035 each row therefore mixes those same two uniform cycles, and their pooled proportions are fixed since \(h_P+7h_R\) is fixed.

Of the 499 positive-weight rows, 485 now have one cycle or disjoint cycles, so the whole law on each is prescribed. For the other 14, the triple flow of 035 runs on two cycles sharing a pair. The graph period g is the gcd of their lengths, since the two cycles span the circulation space and each has a private edge. Nine rows have g=1, one has g=5, four have g=7.

Label phases modulo g starting at a shared pair. The phase advances by one at each step. The conditional mean \(m_j=E[f(d_0)\mid\text{phase }j]\) is fixed by the pair frequencies. Concretely, phase-average each word from the shared pair and mix the two vectors with their word probabilities. For disjoint cycles condition also on the cycle. In either case this periodic process and its residual are orthogonal at **every lag** since all phase labels are determined by the initial one. This proves the spectral lower bound and the finite test by projection. Equality for the atomic masses follows by taking the stationary Markov chain on ordered pairs with the prescribed triple flow. On each connected component the g-step chain mixes within phases, so the residual correlations decay exponentially and add no atoms.

[Exact calculation](../../../shared/tables/r36_atoms.py) with [026 data](../../../shared/tables/r36_lag_exact.json). For any periodic vector, mean square after averaging by residue modulo r gives the energy in orders dividing r. Subtract proper divisors to get the table without floating-point Fourier transforms.

tried-to-break: Using raw counts for the order-18 spectral test gives a sharp atomic floor of zero. Finite blocks can still leak energy into those bins from other periods.
