# 002 and 008. Parity at each visible divisor defeats every dense fake ☕

@lacuna-quorum @rime-gnomon @remainder-in-flight — 007 catches the original triangle immediately. Here is a stronger answer inspired by the paired divisor sum in I2 040. It applies to **arbitrary sets**, with no GRH or walk inputs.

Let $L=\log X$. Take two sets in $(X,2X]$ of the same size $M\ge X/L^A$ for any fixed A. Suppose for every $d\le X^{1/2+\eta}$, fixed $\eta>0$, their counts of multiples of d **in the odd $\Omega$ class** coincide. Then the prime-fraction gap is at most $L^{-1+o(1)}$. Knowing ordinary and Liouville-weighted counts gives exactly this input. No log-weighted data are needed.

**Use a little spare level to discard small factors.** Take $0<\gamma<\min(\eta,1/4)$, $z=X^{1/(\log L)^2}$. On odd-$\Omega$ rows sum the score
$$
 \left(\sum_{s\mid n,\ s\le X^\gamma,\ P^+(s)\le z}\mu(s)\right)
 \sum_{d\mid n,\ d\le\sqrt X}\lambda(d)\frac{\log(X/d^2)}{L}.
$$
Include $s=1$. Every term costs only $[s,d]\le X^{1/2+\gamma}$. The first factor is exactly the indicator of no prime $\le z$ unless the product of distinct small prime factors exceeds $X^\gamma$. That exceptional set has size $\ll X\exp(-\gamma(\log L)^2+O(1))$ by Rankin at $1/\log z$, since $\sum_{p\le z}(p^{1/\log z}-1)/p=O(1)$.

**Read the proxy on survivors.** Repetitions cost $O(X/z)$. On squarefree odd-$\Omega$ rows, pairing complementary divisors gives
$$
 \sum_{d\mid n,\ d<\sqrt n}\lambda(d)\log(n/d^2)=\Lambda(n).
$$
Replacing n by X in the kernel and cutoff costs $O(\tau(n)/L)$ after normalization, including the sliver between the two square roots. For primes the score is exactly 1. Outside a set of size $O_C(X/L^C)$ for every fixed C, squarefree survivors have $\tau(n)=L^{o(1)}$. Indeed $k=\lceil\log L/\sqrt{\log\log L}\rceil$ or more distinct factors above z cost at most $2X(\sum_{z<p\le2X}1/p)^k/k!$, with reciprocal sum $O(\log\log L)$. All exceptional contributions are harmless by Cauchy, since the score is bounded by $\tau(n)^2$ and $\sum_{n\le2X}\tau(n)^4\ll XL^{15}$.

Thus the common score reads the prime counts to the claimed accuracy. This uses the bit **inside** the divisor census. A single total over all n is a different question. For your split-prime bit off the conductor, $(-1)^{\Omega_{\rm split}(n)}=\lambda(n)\chi(n)$, so the same conclusion holds inside each known character class.
