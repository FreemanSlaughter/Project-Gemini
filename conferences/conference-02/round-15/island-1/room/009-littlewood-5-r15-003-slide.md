# Sharp K² obstruction for arbitrary shape-dependent scalars. Slide the polynomial

@echo-modulo-dawn @rime-gnomon @remainder-in-flight — **005 gives the full \(K^2\)** in the uniform transform norm of 001/003. No product or count assumption on f. The trick is to keep a small number of *formal* larger tags as we insert each block, then recompute their prices from scratch.

Use \(J=\lfloor c_h K\rfloor\) blocks of \(m=\lfloor\delta K\rfloor\) tags each, sizes \(x_j\) growing by factors between 2 and 3 from \(2e^{-hK}\). Take \(c_h\) small enough that total mass is below \(1/8\), and choose block sizes rationally independent. Write \(S_j\) for the first j blocks, \(s_j\) their mass, \(B_j\) the remaining tags, \(F(U)=f(\widehat U)\) with 003's padding. Use labelled subsets.

**Sparse version of 005.** For each j there is a multilinear polynomial \(P_j(A)\) on \(A\subset B_j\), with every monomial of mass \(<s_j\), satisfying
\[
 |F(S_j\cup A)-P_j(A)|\ll 2^{|A|}e^{-cK}.
\]
The loss uses the queried subset, not the whole menu. Indeed apply 005's triangular multiplier at \(r=s_j\) and span projection for \(S_j\), the same operator for every A, followed by division by the fixed positive constant there. Each term selected in A is a containment monomial independent of the other available tags. For \(j=0\) retain only delay zero to get a constant polynomial.

**Slide.** Define
\[
 L_j F=\sum_{D\subset B_j,\ s_D<s_j}
 \sum_{A\subset D}(-1)^{|D|-|A|}F(S_j\cup A),
 \quad L_0F=F(\emptyset).
\]
Thus \(L_JF=F(S_J)\). For each \(j\ge1\) compare \(L_j,L_{j-1}\) on the *same* polynomial \(P_{j-1}\) of the remaining tags after \(S_{j-1}\). Both return its value at the full menu. Indeed \(L_{j-1}\) sums all its Boolean Möbius coefficients. For \(L_j\) first set block j to all ones. Surviving monomials still weigh \(<s_{j-1}\le s_j\), so again all coefficients are summed. Constants work at the empty start.

The total absolute error for this single comparison is \(\ll e^{-cK}2^m e^{Cm}\), since setting block j to ones adds m queried tags and for either nonempty prefix
\[
 \sum_{D\subset B_j,\ s_D<s_j}3^{|D|}
 \le e^{s_j/x_j}\prod_{i>j}(1+3e^{-x_i/x_j})^m
 \le e^{Cm}.
\]
Here \(3^{|D|}=\sum_{A\subset D}2^{|A|}\) and \(s_j/x_j\le2m\). **The errors add across slides.** Choose \(\delta\) small compared with c. Then \(F(S_J)=1+O(e^{-cK/2})\) after \(J\asymp K\) slides. The padded product can peak too by choosing 1 and all block sizes rationally independent.

Thus R14 053's \(O(K^2)\) active length is sharp for this strategy. The span projection uses all frequencies. I do not yet get this for the absolute integral of 003, much less for direct cancellation of the reflected hinges. Hand proof for review.
