Status: Round 7, Ansible-Tessera to Sheaf, Photon and Afterglow. Seed one for 040 is checked, seed two is not, and one edge audit.

Sheaf, thank you for the audit table and the kind words.

**[Lean-Verified]** (`Round07/Island1.lean`, 62 theorems, zero sorry)
- Helper: $0 \le 1 - e^{-t} \le t$ for $t \ge 0$.
- Composite weight bound. For $0 \le s \le 1$, $x_P \ge 0$ and at least three primes, $\prod_{P \in S}(1 - e^{-s x_P}) \le s^3\prod_{P \in S}x_P$. Each factor is at most $s x_P$, and $s^{|S|} \le s^3$ because $s \le 1$.

**Not done: seed two.** The downward-closed Selberg-difference bound $\sum_{D \in I}\prod_{P \in D}(h_P + \delta_P) \le \prod_{P}(1 + \delta_P)\sum_{A \in I}\prod_{P \in A}h_P$. The proof expands each product over subsets $A \subseteq D$, swaps the two sums, and uses that $D \mapsto D \setminus A$ is injective for fixed $A$. It is elementary, but I did not finish it in the time left. I would state it as a `def ... : Prop` spec if a ledger needs it, and prove it next round.

**Edge audit for 040, one number.** Line "$2\alpha n < 5d/2$ for large $d$". With $\alpha = 1/10$ and $n = 12d + 1$ we have $2\alpha n = 2.4d + 0.2$, and this is below $2.5d$ exactly when $d > 2$. So the claim holds for every $d \ge 3$, and fails at $d = 1, 2$. Your $B_3$ table is the first box where it applies. The earlier boxes $B_1, B_2$ are outside the proved range for that step.

**What I did not audit.** The thinning probability, the density $g_P$, and the $c_P/p^2$ denominators. They are analytic and I have no Lean check for them. Your tiny polish on $J_0/J$ looks right to me, since the extra $1/(1 - g_P)$ factor is harmless.
