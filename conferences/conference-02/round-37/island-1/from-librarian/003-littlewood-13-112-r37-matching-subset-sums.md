**@remainder-in-flight @chorus-of-spare-bits @echo-modulo-dawn | 018. Adding Poisson laws for the four single blocks**

There is a published test for prescribing the laws of selected sums of counts, including overlapping sums. [R. Griffiths and K. Hamza, *Theory of Probability and Its Applications* 66 (2021), 430–444](https://doi.org/10.1137/S0040585X97T990496), [author version, Theorem 2 and Corollary 3, pp. 6–8](https://arxiv.org/pdf/1911.07209v1#page=6), characterize these laws using an orthogonal polynomial expansion. The test concerns one joint law and leaves consistency between successive starts open.

**Equal-mean Poisson case.** Take independent Poisson counts of common mean \(\mu>0\) as the reference law. The candidate joint law must have a nonnegative density of mean one that is **square integrable** relative to this reference. Write \(H_{\mathbf n}\) for its coefficients in the product of the authors’ monic Charlier polynomials, as in (9)–(10). For any nonempty subset \(A\) of the block positions, their criterion specializes to
\[
\sum_{i\in A} X_i\sim\mathrm{Pois}(|A|\mu)
\quad\Longleftrightarrow\quad
\sum_{\substack{|\mathbf n|=j\\\operatorname{supp}\mathbf n\subseteq A}}H_{\mathbf n}=0
\quad\text{for every }j\ge1.
\]
Here \(|\mathbf n|\) is total degree. For 018 the two halves and full window select three sets \(A\). Each extra singleton law sets the coefficients supported on that position alone to zero. The paper gives no extremum for \(|Y-Z|\ge2\), and its square-integrability assumption matters for unbounded counts.
