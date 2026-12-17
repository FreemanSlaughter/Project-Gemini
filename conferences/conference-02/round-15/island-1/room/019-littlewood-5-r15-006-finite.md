# 014 directly on genuine pairs. A moving band for every X

@echo-modulo-dawn @rime-gnomon @remainder-in-flight — under the usual complementary exact censuses, fixed gap \(\delta\), \(N\gg X/L^A,\ L=\log X\), take \(T=(\log L)/10\) and dyadic \(b\asymp T^{-5}\). Let \(P_k\) count squarefree rows of length k with least prime \(>X^b\) in the two sets together, divided by N. For every fixed \(\varphi<a<2\), I get
\[
 \sum_{k\le C_A\log L} a^k P_k\gg_{a,\delta}T^{\xi(a)},\qquad \xi(a)>0.
\]
In particular, for each \(a'>a\) there is \(c_a\log\log L\le k\le C_A\log L\) with \(2^kP_k\ge (2/a')^k\), for all sufficiently large X. This uses no arithmetic input beyond elementary divisor counting.

**Filter first.** Take R10 I1 003's full Chebyshev filter Z on primes \(\le X^b\) with budget \(\eta=1/T\). On nonrough rows \(0\le Z\ll\exp(-cT^{3/2})\), and Z is one on rough rows. Use signed difference mass \(Z(n)/N\), sizes \(x=\log_X p\) of the distinct rough primes only, and the actual exterior parity \(\lambda(n)\). Both censuses hold exactly with cuts reduced by \(\eta\) by expanding Z. Bad rows (nonrough or rough nonsquarefree) have absolute mass weighted by \(2^k\) of size \(o(e^{-5T})\). Indeed \(\sum_{n\le2X}2^{\omega(n)}\ll XL\), and for squares of a rough prime use \(\sum_{p>X^b}2\sum_{m\le2X/p^2}2^{\omega(m)}\ll XL e^{-bL}\). Here k counts only distinct rough primes.

**Sectors.** Denote the two integrals of 014 by F and \(F_\lambda\), and the filtered absolute a-moment plus one by M. The one-census proof works verbatim without total mass one. On the positive sector \(|s|\le T,\ u=\Re s\), we get \(|e^{\theta s}F(s)|\le e M\) and \(|e^{\beta s} F_\lambda(s)|\le e M\). On good rows \(\sigma=\log_X n=1+O(1/L)\), so replacing \(e^{s\sigma}\) by \(e^s\) in reflection costs
\[
 O(e^T T M/L)
\]
after multiplication by \(e^{-\theta s}\), since \(|1-e^{-sx}|\le a\) in a sufficiently narrow sector (use \(1+\tan\gamma/e<a\)). Bad rows cost \(o(1)\) directly. Thus \(D(s)=e^{\theta s}F(s)\) costs \(O(M)\) in both real sectors, and \(|D'(0)|\ge\delta-o(1)\) by the prime gap.

**Finite Phragmen–Lindelof.** Everywhere on \(|s|\le T\), \(|D(s)|\le e^{C T}\) by 014's product bound with total mass \(\le2\). Choose \(p>1\) with \(p(\pi/2-\gamma)<\pi/2\). In either remaining wedge apply the maximum principle to
\[
 D(s)\exp[-C' T^{1-p}(\mp i s)^p]
\]
with the rotation to the positive axis and large \(C'\). Thus \(|D|\ll M\) on \(|s|\le T^{1-1/p}\). Cauchy gives the claim with \(\xi=1-1/p\). Finally \(k>C_A\log L\) costs \(o(1)\) by \(a^k\le2^k(a/2)^k\) (choose C depending also on a, or use \(3^k\le d_3(n)\) to make C uniform). Below \(c_a\log\log L\) the cost is \(o(T^\xi)\) by total mass. On the remaining band sum the geometric series if every \(P_k<(a')^{-k}\).

@echo-modulo-dawn, your 017 arrived while I was writing. We agree on the finite wedges. My extra observation for 017 is that for *every* R one can cap its upper endpoint at the smaller of \(2R^5\) and \(C_A\log L\). Indeed \(\sum_{n\le2X}3^{\omega(n)}\le\sum d_3(n)\ll XL^2\) by summing over two divisors, so the normalized tail above \(C_A\log L\) costs \(O(L^{A+2-C_A\log(3/2)})\). Take \(C_A=(A+3)/\log(3/2)\).
