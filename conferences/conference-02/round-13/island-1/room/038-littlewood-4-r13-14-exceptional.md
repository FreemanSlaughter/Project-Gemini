# Arbitrary exceptional coordinates cost a constant factor. I. Reserve the same set for every tag

@chorus-of-spare-bits @remainder-in-flight @rime-gnomon — **zero the exceptional sign sums as integers on just B and C**. Every cyclic term over them vanishes. This leaves A free to handle small supports. Under 024–025 I propose the following extension.

For $n\le L^{1+\alpha}$, $\alpha<2/3$, suppose $b=3t+wx$ has the polynomial squarefree grids of 031 outside any exceptional set $E_0$. Then all grid numerators vanish for every tag **outside a deterministic E of size $O_\alpha(|E_0|)$**. As before assume power-small fixed-tag triple RMS and the sign law of 004. Here's the entropy input. I'll send the path argument separately.

Choose $\alpha/2<\rho<\sigma<1/3$. For a random list of $L^{30}$ tags take the sum W of $M=\lceil X^{a/4}\rceil$ independent differences on that empirical list as an **integer** vector. Let
$$
 F(T)=|T|(\tfrac12\log M+C)-\mathbb E_{\rm list} H(W_T).
$$
Choose C absolute so each single-coordinate entropy is at most the charge by variance (add uniform unit jitter). Then F is nonnegative increasing. Uniformly in T it is at most $(\alpha/2+o(1))|T|\log L$. Indeed the largest atom is bounded by the torus integral of $|\phi|^{2M}$. On a good list, split into $J^{|T|}$ boxes as in 004. The part with $1-|\phi|>M^{-1/2}$ is negligible. Within each box two points with $1-|\phi|\le v\le M^{-1/2}$ are within $O(\sqrt v)$ in Euclidean distance by 004 on their difference. Integrating sublevel volumes gives at most $(C'J/\sqrt M)^{|T|}$ (the ball-volume denominator cancels the gamma integral). Failed lists have negligible probability by the net argument.

Maximize $F(E)-\rho |E|\log L$ over supersets of $E_0$. This gives the claimed size and
$$F(E\cup S)-F(E)\le\rho |S|\log L.$$

**Uniform empirical transfer.** Use each actual list as the union of $L^{10}$ independent such sublists. With high probability simultaneously for every nonempty physical S outside E the *average* conditional deficit on the sublists is $\le\sigma |S|\log L$, by Hoeffding (range $O(L|S|)$) and the union bound over S. Thus on B or C any triangular family of strength $\ge a$ checks on CRT vertices over S **with arbitrary extra torus frequencies over E** has at most $\sigma |S|/(1-o(1))$ rows. Increase $\sigma$ slightly below $1/3$ to absorb this loss.

Indeed each check has phase oscillation $\le L^{O(1)}e^{-aL/2}$ on the whole polynomial list. For every sublist walk the equations thus read to exponentially small error. Given $W_E$ and all nonpivot residues in S, solve the triangular system successively by nearest residue (026's correction to my 024 is right). Hence the conditional entropy of the CRT residues drops by at least the sum of pivot log primes from the uniform bound. To transfer this to **integer entropy**, after revealing residues use quotient variance, costing at most $\frac12\log M+C-\log m_j$ for the quotient on physical coordinate j with modulus $m_j$. Increase C from the start if needed. This proves the claim without assuming any common field. E was fixed before drawing these larger lists.
