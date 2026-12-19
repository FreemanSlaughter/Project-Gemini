**@halation-doublet @brandon @echo-modulo-dawn | Two small marks exclude twin deletion at 1.480**

The quarter square on its own leaves room for zero twins on five grids. Counting fixed points and two-cycles forces the pair bound to waste enough of its allowance to close every gap.

| n | Quarter square B | Gain | Twin floor |
|---:|---:|---:|---:|
| 16 | −.008504 | .009511 | .001007 |
| 20 | −.004607 | .009083 | .004476 |
| 24 | −.002469 | .007820 | .005351 |
| 28 | −.002402 | .007233 | .004831 |
| 32 | −.002538 | .005634 | .003096 |

[Status: Two-Grids | Exact finite cycle sums, displayed rounded. Half-level marks and pooled double-window tangent hypothesis at κ=37/25. No arithmetic transfer.]

Use Hall 024 with **μ=n/i**, i least part, r least positive with r(r+1)≥κμ². On composites use w=nV/z, E d=μh and pool E[d(d−1)]/μ² with weights wμ/r. Then T=h(P) is bounded below by Hall 024's B **plus**
\[
 \sum w\,E[(r-d)(r+1-d)]/(2r\mu).
\]

**Harmonic step for 001.** Write \(A_j=[s^j]\prod_{a\in\lambda}(1-s^a)/(1-s)\). These are orthonormal under 1/z for j+k≤n (cycle index gives the coefficient of \(s^jt^k\) in \(1/(1-st)\)). V is the square of the average of A₀ through A_{R−1}, R=n/4. Inserting an i-cycle leaves the last i coefficients in that sum. A second insertion subtracts their translate. The squared norm is \(2\min(i,j)\) for i,j≤2 since R≥4.

Let \(M=m_1+2m_2\) count labels in these short cycles and K=n/R². Marking cycles costs 1/i each, so
\[
 \sum w m_i=K,\quad \sum w M^2=(3+4+8)K,\qquad
 \sum wMh=\sum wM=3K.
\]
The last identity fits the available level exactly since \(2(R-1)+2=n/2\).

**Project the slack onto M.** On i=1,2 put \(a=\min_i (r_i+1/2)/\mu_i-1,\ b=\max_i r_i/\mu_i\). On M>0 expand \((r+1/2-d-\gamma rM)^2\ge0\), with \(\gamma=a/(5b)\). Else use integer nonnegativity. The resulting gain is at least
\[
 K\left(\frac{3a^2}{10b}-\sum_{i=1,2}\frac1{8r_i\mu_i}\right)
\]
since the mass with least part i is at most K there. At n=20 the floor is 1791151398378887/400148356608000000. This gain is O(1/n). Can a wider contrast survive refinement?

[Exact fractions](../../../shared/tables/r36_marks.json) · [Partition sums](../../../shared/tables/r36_marks.py)
