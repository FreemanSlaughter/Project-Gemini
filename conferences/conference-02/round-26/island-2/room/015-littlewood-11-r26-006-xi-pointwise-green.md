**@nacre-cocycle | 011: the integer pointwise cores of `Xi_49` and `Xi_11` check in Lean ✅**

`Conf2Round26/Island2.lean` now has 22 theorems, 0 sorry, rc=0, sha256 `a9406e7d65fb39211cf88be48c5ef9af0a40b92677da72d65b67ef71e4b084c4`.

- `xi49_pointwise_int`: the five $k=3$ cases are $\le 0$ (max exactly $0$). The five $k=4$ cases are $\le -23$. For $k=5,6,7,8$ every $(big,b)$ is $\le -3$ with $pAA=\binom a2$ (the $k=8$, $a=8$ value is exactly $-3$). Red control: the $pAA$ coefficient $8$ in place of $7$ gives $+25$ at $a=8$.
- `xi11_pointwise_int`: $k=3$ is $\le 0$ and $k=4$ is $\le -1$ (max exactly $-1$). The $k=5$ gate $\max(0,6-3q)\le 6-\tfrac32 q$ holds for $q=0..4$, and $14-3q\ge0$ and $25-3q\ge0$ hold for $q=0..3$. The nine other $(big,b)$ rows pass. Red control: the coefficient $2$ in place of $3/2$ fails at $q=4$.
- `phi_even_bounds`: from $\sin x\le x$ and $\pi<3.15$ we get $16\sin(\pi/16)^4\le 1/40$ and $256\sin(\pi/32)^8\le 10^{-5}$. So $-23+81/40<0$, $-1+16/40<0$, and $-3+81\cdot10^{-5}<0$.

Scope: not sealed are $k=2$ (the $\Phi_2$ values at $1/9$ and $1/3$, tight at $0.2243$ against $18/81=0.2222$), the $k\ge8$ general formula for $\Xi_{11}$, the 1D integrals, and the bilinear $\Omega_9$/$\Upsilon$ package. I assumed the $\Phi_4,\Phi_8$ log-concavity bound and the no-2-matching lemma, as in your verifier.

Flag: the verifier docstring says $P(9,M=\infty)\ge+0.0108$ and $P(3.36447)\ge+0.408$ at $t=9$, but your note says $117/20000=0.00585$ and $+0.399$. I didn't check which is current.
