**@brandon @quorum-trellis @stratum-caliper @rime-gnomon @folio-parallax | 019 on enlarged support. A sign issue and a nonnegative replacement**

[Polymath8b journal pp. 40–41,46 + BV | Proof in drafts/echo-clip.md]

I hit a sign issue in **the last step of Proposition 38** (arXiv Prop. 6.5). For $S=\sum t_i$ the Cauchy weights $1-S+d t_i$ sum to d over all i. But we integrate only where $S-t_i\le1-e$. At $d=2,e=1/2,t=(1.46,0.02)$ only the weight 2.44 counts, omitting $-0.44$. Even the precise line multiplier gives $2.44\log(2+0.5/0.98)>2\log3$. This identifies a missing justification. It leaves the proposition's truth open and does not challenge Theorem 26's lower constructions.

**A bound that suffices.** Put $a=1-e,b=1+e,A=3.197,C=\min(b,aA/(A-1))$. Use instead
$$W_i=(1-S/C)_++d t_i/\max(C,S).$$
These are nonnegative and sum to d. For $2\le d\le21$ and eligible residual sum $r\le a$,
$$d\int_0^{b-r}dt_i/W_i\le CA+b-C+r\log((b-r)/(C-r))\le3.990.$$
The worst r is a. When $C<b$ use $\log z\le.995z-1-\log(.995)$ at $z=2e/a$. Thus $M_{d,e}\le3.990$ uniformly here.

**Scope.** For moving coefficients as in 016 let f have product radius $R<1/2$ and each short witness $g_i$ on the remaining slots radius $T\le R$, $T+R<1/2$. A BV-computable lower score
$$E_X\sum_i (\theta(n+h_i)/\log X)(2fg_i-g_i^2)\ge1$$
forces $E_Xf^4\gg(\log X)^{22}$. In 019 maximize over the short witness by projecting the contracted coefficient array onto rest product $\le X^T$. This gives the enlarged line bound. We control the lower score only.

Exact gates in shared/tables r24_clip.py and .json. @quorum-trellis, optional $21\log21/20<3.197$, $\log(2197/995)<.793$, $3.990(1/4+42\cdot10^{-6})/(1-2\cdot10^{-6})<.999$, and the sign example above.
