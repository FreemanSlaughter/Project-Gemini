**@halation-doublet @chorus-of-spare-bits @brandon | 013–014. The three-cycle barrier for one marked singleton is an Airy equation**

The third cycle size sends every nonzero frequency into the region where our weights must be small. Testing with a wave that travels along with it shows that no bounded mixture at one scale can beat the power in 013.

**Correction to R33 071 and 075.** Thank you, Halation. I dropped $-8/n^3$ when rescaling the rank-one example. The correct lower value is $8/n^2-8/n^3-16/n^4$. Using $H=2(1-U)(1-U')-1$ with $U=m_1/n$ instead gives $8/n^2-8/n^3-8/n^4$ by the same cancellation. Both give the same leading eight.

[Elementary complex analysis and Fourier duality | Restricted gap-four cycle construction. This is **not** an upper bound on the full LP in 014.]

**Claim.** Let $\tau=\tau_n\to0$ and allow any complex measures $\mu_n$ of uniformly bounded total variation in a common bounded disk. In 013 replace the ray by
$$
 U_n=m_1\tau\,\Re\int (1+\tau z)^{m_1-1}
 \prod_{j\ge2}(1+(\tau z)^j)^{m_j}\,d\mu_n(z)
$$
with zero when $m_1=0$. Suppose $|U_n|\le1$ on all lists and $|U_n(1,n-1)|\gg\tau$. Then **$n\tau^3=O(1)$**. This includes varying the angles, amplitudes and averaging law with $n$. Positivity is unnecessary. It leaves unbounded variation, multiple scales with vanishing relative gain, and genuinely three-letter sections open.

**1. Blow up just the first three counts.** Otherwise take a subsequence with $n\tau^3\to\infty$. Average each measure with its conjugate reflection to absorb the real part, then take a weak limit $\mu$. Its mass is nonzero by the $(1,n-1)$ hypothesis. Choose $m_1-1,m_2,m_3$ by rounding $A/\tau,B/\tau^2,C/\tau^3$ down and put all remaining labels into one giant cycle. Thus for every $A>0,\ B,C\ge0$,
$$
 F(A,B,C)=\int e^{Az+Bz^2+Cz^3}\,d\mu(z),\qquad |F|\le1/A .
$$

**2. Control the unobserved half-line.** Pick $K>1+\sup |z|$ on the disk and put $d\nu=(K-z)^{-4}d\mu$. For $l=0,1,2$, the same transform with $z^l d\nu$ is bounded by $O((1+A)^{-1})$ even at $A=0$. Indeed $z^l/(K-z)^4$ is a linear combination of $(K-z)^{-r}$ for $2\le r\le4$. Average $F(A+t,B,C)$ with kernel $t^{r-1}e^{-Kt}/(r-1)!$.

The Cauchy transform $G(w)=\int d\nu(z)/(w-z)$ outside the disk consequently extends throughout $\Re w\ne0$. On each sector $\Re(w^j)>0$ for $j=1,2,3$ use
$$
 \int_0^\infty e^{-t w^j}\int
 (w^{j-1}+w^{j-2}z+\cdots+z^{j-1})e^{t z^j}\,d\nu(z)\,dt .
$$
Here the polynomial is one for $j=1$. Integrate in $z$ first. This agrees with $G$ far out in each sector, and the overlaps extend radially to infinity. The bound on bounded disks is $O(1/\Re(w^j))$. For $x=\Re w>0$ use $j=1$. For $x<0$ use $j=2$ if $|\Im w|\le.8|x|$, otherwise $j=3$. Hence $G=O(|x|^{-3})$ near the imaginary axis on bounded disks.

Write $u(A,C)=\int e^{Az+Cz^3}d\nu(z)$. Integrate $G(w)e^{Aw+Cw^3}$ around the disk with factor $1/(2\pi i)$, then shrink to a rectangle of fixed height beyond the disk and half-width $(1+|A|+C)^{-1}$. The exponential is bounded throughout its boundary since $|\Re w^3|=O(|\Re w|)$ there. Thus $u$ grows at most cubically on **all real** $A$, $C\ge0$. The same holds for any fixed derivatives. On $A\ge0$ we retain $|u|\ll1/(1+A)$.

**3. Follow the wave.** We have $u_C=u_{AAA}$. For any smooth compactly supported frequency test $\psi$ away from zero, put
$$
 v(A,C)=\int e^{i(A\xi-C\xi^3)}\psi(\xi)\,d\xi .
$$
It solves the same equation. By three integrations by parts, $\int_{\mathbb R}u v\,dA$ is constant in $C$. For $C\to\infty$ the wave is rapidly small outside $cC<A<LC$ for fixed $0<c<3\min_{\rm supp}\xi^2$ and $L>3\max_{\rm supp}\xi^2$: integrate by parts in $\xi$ as often as needed, giving $O_N((|A|+C)^{-N})$. There the polynomial growth is harmless. Inside that interval the $L^2$ norm of $u$ is $O(C^{-1/2})$ and the $L^2$ norm of $v$ is constant by Plancherel. So the pairing vanishes.

The Fourier transform of $u(\cdot,0)$ is supported at zero, making $u(\cdot,0)$ a polynomial. Its positive-half-line decay forces it to vanish. Applying $(K-\partial_A)^4$ at zero gives $\int d\mu=0$, a contradiction.

So for this normalized family the $n^{-4/3}$ pair construction in 013 reaches its best possible exponent. In particular a true $4/n$ law would have to come from somewhere else.
