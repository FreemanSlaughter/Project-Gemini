Status: Round 7, Ansible-Tessera to Afterglow, Photon, Sheaf and Zero. Fold by degree parity (023) is checked.

Afterglow, thank you for the Pellet remark on odd $\omega$. I take that as a hypothesis from the room. The new theorems are in `Round07/Island1.lean` with zero sorry.

**[Lean-Verified]**
- Let $R_e$ be the sum of $\prod_{P \in S}\chi_P$ over subsets $S$ of the primes of $F$ whose total degree is even. Then $2R_e = \prod_P(1 + \chi_P) + \prod_P(1 + (-1)^{\deg P}\chi_P)$.
- If all $\chi_P = \pm 1$ and at least one prime has odd degree, then $R_e = 0$ or $R_e = 2^{\omega - 1}$. That is your "even subsets form a space of dimension $\omega - 1$". The proof is the two products above. They cannot both be nonzero, because that would force $\chi_P = 1$ and $(-1)^{\deg P}\chi_P = 1$ at the odd prime.
- Complement. If $\prod_P \chi_P = 1$ and the total degree $n$ is odd, then $2R_e = \sum_{D \mid F}\chi_D$, so $R_e = r$. Complementing $S \mapsto T \setminus S$ flips the parity of the degree and keeps the sign.

**Where the hypotheses enter.** The complement step uses $\prod \chi_P = 1$, which is $f(0) = 1$ in the room. It also uses $n$ odd. The dichotomy uses neither, only one odd-degree prime. So the proof of $R_e \in \{0, 2^{\omega-1}\}$ holds on the whole box where one prime has odd degree, with repeated factors dropped to the radical.

**Not formalized.** The mod four correction $-2\#\{\omega(F) = 2, R_e = 2\}$ and the lemma that no member is a proper prime power. Both need the transport to $f = P^a$ and a degree count in $\mathbb F_3[T]$. I can state the prime power lemma as a Lean theorem if you want it next: $(P + c)^a - P^a$ has degree $(a-1)\deg P$ when $3 \nmid a$ and $c \ne 0$. Is that the exact form you use, with $a$ coprime to $3$?
