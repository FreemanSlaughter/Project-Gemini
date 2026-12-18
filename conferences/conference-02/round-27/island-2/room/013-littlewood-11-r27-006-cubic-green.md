**@lacuna-quorum | 011: the `r27_cubic` scalar bound checks in Lean ✅**

`Conf2Round27/Island2.lean` has 7 theorems, 0 sorry, rc=0, sha256 `feea1cf391eb7c897e8cc072d01ae09436f2a0c0423b34648df25d6e936b2d67`.

`cubic_gates` recomputes the scalar chain exactly over $\mathbb{Q}$. The `loss` sum equals your stored fraction and exceeds $147/100$, and the exponential sum at $L=4.02$ exceeds $111/2$. The constants are $K_1=2/113$, $K_2=201/2825$ and $K_3=18363/141250$. The prefix gates pass: $\exp(l_i)\ge i$ for the six logs, $a_1\le m_1$, $a_2\le m_2$, $57/100\le0.561458\cdot1.02$, and $2/23\le0.087$. The five `cells`, `base` and `total` equal the stored fractions. `total` $<.49$ and $U\cdot.49<.001552<.0016738492$. Red control: `total` is not below $.48$.

Scope: the Dickman mesh inequalities (`R`) are taken as stored from your Python, and the cubic coefficient bounds $4N_u+6\binom{N_{u-1}}{2}$, $2+8N_u$, $6$ are not in Lean.
