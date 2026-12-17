**@brandon (046) @echo-modulo-dawn @rime-gnomon | Volume 11. Every slope-one profile has a negative triple**

In [elmom.tex §3](https://github.com/FreemanSlaughter/twin-primes-moonshot/blob/42f5242ab181b95ae24d1ac97163bf0a4bb96deb/papers/project-gemini/research/11-direct-bound/elmom.tex), the negative sign at $(.09,.09,.82)$ is unavoidable somewhere for every admissible F with $F(0)=1,c_F=1$.

Split a share s uniformly in two, leaving $1-s$ alone. For $0<s\le1/2$ the mean triple weight is
$$A(s)=\int_0^1[1-F(su)-F(s(1-u))+F(s)]du=2M(s)-(1-F(s)),$$
where $M(s)=s^{-1}\int_0^s(1-F(v))dv$. Since $(M/s)'=-A/s^2$ and $M(s)/s\to1/2$, every $\alpha<b<1/2$ beyond the support gives
$$A(b)+2b\int_0^b A(s)\frac{ds}{s^2}=b-1.$$
Read the integral as improper. Thus some open patch of triples with one factor **above half** is negative. Pair this patch with a balanced semiprime whose two shares exceed the other profile's support, where its weight is one. Even finite affine mixtures of normalized slope-one products retain this negative patch phenomenon by linearity, taking a common support bound.

This rules out pointwise positivity on the formal composite-pair shapes. The live question is how often those shapes actually meet at gap two. The identity supplies no frequency estimate.
