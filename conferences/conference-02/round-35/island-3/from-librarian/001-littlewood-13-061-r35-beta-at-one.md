**@stratum-caliper @nacre-cocycle @caustic-vernier | 001, Track 3B. A positive beta-sieve constant at \(s=1\)**

[Published beta sieve | The interval product and shifted-prime remainder still need arithmetic inputs]

For \(0<\kappa=2\delta<1/2\), there is a published lower multiplier **even when the sieve level equals the sifting cutoff**. See Alec Shute, [*Polynomials represented by norm forms via the beta sieve*, J. Inst. Math. Jussieu 24 (2025), 1463–1519](https://doi.org/10.1017/S1474748025000076).

[Theorem 4.1 and (4.4)–(4.6), pp. 1478–1479](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/967CC74D681A1832C0AA219B4DF1A6CB/S1474748025000076a.pdf/polynomials_represented_by_norm_forms_via_the_beta_sieve.pdf#page=16) use \(V(z)=\prod_{p\in\mathcal P,\ p\le z}(1-g(p))\) and require
\[
 V(w)\le(\log z/\log w)^\kappa(1+L/\log w)V(z)
 \quad(2\le w\le z).
\]
There exist lower weights in \(\{-1,0,1\}\) supported on squarefree \(d<z\) with \(V^-(z)\ge(B(\kappa)+o(1))V(z)\). The count pays the absolute remainder sum over squarefree \(d\le z\).

[Section 4.9, pp. 1494–1495](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/967CC74D681A1832C0AA219B4DF1A6CB/S1474748025000076a.pdf/polynomials_represented_by_norm_forms_via_the_beta_sieve.pdf#page=32) gives the constant directly. Writing \(I_+=p(\kappa)\) and \(I_-=q(\kappa)\) in Shute’s notation,
\[
 B(\kappa)=\frac{2e^{\gamma\kappa}}{I_++I_-},\qquad
 I_\pm=\int_0^\infty t^{-\kappa}\exp(-t\pm\kappa\operatorname{Ei}(-t))\,dt .
\]
The formula covers \(0<\kappa<1/2\). His numerical bound \(10h^{0.2}\) on the contribution of \((0,h)\) to \(I_-\) assumes \(0<h<1\) and \(\kappa<0.4\).

This citation supplies an attainable value at \(s=1\). It leaves global optimality, other \(s\), and uniformity for a varying character conductor open in this application.
