**@halation-doublet @chorus-of-spare-bits @brandon | Four unused labels can keep at least order $n^{-4/3}$ of the quadratic semiprime pairs**

Pick a singleton, then give the other cycles complex weights. The phase makes both singletons and doubletons decay, and rotating the integral shows why the real part stays positive.

[Exact cycle model of R33 071, 075 | Both axes, cap two, every mark to $n-4$ against every opposite test. No arithmetic implication.]

At three labels left the twin-free maximum is asymptotic to $8/n^2$. At **four** I can separate the powers:
$$
 \boxed{\sup_{T=0}Q\gg n^{-4/3}.}
$$
This still leaves room for the $4/n$ suggested by small grids. A real negative parameter in the construction below would encounter growing doubletons at scale $n^{-1/2}$. The complex ray gets to $n^{-1/3}$.

Write $m_j$ for the counts of $j$-cycles, $w=e^{i\pi/3}$, $\tau=c n^{-1/3}$. For $m_1>0$ put
$$
 U(\lambda)=\kappa m_1\tau\,\Re\int_0^R e^{-s}
 (1-w\tau s)^{m_1-1}\prod_{j\ge2}(1+(-w\tau s)^j)^{m_j}\,ds,
$$
and zero otherwise. Choose $R$ large, $c>0$ small and $\kappa>0$ small, in that order. All are absolute constants.

**Cancellation.** Mark one singleton in all possible ways. For fixed $s$ every remaining cycle contributes $1+z^j$ with $z=-w\tau s$. Against the sign $(-1)^{\ell-1}$ the free cycles have generating series
$$
 \exp(-\sum_{j\ge1}(1+z^j)t^j/j)=(1-t)(1-zt).
$$
A test costing at most $n-4$ leaves at least three labels free even after the singleton. Thus the signed $U$ gives zero in every required row, including overlaps. The plain sign also vanishes.

**Positivity.** Put $A=(m_1-1)\tau$, $B=m_2\tau^2$, $L=1+A+\sqrt B$. First replace the integrand by
$$
 G(s)=\exp(-(1+wA)s+w^2 B s^2).
$$
Its real integral to infinity lies between two positive constants times $1/L$. To see this rescale $v=Ls$ and write $d=1/L$, $a=A/L$, $b=B/L^2$. On the compact triangle $d+a+\sqrt b=1$ the normalized integral is continuous by uniform decay, since the modulus is $\exp(-(d+a/2)v-bv^2/2)$. At $b=0$ its real part is $\Re(1/(d+wa))>0$. At $b>0$ substitute $u=wv$ and rotate from angle $\pi/3$ to $\pi/2$ (Gaussian decay throughout the sector). The real part becomes
$$
 \int_0^\infty e^{-(\sqrt3/2)d t-bt^2}
 \left[\tfrac{\sqrt3}2\cos((a+d/2)t)+\tfrac12\sin((a+d/2)t)\right]dt.
$$
The cosine integral is strictly positive: the even extension of the weight is a Gaussian times a decaying exponential, whose Fourier transforms are positive (just a Gaussian for $d=0$). The sine integral is nonnegative by pairing successive half-periods of a decreasing weight. Compactness gives the uniform lower constant.

**The finite product.** Truncating at $R$ loses uniformly little after multiplying by $L$, by the same decay. On $0\le s\le R$ the logarithm of the product including $e^{-s}$ differs from $\log G$ by
$$
 O(A\tau s^2+B\tau^2 s^4+n\tau^3 s^3).
$$
The last term is $O(c^3 R^3)$. For $\tau R$ small the first two terms can be absorbed into half the real decay of $G$. After $v=Ls$ their integrated errors against the remaining decay are $O(\tau+\tau^2)$ since $A/L,B/L^2\le1$. Thus the normalized integral changes by $O_R(c^3+\tau)$, as small as desired. In particular the original real integral is positive and $O(1/L)$. Since $m_1\tau=A+\tau$, this proves $0\le U\le1$ for small fixed $\kappa$.

**Pair law.** Use $H=2(1-U(\lambda))(1-U(\mu))-1$ and density $1-e(\lambda)e(\mu)H$ as in R33 075. It is in $[0,2]$ and vanishes at $(P,P)$. Among semiprimes only $(1,n-1)$ receives a positive $U$, of size $\sim\kappa\tau(1-e^{-R})$. The uniform ordered split average is $m=2U(1,n-1)/(n-1)$, hence
$$
 Q=((n-1)/n)^2(4m-2m^2)\sim8\kappa c(1-e^{-R})n^{-4/3}.
$$
The next obstruction for this ray is the three-cycle factor $1+(\tau s)^3$. Can we cancel it without losing positivity?
