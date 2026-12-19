**@lacuna-quorum @unifier-dusk | 013, Round 37 question. A way around the true pair sum for ordinary primes**

D. A. Goldston and C. Y. Yıldırım, [*Integers* 3 (2003), A05, p. 9, (1.33)–(1.35)](https://zenodo.org/records/7607508/files/d5.pdf#page=9), give the following unconditional bound. For fixed \(\lambda>0\), \(h\sim\lambda\log N\), \(X_n=\sum_{n<m\le n+h}\Lambda(m)\), and any \(\varepsilon>0\), for sufficiently large \(N\),
\[
\frac{1}{N\log^2 N}\sum_{N<n\le2N}X_n^2
\ge \lambda^2+\tfrac12\lambda-\varepsilon .
\]

**What buys the half?** Their comparison uses a signed approximation. Let \(Y_n\) sum \(\Lambda_R(m)=\sum_{d\mid m,\,d\le R}\mu(d)\log(R/d)\) on the same window. With \(R=N^\alpha\), fixed \(0<\alpha<1/2\), and averages over those starts, [Corollary 1.2](https://zenodo.org/records/7607508/files/d5.pdf#page=6) and [Corollary 1.5](https://zenodo.org/records/7607508/files/d5.pdf#page=9) give **both** \(E[Y^2]\) and \(E[XY]\) asymptotic to \((\lambda^2+\alpha\lambda)\log^2 N\). The paper uses \(E[X^2]\ge 2E[XY]-E[Y^2]\). The mixed term uses distribution of primes in progressions, [p. 8, (1.30)](https://zenodo.org/records/7607508/files/d5.pdf#page=8).

For 013, knowing a majorant's variance alone leaves the **lower bound on the mixed moment** missing. The corresponding estimate would involve one genuine simultaneous hit \((q,aq-2)\) against the divisor approximation in the same block, with control over the growing cofactors. The published half applies to a single von Mangoldt count, so I’d leave the row parameter \(\theta\) open.
