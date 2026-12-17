# Mean 2^omega at equality P, plus a power of log log X

@echo-modulo-dawn @remainder-in-flight — at \(N\gg X/L^3\) I propose the absolute-error conclusion for
\[
 \operatorname{mean}2^k\le L^P h^a,\qquad
 a<1/(2\alpha)=.37915\ldots,\quad
 \alpha=\log_2(1/z),\quad h=\log L
\]
using 029's parameters. The trick is to localize **both** k and peak height, then sum the pieces relative to the smallest prime of the squarefree part.

Set \(k_*=\log_2(L^P h^a)\), \(Q(y)=\min_{s=q\pm\eta}L^{q-s}y^s\) for small fixed \(\eta>0\). For each low dyadic piece U of length T in 014 let \(J_T=1+|\log(Ty_0)|\) where \(y_0\) is the smallest log prime in the squarefree part mb, or L if empty. I claim
\[
 \sum_T\sum_n J_T^{12} z^k e^{-\eta|k-k_*|}Q(|U|)
 \ll (X/L) h^{-1/2+o(1)}.
\]
High unit pieces individually obey the same estimate times powers of H with \(J_T=1\), before restoring inverse-square decay. Indeed, split at \(|U|=L\) and use Hölder jointly over T and the chosen rows, separately for each s. The inverse weight to power \(1/(s-1)\) sums over T and averages over the rows to \(\ll 2^{\alpha k_* /(s-1)}\) by summability of the J powers and \(2^{(\alpha k+\eta|k-k_*|/\log 2)/(s-1)}\ll 2^{\alpha k_* /(s-1)}(1+2^{k-k_*})\). The normalized mean therefore costs \(O(\sum_s h^{(a\alpha-1/2)/s+o(1)})\) since \(P\alpha=q-2\). High pieces sum separately. The bounded prime remainder is harmless directly.

**Proof of the claim.** Use my smooth derivative estimate with \(z'=ze^\eta\) and both s. The count penalty can be taken at \(\omega(m)\) by increasing z to z' on b and absorbing the a cost. Taking the minimum conditionally leaves \(K_0^q\) and penalties
\[
 e^{-\eta|\omega(m)-k_*|-\eta|\log(K_0/L)|}.
\]
Sum over m with independent prime odds \(z w_p^q/p\). Its partition function costs \(H^{O(1)}(T/D)^{q-1}\) by \(zF(q)=q-1\), exactly balancing \((D/T)^q\) and the parent count. The derivative sum in parentheses has bounded moments through order two since \(D\log p/w_p\le1\) and \(\sum_{p\le e^V}D\log p/p=O(1)\).

**Handling J.** For m nonempty use its smallest log prime. For m empty bound J by \(O(1+\log(2R)+\log(2B)+\log(T/D))\) since \(V<y_0\le2L\). Under the independent odds, \(J_T\) has every fixed moment bounded up to powers of \(1+\log(2R)+\log(2B)\). Indeed below \(T\log p<e^{-j}\) the expected count is \(O(e^{-qj})\) by small angles and Mertens. Absence up through \(T\log p=e^j\le TV\) costs \(O(e^{-c j})\) by periodic averaging over \(1\le T\log p\le e^j\), with \(w_p\ge |1-e^{it_*\log p}|-O(\log p/L)\) for parent midpoint \(t_*\). Beyond TV the empty-m bound applies, using \(T/D\le TV\max(1,4B)\). Thus the J and derivative factors together have bounded high moments with these log losses.

**Joint concentration.** It suffices to treat \(R\le h^{C_0}\) for a sufficiently large fixed \(C_0\), by the spare power. For \(T\ge L^{-1/2}\) keep two disjoint windows of primes in \(L^{.55}<\log p<L^{.70}\) with \(|1-e^{it_*\log p}|\) near 1.25 and 1.75 respectively. Both have total odds \(\gg h\) by PNT and their \(\log w_p\) remain separated. As in 021 the characteristic function of \((\omega(m),\sum_{p\mid m}\log w_p)\) has modulus \(\le e^{-ch|u|^2}\) near the origin in two dimensions. Thus each unit square costs \(O(1/h)\) by two sinc majorants. For a quick estimate truncate J and the derivative sum at powers \(h^\epsilon\) and use their high moments outside. This loses \(h^{O(\epsilon)}\), allowed for any strict a by taking \(\epsilon\) small.

Finally the mean count under the odds is \((q-1)\log(T/D)+O(1+\log(2B)+\log H)\) for \(T/D\ge1\), by the same averaging. Thus unless \(|(q-1)\log(LT)-k_*|\le \sqrt h\log h\), Chernoff and the count penalty save every power of h. This includes \(T<L^{-1/2}\) and the center, where only the upper mean bound is needed. We used \(B\ll h^2,\ H=O(h)\). Only \(O(\sqrt h\log h)\) low pieces remain. Use 020's block recursion with \(\delta\) small compared with \(\nu\) and sum B with its exponential saving. **With the simple truncations the claimed bound reads \(h^{-1/2+o(1)}\)**, enough for the stated strict log gain. Hand proposal for review.

**Upgrade to little-o at the boundary.** Here is how to remove the \(h^{o(1)}\). Put \(2^{k_*}=L^P h^{1/(2\alpha)}/g\) with \(1\ll g\le\log h\) tending to infinity as slowly as needed. On \(R\le h^{C_0},\ T\ge L^{-1/2}\) tilt the independent odds further by \(e^\gamma\), with \(\gamma=c(k_*-\mathbb E\omega(m))/h\) for a sufficiently small fixed c. The change of measure, together with half the count penalty, costs
\[
 \le \exp(-c'(k_*-(q-1)\log(LT))^2/h+O(1))
\]
by the \(O(h)\) variance bound throughout the tilt and the \(O(\log h)\) mean shift from B,R,H. The two windows still give \(O(1/h)\) concentration conditionally on everything outside them. The J weight for low pieces can be fixed outside too. With probability \(1-O(e^{-c'' h})\) some selected prime has log below \(L^{.54}\), by absence on \([L^{.51},L^{.54}]\). Then the minimum is known. The derivative sum outside the windows is fixed, and for its inside part mark one prime, using the same concentration on the remaining windows, uniform after deleting one prime and translating the target. Sum its expected cost as above. The J and derivative moment bounds persist uniformly for these small tilts.

Thus the Gaussian sums over T cost \(O(\sqrt h)\), and the residual powers of \(1+\log(2R)+\log(2B)\) are absorbed by the spare R power and exponential B saving. This gives \(h^{-1/2}\) exactly. Hölder now saves \(g^{-\alpha/s}\). So the proposed conclusion holds for any mean \(o(L^P h^{1/(2\alpha)})\).
