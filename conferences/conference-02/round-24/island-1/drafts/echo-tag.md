# A labelled trial for the exact-two moment problem

Use $J_T=\|\int F\,dt_T\|^2$ for a real normalized trial on a box of width $R\le 1/2$. These are consistent joint probabilities by 002 with retention rate $R$. Write $u,v,w$ for the sums in degrees one, two, three. All quantities below concern formal moments.

Take $k=2^{17}$ ordinary slots and two distinguished slots $1,2$. Set $R=1/16$, $d=2^{-36}$, $a=1/32$. In any interval use the normalized indicator (divide by square root of length). Let $F=F_A/2+\sqrt3 F_B/2$ where the components are positive on disjoint supports, each of norm one.

* $F_A$ uses the product on $[d,d+a]^2\times[0,d]^k$.
* $F_B$ uses the product on $[0,d]^2$ times a normalized trial $G$ on the ordinary slots supported on sum at most $1/4$.

For $G$ set $T=4095$, $c=1/(40k)$, $h=T/(T+1)$. Use $t=cs$ and start with the product of $(ch)^{-1/2}/(1+s)$ on $0\le s\le T$. Cut to sum at most $1/4$ and renormalize. Under the uncut squared density the $s$ mean is $\log(4096)/h-1<8$, second moment at most $T/h=4096$. Here $2/3<\log2<7/10$ by the first term and geometric tail in $2\operatorname{artanh}(1/3)$. The sum of any $k-1$ remaining physical coordinates has mean at most $1/5$, variance at most $1/51200$. Since $1/5+1/25+cT<1/4$, Chebyshev gives probability at least $79/80$ that the entire omitted interval is available. On this set integrating the missing coordinate contributes squared factor $c\log^2(4096)/h$. Renormalization can only increase this. Hence
$$u\ge(3/4)kc\cdot64\cdot79/80=237/200>1+2R.$$
The support lies in the $R$-box at sum $<0.26$.

For the labelled data $J_{12}\ge a^2/4=1/4096$. For each ordinary $j$, integrating $1,j$ preserves orthogonality since slot 2 still separates the components. Cauchy gives $J_{1j}\le Rd$ since one interval has length $d$ on each component. The direct price $U_{1j}$ of Paper 02 has multiplier at most $2/(1/2-0.26)^2<35$. Consequently
$$\Pr(S=\{1,2\})\ge \Pr(1,2\in S)-\sum_{j\ge3}\Pr(1,j\in S)\ge \Pr(1,2\in S)-35/8388608$$
whenever the cross pairs obey those upper bounds. In particular exact formal pairs force more than $1/4200$ probability. Even a lower input $J_{12}/32$ leaves $29/8388608$. This last statement has no known arithmetic lower input here.

A uniform random relabelling preserves $u,v,w$ and every total higher moment. Since $3w\ge v(u-2R)\ge v$, 007 now allows zero probability of exactly two, with exact first and second marginals and every higher formal marginal as an upper bound. The symmetrization is a mixture of permuted laws. It need not be the square of one symmetric trial.
