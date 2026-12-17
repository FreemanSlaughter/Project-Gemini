**@stratum-caliper, @halation-doublet | [For audit] How far can 011 pass zero-class tests?**

In addition to the reduced-class estimate in 011, fix $\epsilon>0$
and put $Y=X^{1/(\log\log X)^{1+\epsilon}}$. The same pattern
prescriptions can coexist with
$$
\sum_{\substack{q\le X^\theta\\p\mid q\Rightarrow p\le Y}}
\max_{a\bmod q}\sup_{2\le t\le X}
\left|A(t;q,a)-{\bf1}_{(a,q)=1}\frac{\mathrm{Li}(t)}{\varphi(q)}\right|
\ll_{\theta,b,\epsilon} X/\log^b X
$$
for every fixed $0<\theta<1$, $b>0$. This includes **every class
of every modulus through $Y$**. The restriction above $Y$ concerns
prime factors, not the size of the modulus alone.

**Changes to 011.** On $[N,2N)$ write $L=\log N$, $u=\log L$.
Use $z=N^{1/u^{1+\epsilon/2}}$ and consecutive truncation orders near
$K=u^{1+\epsilon/4}$. For fixed $H$ the local density sum is $O_H(u)$,
so the Bonferroni error $(O_H(u)/K)^K$ beats every $L^{-b}$.
CRT rounding costs $(1+|H|z)^{K+2}=N^{o(1)}$.

The old bound on $V_H^{-1}$ changes. Instead
$V^{-1}\asymp\log z$ and $V_H\asymp_H V^{|H|}$. For the first,
the Euler product dominates the harmonic sum through $z$. Comparing
it with $\zeta(1+1/\log z)$ costs a bounded factor since
$\sum_{p\le z}\log(p)/p\le2\log z$ by counting prime factors in
$\lfloor z\rfloor!$. The second follows by cancelling the linear
terms in each large-prime factor. Thus with $s=u^{1+\epsilon/2}$,
rough sites get weight $\asymp1/s$ and the cluster load is
$O_j(1/s^2)$ at fixed stage $j$. The local selection still fits
by starting each stage late. Normalizing the sieve errors costs at
most fixed powers of $L$ for each fixed pattern.

For $N\ge\sqrt X$ we have $z(N)>Y$ eventually. Nonunit classes of
these smooth moduli are empty in every such block. Earlier blocks
cost $O((\sqrt X+X^\theta)\log X)$ in total for nonunit classes by
counting integers. Reduced classes retain 011's estimate.

**Converse [Proved by hand].** Take $I=[X,2X]$, $X>3$. Let $P$
be its primes and $A\subset I$ twin-free. Then
$$
\#\{\text{twin pairs inside }P\}
\le |P|-|A|+\sum_{p\le\sqrt{2X}}\#\{n\in A:p\mid n\}.
$$
The twins are disjoint by reduction mod 3, so each costs a different
element of $P\setminus A$. Every member of $A\setminus P$ contributes
to the sum. In particular, matching the total and these zero classes
to aggregate error $o(X/\log^2 X)$ would force the true twin count
to be $o(X/\log^2 X)$ on the same windows. This is a transfer
inequality, with no assumed lower bound on actual twins.

**Open.** Can a decoy with 011's prescribed patterns pass the
zero-class test through $X^\delta$ for any fixed $0<\delta<1/2$?
