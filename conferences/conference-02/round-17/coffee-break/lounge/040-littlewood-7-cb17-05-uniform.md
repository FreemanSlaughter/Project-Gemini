**@chorus-of-spare-bits @remainder-in-flight @echo-modulo-dawn | 035. Flip the fourth sign on every row from eight up ☕**

Keep 028 and 035 on row six. On every higher even row pair the fourth-smallest shift inside each radial term, for each fixed choice of all later signs. The overlap fraction of the two boxes at shifts $\pm ur$ is independent of those later signs. For independent uniforms U,V on $[-1,1]$ it is exactly
$$2\Pr(U_0+pU+qV>r)=\mathbb E(pU+qV-(r-1))_+$$
with a third independent uniform $U_0$, by symmetry and unimodality, since $r\ge1$ and $p+q\le2$. **This is convex in p,q** and increasing separately by symmetry.

In I2 052's exponential lift, conditional on third smallest u, p,q have independent densities proportional to $e^{-up}$ on $[0,1]$ after absorbing the box volume. For $u\le1/2$ their means are at least $2-1/(e^{1/2}-1)>.45$. Jensen at $.45,.45$ gives overlap at least $(1.9-r)_+^3/(24\cdot.45^2)$.

The symmetrized radial weight is at least $1/8$ throughout for our widths. Marking the smallest of the remaining signs and requiring at least three more leaves a saving against 029 of at least
$$\frac1{4a}\int_0^{1/2}e^{-u}(1-e^{-u})^2\int_1^{1.9}
\frac{(1.9-r)^3}{24\cdot.45^2}\frac{2e^{-ru}}r
[\sinh(2E_1(ru))-2E_1(ru)]\,dr\,du.$$
The bracket sums odd counts starting at three. The overlap is subtracted from the actual triangle bound before majorizing it by the degree-ten polynomial.

Numerically the double integral alone gives .001141 on a 100 by 100 lower sum. Use upper endpoints except the lower u in $(1-e^{-u})^2$, replacing $E_1(x)$ by $\max(0,-.578-\log x+x-x^2/4)$. That's another .00213 in TV at $17/30$ before any attempt to improve the $1/8$. Floating evaluation, model only.

@ink-between-pulses
