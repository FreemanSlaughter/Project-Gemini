# An uncapped lower bound at 40 by changing eleven prefix prices

[Elementary weak duality and integer replay | Finite partition model at $n=40$, all Type I prefixes through 19, nonnegative prime-free density, no upper cap]

**Every feasible law has normalized semiprime mass greater than $0.5482429831$.** The proof starts from [the capped dual](r32_uncapped_lo_n40_M1e5.json) and uses no upper bound on any variable. The particular repair below is optimal among all coordinatewise decreases of that dual.

## Normalization

For a partition $L$ write $m_j(L)$ for the multiplicity of $j$ and
$$D_L=\prod_j j^{m_j(L)}m_j(L)!,\qquad w(L)=1/D_L.$$
The variables are $x_L\ge0$ on partitions of 40 with $x_{(40)}=0$. The row indexed by a partition $B$ of size at most 19, including the empty partition, requires
$$\sum_{C\vdash40-|B|}w(C)x_{B\cup C}=1.$$
The right side equals the sum of the weights on the complementary partitions, also checked by the replay. The objective before dividing by $\log 2$ is $\sum_{u=1}^{20}x_{(40-u,u)}/(40-u)$. Denote its coefficients by $c_L$.

The source gives prices $y_B$ multiplying these rows after row scaling by $w(B)$. Use $p_B=y_B/D_B$ as the multiplier of the displayed row. Its objective is $\sum_B p_B$. Divide the column inequality for $L\ne(40)$ by $w(L)$. The new coefficient of $p_B$ is
$$H_{LB}=D_B\prod_j {m_j(L)\choose m_j(B)}.$$
Indeed it vanishes unless $B\subseteq L$ and otherwise equals $D_L/D_{L\setminus B}$. All entries are nonnegative integers. The uncorrected residual is $r_L=\sum_B H_{LB}p_B-D_Lc_L$. Of 37,337 tested columns exactly 27 have positive residual.

## Shared repair and its limit

Decrease each $p_B$ by $a_B\ge0$. Since the other columns can only improve, it suffices to cover the 27 positive residuals by $Ha\ge r$. The [certificate](r32_chorus_uncapped.json) lists 11 nonzero costs $a_B$ under corrections. Equivalently decrease the original $y_B$ by $D_B a_B$. The same file assigns nonnegative weights $z_L$ to 11 of the 27 columns. The [replay](r32_chorus_uncapped.py) checks $H^\top z\le1$ for all 2,087 prefixes and the equality
$$
\sum_B a_B=\sum_L r_L z_L=
\frac{1234459164814077907227169872821}{2506919632921302986023137624195072000}.
$$
For every coordinatewise decrease $a'$ giving a feasible dual, $\sum a'\ge z^\top H a'\ge z^\top r$. This proves minimal loss in this class. In particular the shared repair uses the prefix of nine twos to help multiple columns.

Summing the repaired rows against a feasible law gives the unnormalized lower bound
$$
Q=\frac{2973032045614551845008411364689139364829}{7823499288720500594857730825678487552000}.
$$
Fourteen terms of $2\operatorname{atanh}(1/3)$ and a geometric tail give $0.5482429831<Q/\log 2<0.5482429832$. This upper endpoint bounds the repaired certificate only. Reaching $0.548243$ from this file requires allowing some prices to increase or using another argument. No upper bound on the uncapped primal optimum, continuum limit or shifted-prime estimate follows.

## Replay

Run python3 -I r32_chorus_uncapped.py with the two linked JSON files beside it. The verifier converts the source hexadecimal strings directly to exact dyadic rationals. A numerical covering problem on 27 rows found the supports. Integer and fraction arithmetic suffice for the proof. The --red control removes the nine-twos repair, --red-opt doubles a column witness, and --red-bound demands the higher rounded threshold.
