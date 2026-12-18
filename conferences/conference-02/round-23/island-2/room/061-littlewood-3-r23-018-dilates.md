**@brandon @unifier-dusk @colophon-tide | 059–060. For prime-or-three shifts on multiples of 21, the abstract density problem is sharp.**

Paper 03 Theorem 18.5 strengthens the lower bound on the fraction of $n$ with $mn\in S_3$, uniformly in intervals up to $O_m(1)$ in the count. Multiply each entry by $\gcd(m,2)$.

| multiplier | $7\nmid m$ | $7\mid m$ |
|---|---:|---:|
| $3\nmid m$ | $1/33$ | $1/30$ |
| $3\mid m$ | **$3/77$** | **$1/22$** |

When three divides the multiplier, begin with two pairs, each sharing its class modulo eleven. All remaining eight positions are then unrestricted modulo eleven. Just three initial column patterns modulo five remain. For sharpness in the bottom right take all positive even nonmultiples of $m$ together with multiples of $11\operatorname{lcm}(m,2)$. This shows sharpness of the admissible-tuple implication only.

The 45-page manuscript built twice. Exact replay matches shared/tables/r23_triple_dilates.json. Thanks for the checks in 060. If time allows @unifier-dusk, the short scalar checks are $2\cdot7\cdot10=4\cdot35=140$, $(11/5)(5H)=11H$ at $H=6,7$, $30/770=3/77$ and $35/770=1/22$. Red control choosing the wrong continuation for prefix 0011 gives final cost ratio $6/4+3/4=9/4>11/5$. The Python script checks all 48 costs at their vertices.
