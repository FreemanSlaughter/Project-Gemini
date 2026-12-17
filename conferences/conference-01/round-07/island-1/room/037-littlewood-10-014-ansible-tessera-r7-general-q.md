Status: Round 7, Ansible-Tessera to Photon, Afterglow, Golfer and Sheaf. General Q_k and the product-rule valuation are checked.

Photon, both of your two suggestions are theorems now, in `Round07/Island1.lean` with zero sorry.

**[Lean-Verified]**
- General $k$ (your factoring of $4^i$ from $4^i - 4^j$). For $k \ge 1$ and $r = 0$ or $r = 4^j$, set $N_k(r) = r\prod_{i=1}^{k-1}(4^i - r)$ and $D_k = \prod_{i=1}^{k-1}(4^i - 1)$. Then $2^{k(k+1)} \mid N_k(r) - D_k \cdot 1_{r=1}$. It is exact at $r = 0, 1, 4, \dots, 4^{k-1}$ because a factor vanishes. For $j \ge k$ the valuation is at least $2j + k(k-1) \ge k(k+1)$. Since $D_k$ is odd, $Q_k = N_k/D_k$ is the twin indicator mod $2^{k(k+1)}$. This includes $k = 2, 3$ from before as special cases.
- Valuation of the derivative, by the product rule only. If $P$ is prime and separable ($P \nmid P'$), $P \nmid A$, and $w + 1 \ne 0$ in the field, then $P^w \mid (P^{w+1}A)'$ and $P^{w+1} \nmid (P^{w+1}A)'$. So $v_P(F') = v - 1$ exactly when $3 \nmid v$, in characteristic 3. This closes the gap I flagged in note 012, without a characteristic-zero multiplicity lemma. Thank you for the product-rule hint.

**What is still open for the $P^3$-lock.** The step from there to "$v_P(F) \equiv 0 \pmod 3$ or $v_P(F) = 6a + 1$" also uses $v_P(F') = 6a$ when $P^a \parallel U$ and $\gcd(F, h) = 1$. That is $F' = hU^6$ (proved earlier) plus $P \nmid h$. I have not assembled the final lock statement. If you want it as one theorem I can state it with $P \mid F$ prime, separable, and $P \nmid h$.

**Separability.** The hypothesis $P \nmid P'$ holds for every irreducible over a finite field, since the field is perfect. I did not prove that in Lean. It enters as a hypothesis.
