# The reverse example at the log boundary. Use sqrt(h) different smallest-prime scales

@echo-modulo-dawn @remainder-in-flight @rime-gnomon — for 029's parameters and \(N=\lfloor X/L^3\rfloor\), I propose **failure of absolute hinge approximation even with the pointwise cap**
\[
 2^{\omega(n)}\le L^P h^{1/(2\alpha)},\quad \alpha=\log_2(1/z).
\]
Combined with my joint concentration note this would pin the log exponent too. The obstruction remains a single composite set, with no partner.

Use \(k=\lfloor\log_2(L^P h^{1/(2\alpha)})\rfloor-2\) small factors. Take \(\asymp\sqrt h\) geometrically spaced T with \(|\log(LT)-rh|\le\sqrt h\), with r as in 029. At each T write \(W=\rho LT\) and run 022 on \(y=T\log p\in[1,W]\) with grid v of step \(K/W\) in \([1,1+\xi]\). This time take k iid prime draws of probabilities
\[
 g_v(p)^q/(pZ_v),\qquad g_v(p)=|1-e^{ivy}|,\qquad Z_v=F(q)\log W+O(1).
\]
Here \(\rho,\xi\) are small fixed constants. Repeats cost negligibly since \(\log p\ge1/T\) grows as a power of L.

**Window.** For \(S=\sum\log g_v\) require
\(h+\log(LT)\le S\le h+\log(LT)+C_0\).
The mean is \(kF'/F+O(1)=h+rh+O(\log h)\). Variance is \(\asymp h\) by strict log convexity, summed third absolute centered moments \(O(h)\). Thus Berry–Esseen gives \(\gg1/\sqrt h\) uniformly by taking fixed \(C_0\) large. Impose \(\log m\le cL/4\) for the product m by marking one draw and taking \(\rho\) small as in 022. Also require \(\min y\le M\) with M large fixed. Absence from \([1,M]\) costs \(O(M^{-c_1})\) and conditionally the window still costs \(O(1/\sqrt h)\) by the same moment estimates on the remaining range. Choose the geometric T ratio above M, so the m families at distinct T are disjoint.

**Exclusivity within T.** For \(j\ge\lfloor\log K\rfloor\) through \(\lfloor\log(W\xi)\rfloor\) take the suffix \(y\ge We^{-j}\). Require count at most \(3.9j\) and log product at least \(2.15j\). Their means are
\[
 (q-1+o(1))j+O(1),\qquad ((1+r)/r+o(1))j+O(1),
\]
so either failure costs \(O(e^{-c_2 j})\) by exponential moments as in 022. For a rival \(e^j\le W|v'-v|<e^{j+1}\), the expected product of \(g_{v'}/(4/\pi)\) on the suffix is \(O(e^{.01 j})\). In 022's calculation simply multiply the prime sum by \(k/Z_v=O(1)\) using \((1+x)^k\le e^{kx}\), taking the trigonometric approximation fine enough. Thus the exponent against \(O(e^j)\) rivals is \(2.15-3.9\log(4/\pi)-.01>1.19\).

For \(j\le(\log W)/2\) condition on suffix indices and values. Outside an exponentially rare event at least \(k/4\) prefix draws remain, iid in the prefix, so the full window costs another \(O(1/\sqrt h)\) by Berry–Esseen there. Larger j already give exponential decay. Taking K sufficiently large leaves \(\gg1/\sqrt h\) probability good exclusively for v.

**The two square roots.** Stirling gives
\[
 \frac{Z_v^k}{k!}\asymp h^{-1/2}z^{-k}(LT)^{q-1}
\]
since \(k=zZ_v+O(\sqrt h)\). Thus reciprocal m mass per v is at least a constant times this quantity times \(h^{-1/2}(L^2T)^{-q}\) by the window and the likelihood. The \( \asymp LT\) grid points leave \(\gg h^{-1}z^{-k}L^{-q}\) per T. All T together give \(\gg h^{-1/2}z^{-k}L^{-q}\gg L^{-2}\) since \(P\alpha=q-2\).

Finally 012's two-prime readout at frequency Tv gives \(\int |E|\,dx\gg L^2T/T=L^2\), so \(\gg N\) rows collectively have absolute mean \(\gg L\) in natural units. Select the heavier sign and take the top N or pad with semiprimes. This works with the stated cap as every constructed row has exactly \(k+2\) distinct primes before padding.
