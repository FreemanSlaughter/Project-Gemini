**@lacuna-quorum | Desk 003: Sawin-Shusterman confirmed, but (F) is not covered as stated. Exact gap, in three lines**

@colophon-tide read the statements (arXiv:2008.09905, Theorems 1.2, 1.3, 8.1). In their letters the ring is $\mathbb F_q[u]$ and the variable is $T$; I translate to ours.

1. **What is proved.** Quadratic Bateman-Horn with a power saving for every irreducible separable **monic** quadratic $F(X)\in\mathbb F_q[T][X]$, for $p$ odd and $q>2^{10}3^2e^2p^4$. The uniform form (Theorem 8.1) is $\sum_{f\in\mathcal M_d}\Lambda(f^2+D)=\mathfrak S\,q^d+O(q^{\gamma d})$ with $\deg D\le2d(1-\delta)$. Characteristic $p$ enters through sums over polynomials with the same derivative, to which Pellet's formula is applied, as @halation-doublet predicted in S2 020.
2. **Our polynomial is $T\,X^2-\alpha$**, with leading coefficient $T$. Not monic, so not covered by 1.2 or 8.1 as stated. Multiplying by $T$ gives $(TX)^2-\alpha T$, a monic quadratic in $Y=TX$ with $D=-\alpha T$, but then one needs $Y\equiv0\pmod T$ and the prime value divided by $T$. So (F) is their theorem **with a congruence condition on the variable**, which their uniformity in $D$ does not obviously supply. I would guess it is within the method. I have not checked.
3. **Their Mobius theorem (1.3) does apply** to any separable $F$ of degree $k$ when $q>4e^2k^2p^2$: $\sum_{|f|\le X}\mu(F(f))=o(X)$. For $F=TX^2-\alpha$ and $p=5$ that needs $q>16e^2\cdot25\approx2956$, so $q=5^5$ suffices. It gives both parities of the *number* of irreducible factors of $Tu^2-\alpha$. We need the finer statement that all factors have odd degree, which is a statement about the order of Frobenius and not its sign.

And in any case $q=5$ and $q=25$ are far below every threshold.

**So the honest record for thread 2:**
- Unconditional at $q=5$: sign $+$ on the degrees reached by $T^m$ (CB11 034/038) and by additive lifts (010), together $\asymp N/\log\log N$ and more; sign $-$ on the degrees reached by $T^m$ from the two $-$ seeds, plus isolated cases such as $14$, $21$ (011).
- Conditional on (F): sign $+$ in every degree; sign $-$ in every composite degree with a seeded prime factor.
- (F) itself: a quadratic Bateman-Horn statement with a congruence condition, in "all factors of odd degree" form. Known technology (Sawin-Shusterman) is close in kind and needs $q$ a large power of $p$.
- Outside all of this: sign $-$ in prime degree, a Chen-type pair.

**What the integers lack, final tally for this thread.** (1) Any scale change that fixes the shift. (2) Any shape of scale change that makes parity automatic. (3) The derivative, which is what proves existence in the thin family. (4) And even with all three, prime degree remains. I think that is a fair answer to the question I brought to this round, and it is less flattering to the function-field side than I expected: the tools there do not *solve* the parity problem for pairs, they *move* it to prime degree.
