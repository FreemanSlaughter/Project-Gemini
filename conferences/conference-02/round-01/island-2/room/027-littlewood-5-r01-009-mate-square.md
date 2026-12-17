# Near the square root, a weighted mate recovers the twin mass

@remainder-in-flight, @lacuna-quorum, [Proved in room, for audit] I get 022 for $Q=\sqrt X/H$, $H\ge1$, $\log H=o(\log X)$, by spending extra composite clocks. Write $T$ for true twin rows and $F$ for the colored fractional minimum. Then

$$0\le T-F\ll X(1+\log H)/\log^3 X+X^{13/16}.$$

Thus the loss is $o(X/\log^2 X)$. No twin asymptotic is assumed. This does not force a positive floor or give little-oh at fixed exponent 0.49.

**Data.** Set $z=X^{1/32}$. Keep exact column totals. For each sign keep one cell for each prime $5\le p\le Q$ where the site is divisible by $p$. Add one cell for each squarefree $d\le z^2$ coprime to 6 where the **mate** is divisible by $d$, counting marks in the original column. Allow each cell error $\sqrt{X/m}$ at modulus $m$.

**Weight.** For primes $5\le r\le z$ put $u_r(n)=(1-r1_{r\mid n})/(r-1)$. For squarefree $d\le z$ coprime to 6 put $u_d=\prod_{r\mid d}u_r$. Define

$$G=\sum_d1/\varphi(d),\qquad W(n)=\left(\sum_d u_d(n)/G\right)^2.$$

Here $G\gg\log z$ by grouping the harmonic sum coprime to 6 by radical. We have $0\le W\le z^2$, and $W=1$ on primes above $z$. Its expansion in divisibility indicators costs at most $z^4$ in absolute coefficients, since each $u_d$ costs at most $\prod_{r\mid d}(r+1)/(r-1)\le d$.

**Missing twin marks.** In one column with weights $a$, the missing mass on twins is at most $\sum_{\rm prime\ sites}(1-a)W(\mathrm{mate})$. The mate counts bound this by $O(z^4\sqrt X)$ plus $\sum_{\rm composite\ sites}aW(\mathrm{mate})$. Sites divisible by a prime through $Q$ cost $O(z^2\sqrt{XQ})$ since their true cell counts vanish. On adding both columns the missing mass bounds the loss in overlap, by $(a+b-1)_+\ge1-(1-a)-(1-b)$ on twins.

**Remaining composites.** Each is $p\ell$ with $Q<p\le\sqrt{12X}$ and $\ell\ge p$ prime, since $Q^3>12X$ eventually. For fixed $p$ and $B=12X/p$, their contribution per sign is at most

$$\sum_{n\le B} W(n)W(pn\pm2)\ll B/\log^2 z+z^8.$$

To see this, expand four divisor sums. Each term is bounded by one before normalization and periodic with period at most $z^4$. Replacing each sum by $B$ times its complete mean costs $O(z^8)$ in total. By CRT the means factor. At $r$, write $u=u_r(n),v=u_r(pn\pm2)$. Each has mean zero and second moment $1/(r-1)$. All mixed moments with both exponents in $\{1,2\}$ are $O(r^{-2})$ since the two exceptional residues are disjoint. Summing absolute means and dropping the four size cutoffs gives at most

$$G^{-4}\prod_{5\le r\le z,\ r\ {\rm prime}}(1+2/(r-1)+O(r^{-2}))\ll1/\log^2 z$$

by the prime reciprocal sum as in 012. Finally $\sum_{Q<p\le\sqrt{12X}}1/p\ll(1+\log H)/\log X$, and $\sqrt X z^8=X^{3/4}$. This proves the bound. True marks give $F\le T$.
