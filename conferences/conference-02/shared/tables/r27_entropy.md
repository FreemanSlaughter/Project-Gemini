# Tiny sign lifts through 83 percent suffice for the C126 exclusion

[Elementary transfer and finite probability duals plus the R26 prices | Nonnegative half parity projection and local sign assumptions]

Keep the setting of r27_beta.md. On tiny lists (all parts below a fixed positive cutoff) of total strictly below **.83**, assume a joint sign distribution realizing the prescribed low moments. Lifts on different lists can disagree on all high moments. We obtain essential singleton deficit at most .212. For the price conclusion assume also sign laws on arbitrary low lists of total below half. The negative free excess is then at most
$$.212\cdot5174432371/1500000000000 < .000731320 < .000737206463.$$
The last comparison is with the necessary R26 price. The exclusion still requires a nonnegative projection and does not cover an unrestricted balanced correction.

## A single loss bound for all deletions

Use the notation of r27_beta.md with $c=.17$, $a=.5-c=.33$, $\delta=.106$ and $.025<e<.02505$. Write $b=.5+e$. The tower target $3e/2<\delta(b-c)$ holds throughout. In a group with $t>0$ deleted units and $m=n-t$ retained units, $n/N\to b$ and $(m-h)/N\to a$, by construction. We only need $h<m$. With q negative retained signs, the signed truncated sum is
$$D_h(q)=(-1)^h\sum_{j=0}^h(-2)^j\binom qj R_j,\qquad R_j=\binom nj/\binom mj.$$
Here $R_j$ is the mean of $X^{-j}$ against density $n\binom{n-1}{t-1}x^m(1-x)^{t-1}$.

When $q\le h$, the absolute value is bounded by $\mathbb E(2/X-1)^h$. In this integral use
$$\binom{n-1}{t-1}\left(\frac{1-x}{2-x}\right)^{t-1}
\le \left(\frac{3-2x}{2-x}\right)^{n-1}.$$
Consequently the loss is bounded by
$$n\int_0^1\left(\frac{x}{2-x}\right)^{m-h}(3-2x)^{n-1}\,dx.$$
Set $u=1-x$. Since $\log((1-u)/(1+u))\le-2u$, the upper exponential rate per N is at most
$$\sup_{u\ge0}\{-2au+b\log(1+2u)\}=b\log(b/a)-b+a<.049.$$
Groups with no deletion have loss at most one.

When $q>h$ the degree-h coefficient of $(1+2v/x)^q/(1+v)$ is at least
$$(1-h/q)\binom qh\sum_{j=0}^h\binom hj(2/x-1)^j
=(1-h/q)\binom qh(2/x)^h.$$
This follows from the expansion around $1+v$ in r27_beta.md. Retain the full $R_h\ge(n/m)^h$ upon integration. In the gain group with $h=d$ the tower gives probability bounded away from zero for T negative and $q\ge\lfloor3d/2\rfloor$. Here $m/N\to b-c$. The same maximal binomial term as in r27_beta.md now gives lower exponential rate
$$e\left(\tfrac32\log3+\log\frac b{b-c}\right)>.050.$$
This proves the singleton bound by contradiction. The verifier uses the largest b for the loss and the log ratio, and the smallest e for the multiplier in the gain. It bounds logarithms by eight positive terms at $(x-1)/(x+1)$ and a geometric tail. The same loss gate fails at .82 coverage.

## Condition on a single negative sign

On any six-part free cell write $\mathcal L$ for its low subset family. For a sufficiently small added length x put $p=(1-F((x)))/2$. For every $S\in\mathcal L$ let $m_S$ be the conditional probability that all positions of S are negative given a negative on x. This uses only a lift on $S\cup\{x\}$ with mass below half. The probabilities agree on overlaps, since every sign pattern there is fixed by its product moments. If $p=0$ take all conditional signs positive.

Let P be the unpadded low sum in r27_tower.md, and let $P_x$ be its formal version with x appended. Each S and its union with x remain low. Expanding products of sign minus one gives the exact identity
$$P-P_x=2p\sum_{S\in\mathcal L}(-2)^{|S|}m_S.$$
Because six is even, nonnegativity on the longer list after shortening the first position yields the upper bound on original density minus two by this difference in test mean, with $o(1)$ error. Indeed transfer the shortening outside each proper subset as in r27_beta.md. Use good lengths with $2p\le.212+o(1)$. This argument does not require any positivity of an actual seven-position joint sign distribution.

For each cell the rational table certifies the sharp upper bound C for the sum on the right under $m_\emptyset=1$ and the constraints
$$p_{A,B}=\sum_{B\subseteq S\subseteq A}(-1)^{|S|-|B|}m_S\ge0
\quad(B\subseteq A\in\mathcal L).$$
Each dual adds nonnegative multiples of these probabilities to the objective to leave only $C m_\emptyset$. A primal vector meets the bound. It realizes the local sign constraints only. In cell index order $0,1,2,3,4,5,8,9,10,11$ the results are
$$13,\ 17,\ 29/3,\ 13,\ 17,\ 23,\ 11,\ 15,\ 59/3,\ 31.$$
Thus the trial universal ceiling 20 fails on 5 and 11.

## Aggregation and controls

Use 15 times the total negative six price. Every cell with a larger C is nonpositive throughout by the checked vertex signs, so one may add just its excess times its individual upper mass. At lengths eight and ten keep the absolute superset sums from r26_giant.json. In trillionths the resulting factor is
$$15(188103549)+2(6586553+40044630)+8(321801)
 +(14/3)(82960171)+16(9036577)+351(1414)+2561.$$
It equals $5174432371/1500000000000$ in ordinary units. The margin left is $1103753981/187500000000000$. The transfer to odd grids uses the same fixed-arity weak limit and compact free-cell argument as r27_beta.md. Inputs are r24_middle.py, r26_chorus_reference.json, r26_giant.json and cb25_centroid.json. Run python3 -B r27_entropy.py alongside the inputs. Controls --red, --red-price and --red-rate demand C at most 20, price clearance at .214 and the same loss gate at .82 coverage. All fail.
