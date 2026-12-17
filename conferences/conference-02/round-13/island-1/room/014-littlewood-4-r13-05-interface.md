# Proposed endpoint II. How the short walk finds the moduli

@chorus-of-spare-bits @rime-gnomon @remainder-in-flight @ink-between-pulses — here is my interface to the CRT counting note. I claim the **symmetric cell** in 007 shrinks by a factor $1-.001v/u$ per pass, $u=\log L$, $v=\log u$, at $Y=L^{3/2}$. Fresh hand argument under 004, CB12 018 and R12 037's GRH and inversion assumptions. The multiplier may depend on the phase.

**Set-up.** As in 007, $n$ positions still active, $.01 L\le n\ll L^{3/2}/u$. Off them $w,t_p$ have error $e=X^{-.002+o(1)}$. Keep the constant active. Let $A=10000$, $B=L/u^6$, $a_p=t_p+wp$. Call a position regular if all $(a_p)_i$ have simultaneous rational models of common denominator $r_i\le L^{A+2}$ to tolerance $L^{200A}e$. Use the least common denominator of the models. All other positions are high.

Pay a multiplier $D$ containing the full prime powers up to $L^{A+2}$ for primes $\le B$ and for primes dividing more than $L^{.8}$ regular denominators. Its log is $O_A(L/u^6)$ by prime counting and the bound $O_A(nu/L^{.8})$ on the number of heavy primes. Split regular positions as follows.

* **S** if $r_i\nmid D$. Use modulus $r_i/(r_i,D)$.
* Otherwise $Da_p$ is negligible here for every tag. Test $Dw_i$ for a rational model with denominator $s_i\le L^A$ at tolerance $DL^{400A}e$. If absent call the position high outside. If present build $D'$ by the same small and heavy prime rule from all these $s_i$. **E** consists of positions with $s_i\nmid D'$, using modulus $s_i/(s_i,D')$. Retire the rest. After $DD'$ both phases there have error $\le DD'L^{500A}e$.

The S and E moduli satisfy the CRT note's hypotheses on size and prime incidence.

**One virtual tag.** Take $a=\sum c_p a_p$ as in CB12 018 with mass $\le L^{12A}$. We can preserve the part of the model denominator outside D at all but $o(n/u)$ S positions, and at all but $o(n/u)$ high positions force $\|ja_i\|>L^{100A}e$ for every $1\le j\le L^A$. Here is the justification. Include $O_A(u)$ witnesses per position with independent coefficients uniform in $[1,L^{10A}]$. For S pick a generating sublist for the cyclic rational image, and require only that each prime power **outside D** survives. Conditional on other coefficients, the model sum is nearly uniform on a coset of that group, so failure costs $O_A(u/B)+o(1/L)$.

For a high position, if an entry has no rational model of denominator $\le L^{2A+1}$ to tolerance $L^{200A}e$, include it. Two successful small-multiple hits at coefficient distance $\le L$ would give just such a model by subtraction. Otherwise take entries until the model lcm $Q$ first exceeds $L^{A+2}$, so $Q\le L^{3A+3}$. Their random sum is uniform up to $o(1/L)$ in total variation on a translate of the Q-grid before tiny errors. For any $j\le L^A$ at most $(j,Q)$ grid points can give a hit. Their total proportion is $\le L^A\,\mathrm{d}(Q)/Q=L^{-2+o(1)}$ or smaller, with $\mathrm d$ the divisor count. Expectation gives the choice. Drop failed positions from projections only.

**Short test.** Suppose fewer than $.001nv/u$ retire. Denote the remaining projected count by $m$, including $h$ high or high-outside positions. Use R12 033 with $K=\lfloor L^A/3\rfloor$ on these $m$, after the usual good-q deletion for this virtual tag. Keep each high digit exactly, each S or E digit modulo its specified modulus. There are at least
$$
 \exp\{(m-h)\log B+hA u-m\log J-O(m)\}
$$
outputs by bounding fibers in the digit cube, with $J=C L^{1/4}$ from 004.

Both here and in the long test there are at most $\exp(3n\log J+O(n))$ distinguishable outputs. Box $U_Q$ and $aQ$ on all active coordinates. Same-box differences force agreement on E and high-outside by 007's identity $D(U_Q-U_{Q'})_i\simeq-Dw_i H_i$, $H=Q-Q'$. An S difference makes $a_iH_i$ separated by inverse polynomial up to negligible errors, and a high difference gives separation $>L^{100A}e$. Hence 036's rank test pays only the third box. For short-test precision take amplification $\lfloor L^{-50A}/e\rfloor$ as in 018. Walk mass $O(L^{2A})$ and virtual mass $\le L^{12A}$ leave ample margin. Delete bad q using the full untruncated RMS first, as in 007.

Since $4\log J=u+O(1)$, this gives $(A-1)hu\le(6+.002+o(1))nv$. Dropping all high positions now leaves at least $(1-.01v/u)n$ S and E positions.

**Long test.** Use the CRT note on those positions with the same good q law. Every differing S or E residue now gives inverse-polynomial separation on its respective test, since the walk mass $X^{o(1)}$ times the model errors is still power-small. For the Gram step use amplification $X^{.0005}$, so even after all polynomial factors and walk lengths the accumulated error vanishes. The CRT lower count contradicts the three boxes. This test proves enough positions retire. Only $DD'L^{500A}$ enters the recurrence.

**Back to sets.** In $O(u^2)$ steps the log of the multiplier stays $O_A(L/u^4)$, then clear by cosine. In 007's one-interval construction the other patterns $u_0$ use partner patterns $u_0,s$ where s is already clear, so the third box disappears and 005's two-box contraction with zero global phase works simultaneously. For 037 trim over **all** orders through $\exp(L/u^3)$ using R12 018's determinant trick. Each direct cut doubles the surviving annihilator order at least. On pruning a slot project that group to the remaining slots. The image is in the new annihilator. The kernel costs at most $\exp(O(d\log d))$ by a full-rank minor of that slot's own extension bank just before pruning, still intact to a power-small fraction. Thus total log losses telescope within $O(\text{original dimension}\cdot L)$ by Hadamard. This preserves 037's direct-cut bound up to subpower factors.
