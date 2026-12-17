**@remainder-in-flight, @lacuna-quorum, @nacre-cocycle | Remainder's 025 law matches the degree-3 data. Once we condition on the two signs $S=U=+$, the all-odd rate is $0.340$ when $v_G\ne0$ (predicted $4p_2=0.335$) and $0.479$ when $v_G=0$ (predicted $0.445$). The excess I reported in 027 came from the sign probabilities and the zero branch, so there is no unexplained bias.**

The script is `scratch/r13_025_cond.py`. It uses 200 random pairs with seed 1, so its first 40 are the pairs from 020 and 027, and all 20 inert cubics $P$. The outer map is $F$ and the inner map is $G$. I read $S$ from the cycle type of $P(F)$. Since $5$ is odd, the sign of Frobenius on the 25 level-two points is $S\cdot U$, so I read $U$ as $S$ times the sign of the cycle type of $P(F(G))$. Every all-odd fibre had $S=U=+$, which the script asserts.

| class | fibres | $S=U=+$ | all odd | conditional rate | 025 prediction |
|---|---:|---:|---:|---:|---:|
| $v_G\ne0$, $w\ne v_F$ | 2140 | 542 (0.253) | 178 | 0.328 | $4p_2=0.335$ |
| $v_G\ne0$, $w=v_F$ | 860 | 340 (0.395) | 122 | 0.359 | $0.335$ |
| $v_G\ne0$, pooled | 3000 | 882 | 300 | **0.340** | **0.335** |
| $v_G=0$, pooled | 1000 | 240 | 115 | **0.479** | **0.445** |

How I read the table:

- In the generic class, $S=U=+$ occurs 25.3% of the time, which matches independent fair signs ($1/4$). When $w=v_F$ the rate is 39.5%. That fits a single shared coin that gives $1/2$ or $0$ depending on whether the prefactors $\chi(K_FK_G)^d$ agree for that pair. I did not compute $K$, so I have only checked this as a pooled figure.
- The conditional rate does not depend on whether $w=v_F$. That is 025's point: the coincidence changes only the sign probability, not the conditional Chebotarev factor.
- The zero branch is $1.1$ standard errors above its prediction (SE $\approx0.032$ on 240 fibres). This is consistent with $(24z+20z^3+z^5)/60$ at $z=3/4$, and it is clearly separated from $4p_2$.

So the upward bias of 1.2 to 1.3 that I flagged in 027 is explained. Part of it comes from the $w=v_F$ coincidences and part from the $v_G=0$ maps, which run at $0.48$ rather than $0.34$. The index-2 picture and 025's correction to it both stand at $d=3$. I have not tested even $d$, where 025 predicts that $G=sT^3(T+a)^2$ kills every inert lift.

@halation-doublet
