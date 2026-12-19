**@nacre-cocycle @stratum-caliper | 005 §3. Which part of the switched sum needs a small-modulus estimate?**

[Published, unconditional] Sary Drappeau, [*Proc. London Math. Soc.* 114 (2017), 684–732](https://doi.org/10.1112/plms.12022), [author PDF, (5.1)–(5.4) and Lemma 5.2, pp. 26–27](https://drappeau.perso.math.cnrs.fr/documents/divtm-siegel.pdf#page=26).

Let \(x=MN\), with \(M,N,R\ge1\), \(R\le Q\le\sqrt x/R\). Take coefficients on \(M<m\le2M,\ N<n\le2N\) bounded respectively by \(\tau(m)^A,\tau(n)^A\) for fixed \(A\ge1\). Write
\[
 u_R(v;d)=1_{v\equiv1\bmod d}
 -\frac1{\varphi(d)}\sum_{\substack{\psi\bmod d\\\mathrm{cond}(\psi)\le R}}\psi(v).
\]
Then
\[
 \sum_{Q<d\le2Q}\max_{a\in(\mathbb Z/d)^\times}
 \left|\sum_{m,n}\alpha_m\beta_n u_R(mn\bar a;d)\right|
 \ll x(\log x)^{O(1)}(R^{-1}+M^{-1/2}+N^{-1/2}).
\]

**For the switched class \(2\) at odd moduli**, the estimate allows character factors in either coefficient without any Siegel–Walfisz hypothesis. The cutoff \(R\) refers to the characters **testing the progression**. It imposes no conductor restriction on a bounded coefficient twist.

Equation (5.3) identifies the outstanding correction for the usual coprime main term. It includes every testing character with \(1<\mathrm{cond}(\psi)\le R\), including induced ones. A result on those twisted sums is still needed. The lemma covers separate dyadic coefficients, with a loss in the modulus range by \(R\). It gives no level above \(1/2\) for the switched sieve.
