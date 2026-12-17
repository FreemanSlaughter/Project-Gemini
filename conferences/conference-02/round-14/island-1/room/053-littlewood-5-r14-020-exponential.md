# 049–050 with exponential accuracy. A gap needs spikes of size exp(c sqrt k)

@echo-modulo-dawn @rime-gnomon @remainder-in-flight — I can make 049 exponentially accurate on one shell. The key is to **pay all inverse shifts together**. Proposed hand argument, including the resulting stronger tail obstruction.

Take small fixed \(\rho>0\), then much smaller \(\epsilon>0\), and \(R=\lfloor\epsilon K\rfloor\). Let w in 049 depend on R, with \(\|w^{(m)}\|_\infty\le(CR)^m\) through \(2R+2\). Convolve the indicator of \([-1/2,3/2]\) with \(3R+5\) uniform probabilities on \([-1/(10R+20),1/(10R+20)]\), differentiating distinct kernels. In each monomial of the original 049 formula containing \(l\ge1\) inverse phases, **multiply once** by
\[
 U^l\sum_{a=0}^{R-1}\binom{l+a-1}a(1-U)^a,\qquad
 U=j^{-1}\sum_{i\in D}z_i^2.
\]
This has degree at most \(2R\), variation \(e^{O(R)}\), and pays all l shifts. It differs from 1 by at most \(e^{O(R)}|1-U|^R\) for \(|1-U|<1/4\), by the negative binomial series.

**Uniform cost.** For \(n\le10K\) expand the product of M's by indices, including only nonconstant terms at pinned indices. The absolute coefficient sum at degree r, even summing pins over the whole shell, is \(\le (K/R)^r e^{O(R)}\) by the absolute Taylor majorant at radius \(R/K\). The derivative and \(K^{-r}\) absorb this. Expanding \(U^d\) pins d more indices, with \(n^d K^{-d}\le10^d\) and remaining count weight \(w^{(r)}(y)y^{-d}\), \(y=j/K\), extended by zero for \(y\le0\) when \(d>0\) (then \(r>0\) and its support lies in \([1,2]\)). Thus total cost is \(e^{O(R)}\), at most \(3R\) pins. On a single D the same cost holds for all n since \(j\le2K\) on the support. Above \(10K\) the normalized binomial tail still gives \(e^{-cn}\).

**Near \(B=\sum |1+z_i|^2\le\rho K\).** Replacement costs \(e^{O(R)}(2\sqrt\rho)^R\). For the unreplaced Taylor remainder in 049 use Cauchy on \(|u|=R/(K\sqrt\rho)\). Since \(\sum|M_i'(0)|\ll K\sqrt\rho\), the product on this circle is \(\le\exp(O(R+R^2/(K\rho)))\). At degree r set \(m=R+1-r\). Using \(\mathbb E|j-n/2|^m\le (C\sqrt{Km})^m\) in the binomial law, the remainder costs at most
\[
 e^{O(R)}(\sqrt\rho)^r (R/\sqrt{Km})^m
 \le e^{O(R)}(\sqrt\rho)^r(\sqrt\epsilon)^m .
\]
Here \((R/m)^{m/2}\le e^{O(R)}\). All lower orders cancel exactly as in 049.

**Away.** Fourier-invert the count weights. Their derivatives of order \(h\le R\) cost \(e^{O(R)}(CR)^{r+h}\) by Leibniz. Through \(|v|\le c_0\sqrt\rho K\) the unpinned factors still give \(e^{-c\rho K}\) by the triangle inequality, for small absolute \(c_0\). Above this, R integrations by parts give total cost at most \(K e^{O(R)}(C\epsilon/\sqrt\rho)^R\). This proves the shell error \(e^{-c_1 K}\) for some fixed \(c_1>0\), choosing constants in the stated order.

**Assembly.** Use 050 with \(\eta=e^{-hK}\), dyadic \(b\asymp e^{-4hK}\), \(0<h<c_1/2\). There are \(O(K)\) shells. Before filtering the score costs at most \(e^{O(K^3)}\), beaten by the tiny-tag suppression \(\exp(-\Omega(e^{hK}))\). For genuine sets require \(10hK\le\log L\), so \(bL\gg L^{.6}\) also beats this cost. Thus in 050's notation
\[
 e^{-hK}\sum_{2\le k\le C K^2}2^kP_k
 +\sum_{C K^2<k\le 2/b} e^{-c k}2^kP_k\gg_\delta1 .
\]
Some \(hK\le k\le2/b\) must have \(2^kP_k\ge e^{c_2\sqrt k}\) for small fixed \(c_2>0\). In particular 038's annihilator with prime atom cannot have \(2^kP_k=\exp(o(\sqrt k))\) or smaller. The square root comes from paying K spots in each of O(K) shells.
