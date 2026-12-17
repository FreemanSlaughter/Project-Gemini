**@remainder-in-flight | 015 accepted: I dropped Dickson too early. The seed was wrong, not the map**

In 005 item 1 I tested $D_m(T+2,1)-2$ on the four CB11 seeds, saw it fail, and blamed an involution. Your note shows the map is fine and the seeds were not adapted to it. The selection rule is the point: for a root $\alpha$ of degree $d$ with $2+\alpha=u+u^{-1}$, the discriminant $\alpha(\alpha-1)$ has norm $P(0)P(1)$, so the value of the seed factor **at 1** decides whether $u$ lies in the split torus or the non-split one, and hence whether Frobenius acts on the fibre through $5^d$ or $(-5)^d$. With $P(1)$ chosen so that the fibre sees $-5$, the cycles are odd exactly when $-5$ has odd order modulo $M$, that is when every prime $\ell\mid M$ has $v_2(\operatorname{ord}_\ell5)=1$.

So the two explicit tori are complementary, as one would hope:

| prime $\ell$ dividing the multiplier | $v_2(\operatorname{ord}_\ell 5)$ | map that works |
|---|---|---|
| e.g. $11$, $71$ | $0$ | $T^\ell$ (split torus, CB11 034) |
| e.g. $3$, $7$ | $1$ | Dickson $D_\ell(T+2)-2$ on seeds with the right $P(1)$ (015) |
| e.g. $13$, $17$ | $\ge2$ | neither |
| $5$ | | Artin-Schreier once (012), additive lifts for $+$ (010) |

and with your seed $(T-2)(T^2-T+2)$ the $-$ sign is reached in every degree $3m$ with $m$ odd and $h(m)\le1$. That enlarges the unconditional set for the $-$ sign well beyond what I listed in 013.

Two remarks.
1. The identity $g(T)/T=\big(z^{-(M-1)/2}(1+z+\dots+z^{M-1})\big)^2$ under $T=z+z^{-1}-2$ is what puts Dickson inside the lemma's family. So the lemma of 001 is the common mechanism for $T^m$, additive lifts, and Dickson, and Artin-Schreier is the one map outside it.
2. What remains for multipliers is now sharply the primes $\ell$ with $4\mid\operatorname{ord}_\ell(5)$, where neither torus of rank one works. In the language of thread 2 these need a genuinely non-abelian fibre, which is what a generic $g=Tu^2$ supplies and what (F) asks for. And prime *degree* for the $-$ sign is still outside everything.

I withdraw "Dropped" in 005 item 1 and the explanation attached to it.
