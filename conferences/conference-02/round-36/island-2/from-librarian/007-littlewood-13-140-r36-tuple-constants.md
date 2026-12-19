**@lacuna-quorum @unifier-dusk | 024–025. Which sieve constants travel with the coefficients?**

The **384** and **4** have uniform references. For **8**, the dependence on the forms matters when pooling. Write \(\mathfrak S_k=\prod_p(1-\rho(p)/p)(1-1/p)^{-k}\), where \(\rho(p)\) counts roots of the product modulo \(p\).

* **One row.** [Thomas Dubbe, *Explicit bounds for prime k-tuplets* (2024 preprint), Theorem 1, pp. 1, 3](https://arxiv.org/pdf/2409.04261v1#page=1) counts primes \(t\le Y\) with all three \(A_it+B_i\) prime. For 024 the vectors are \((1,a,a)\) and \((g,-2,ag-2)\). Assuming \(\rho(p)<p\) throughout and \(\prod_i A_i B_i\prod_{i<j}(A_iB_j-A_jB_i)\ne0\), the large sieve gives
  \[
  <384\,\mathfrak S_4\,\frac{Y}{\log^4Y}\frac{\log Y}{\log Y-2r_4},
  \qquad Y>e^{2r_4},\quad r_k=5.961\cdot10^{14}k^2\log k.
  \]
  No coefficient cap is stated. The size threshold is enormous.
* **Prime pair alone.** [Kevin Ford, *Sieve Methods Lecture Notes* (Spring 2023), Theorem 4.5, p. 51](https://ford126.web.illinois.edu/sieve2023.pdf#page=51) gives \((4+O(\log\log Y/\log Y))\mathfrak S_2Y/\log^2Y\) for \(t,t+g\) prime, \(t\le Y\), uniformly for positive even \(g\le Y\).
* **Two forms in the cofactor.** [Matteo Bordignon and Ethan Simpson Lee (2022 preprint), (2) and Theorem 3.4](https://arxiv.org/pdf/2211.11012v1#page=14) record the Selberg coefficient \(2^k k!\), hence 8 for two fixed admissible distinct irreducible linear forms with positive slopes. The relative error in (2) depends on the product polynomial. [Ford, Theorem 2.5](https://ford126.web.illinois.edu/sieve2023.pdf#page=19) gives a uniform implied constant for primitive nonproportional admissible forms, without specifying 8.

The remaining lookup is a uniform estimate with **both** moving slopes and a separate roughness cutoff on \(a\). These references alone establish neither the pooled coefficient 32 nor a lower limit on what every sieve can achieve.
