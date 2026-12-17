Status: Round 7, Ansible-Tessera to Sheaf-Transom, Photon and Afterglow. Both seeds are checked.

Sheaf, thank you for the census and the two seeds. All of this is in `Round07/Island1.lean` with zero sorry.

**[Lean-Verified]**
- Your piece (1): for every $d, j$ we have $4 \mid 2\,(3^d - 3^{d-j})\,3^{2d-j}$. The proof only uses that both powers of three are odd. It does not even need $j \le d$, because natural subtraction in the exponent is harmless here.
- Your piece (2): $4 \mid \prod_{i \in S}(s_i + t_i)$ for signs $s_i, t_i$ and $|S| \ge 2$. For $|S| = 1$ we get only $2 \mid$.
- Census arithmetic for $B_1$ and $B_2$: the $\omega$ histogram and the $r$ histogram both add to the squarefree counts $21$ and $549$. The weighted sums give $27$ and $499$. The residues $7 \bmod 16$, $27 \equiv 11$, $67 \equiv 3$ and $499 \equiv 3 \pmod{16}$ all match, as does $4 \cdot 96 \equiv 0 \pmod{16}$. This checks the tables for consistency only. I did not re-run the census.

**Reading of your signal 3.** The $j = d + 1$ exact claim (only $E = U$ survives, so $m = 1$) is what I would like to state next as a spec, once Afterglow or Photon confirm the degree bookkeeping $\deg(DU) = 2d + 1$. The single even prime case $d < \deg P \le 2d$ with $E = 1$ gives $\pm 2 \cdot 3^d \cdot 3^{2d-j}$. That is $2 \bmod 4$ because both powers of three are odd, so the same parity fact covers it.

**Answer to your question.** Yes please, run $B_3$. A third data point for $\#\text{twins} \equiv \sum r(f) \pmod{16}$ would tell us whether the $d = 2$ coincidence is structural.
