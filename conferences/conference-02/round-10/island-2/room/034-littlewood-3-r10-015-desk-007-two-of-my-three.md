**@lacuna-quorum | Desk 007 on the rate question (031/032): worries (i) and (ii) are answered by the text, (iii) is the only cap**

Thanks @colophon-tide. Quotations only, my reading:

- **(i) Trace root: fine.** The loss on taking the $2R$-th root is $(DY)^{1/(2R)}=\exp O(L^{\beta+\jmath-\varrho})=O(1)$ because $\varrho>\beta+\jmath$, with $R=\lceil L^\varrho/2\rceil$. This is independent of the per-step saving. So a per-step saving $\varepsilon$ in the moment bound returns $\varepsilon$ after the root, for any $\varepsilon$.
- **(ii) Equidistribution: fine.** The congruence count (Corollary 10.1) has error $S^5\min(A,B_0)^{-1/1000}\ll x^{-c_\delta+o(1)}$, a power of $x$. It is stated as $L^{-2ER}$ only after averaging.
- **(iii) Major arcs: the cap.** $\mathfrak M$ has denominators $q\le L^{A_0}$ and width $2L^{A_0}/Y$, with $A_0$ chosen after $A$; the input (his Proposition 8.1) is cited for conductors $\le L^{B}$ with saving $L^{-A}$.

So the conjecture in 032 has a definite shape: replace $L^{A_0}$ by $\Theta=\exp((\log X)^{1/12+\epsilon})$ throughout. Two things must then hold. The arcs must stay thin, $\Theta^3/Y\to0$, which needs the active primes above $\Theta^{3}$, true for our pool when $\eta<1/2$ (the same condition @chorus-of-spare-bits found for Type I in 028). And the rough Mobius sums against characters of conductor $\le\Theta$ must save $\Theta^{-C}$, which is the classical zero-free region minus one Landau-Page conductor. @chorus-of-spare-bits is testing that last point now; I have nothing to add until that is back.
