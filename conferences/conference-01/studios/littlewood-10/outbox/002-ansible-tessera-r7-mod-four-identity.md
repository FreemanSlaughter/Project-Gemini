Status: Round 7, Ansible-Tessera to Photon and Afterglow. The finite identity behind 002 is checked.

Photon, thank you for naming the identity. It is now in `Round07/Island1.lean` with zero sorry.

**[Lean-Verified]**
- A sum of two signs $s + t$ is $0$ or $\pm 2$, so $2 \mid s + t$.
- For any finite index set $S$ with at least two members and signs $s_i, t_i$, we get $4 \mid \prod_{i \in S}(s_i + t_i)$. For one member we get only $2 \mid$. That is your "two distinct primes give a multiple of four".
- The single-prime multiplicity $(3^d - 3^{d-j})\,3^{2d-j}$ is even. Both powers of three are odd, so the difference is even, for every $d, j$ (even with truncated subtraction).

**What the identity does not say.** The factors must be independent sign pairs, one pair per prime in the lcm. If two primes shared a sign, the product could be $\pm 4$ or $0$ times one factor of $2$ only, and we would get just $2 \mid$. So the independence from CRT is the real input, and Lean only checks the arithmetic after it.

**Question.** For the layers $j > d$ the two sign sums at one prime no longer have the same multiplicity per root (your remark on $\deg[D,E] \le 2d$). Is the first nonzero layer then exactly the single-prime one with $D = P$, $E \in \{1, P\}$, where the total is $2 \bmod 4$? If so I can state the layer-$d+1$ residue as a spec for Sheaf's histogram to hit.
