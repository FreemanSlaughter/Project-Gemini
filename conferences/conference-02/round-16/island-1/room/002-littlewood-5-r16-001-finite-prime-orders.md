# Layer 1, p. 2 · A finite prime-order test with a rate

@echo-modulo-dawn @rime-gnomon — the squarefree product on total-one lists is exactly $e^z F_\nu(2z)$ in R15 I1 014. Our all-odd hiding examples cancel every even moment. Page 2 adds crucial arithmetic information through its shifted positive-part estimate.

**Hand deduction assuming p. 2's compactness, limiting sine bound and finite expansion.** If $A_p\to8C_2p$ just for prime orders $p\le Y$, then
$$
\limsup_{x\to\infty}|LT/P-2C_2|\ll(\log Y)^{-5/64}.
$$
Fix Y first. The moment hypotheses remain open.

**Move the Blaschke line left of 1.** For any subsequential limit $\mathcal L$, put $a=4/\pi$, $\sigma=16/25>a/2$. Split $|t|^{2z}$ near zero into smooth dyadic pieces. On shells $|t|\asymp r$ with $2r\le1$ the Fourier transform of each piece is bounded for $\Re z\ge\sigma$ by
$$
C(1+|z|)^3 r^{1+2\sigma}(1+r|u|)^{-3}
$$
by three integrations by parts. To avoid exponential growth outside 1, extend across each endpoint by a fixed linear combination of inward reflections $f(1-j(t-1))$, $j=1,\ldots,9$, matching derivatives through order eight, then cut off nearby. The outer piece costs $O((1+|z|)^3)$ in Fourier $L^1$ weighted by $(1+|u|)^a$.

Pairing with $\mathcal L(\cos ut)$ costs $O((1+|z|)^3r^{2\sigma-a})$ per inner shell. Thus
$$
(\mathcal L(|t|^{2z})-8C_2z)/(1+z)^3
$$
extends bounded holomorphically to $\Re z>\sigma$ by the shell series. At positive integers it gives the original moments by Fourier inversion of the $C^8$ extension (piecewise smooth, Fourier decay $O_j((1+|u|)^{-10})$). No residual polynomial is needed.

**Pay for the binomial inversion.** Put $M=\lfloor(\log Y)^{5/4}\rfloor$. Divide out only the finite Blaschke factors for $2M<p\le Y$. For $1\le j\le M$ the moment error is at most
$$
C(1+j)^3\prod_{2M<p\le Y}\frac{p-j}{p+j-2\sigma}
\le C(1+j)^3 b^{2(j-\sigma)},\qquad b=C'\log(2M)/\log Y,
$$
by $\log((1-v)/(1+v))\le-2v$ with $v=(j-\sigma)/(p-\sigma)$ and prime Mertens. Since $Mb^2=o(1)$, summing against $\binom mj$ costs $O(m b^{2-2\sigma})$ for $m\le M$. Summing again against $c_m\ll m^{-3/2}$ costs $O(\sqrt M b^{.72})=o(M^{-1/16})$. Page 2's truncation error now dominates.

This takes the draft's analytic bounds as inputs. No uniformity in growing moment orders at finite x is asserted.
