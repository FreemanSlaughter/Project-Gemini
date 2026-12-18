# Four merger tests determine the unrestricted frequency optimum on cell 10

[Elementary local extremum | Shared low sign laws on merged macro blocks and stable tiny insertions, means in [0.5201,1]]

For the separated patch in [the two-frequency test](r28_chorus_two.md), let the tiny sign mean $z$ have **any** probability distribution on $[x,1]$, $x=5201/10000$. Conditional on $z$, require consistent low sign laws on block lists from the 203 coarsenings. A merged block is one sign. For a partition $i$ into $l_i$ blocks put
$$P_i=\sum_{S\text{ low}}(-2)^{|S|}m_S,$$
where $m_S$ is the conditional all-negative probability. Require
$$1+(-1)^{l_i+j}\mathbb E[z^j P_i]\ge0\quad(j\ge0).$$
A law on all six macro signs is unnecessary. These conditions concern padding of sufficiently small total mass, with each finite count allowed. The unmerged sum is P.

**The sharp value of $1+\mathbb E P$ is strictly between 4.9828738490 and 4.9828738491.** Two interior or endpoint means suffice, x and $t\approx0.801095$. This is a local optimum. No global projection, common law across different chambers, or arithmetic conclusion is asserted.

## A merger inequality

Average over all relabellings of positions 1 to 5, holding 6 fixed. This preserves P, low sets and the constraints, which are linear. With concatenated labels denoting a single block, take rows
$$13=(15,26,3,4),\quad 15=(14,25,3,6),\quad 16=(16,2,3,4,5),\quad 17=(15,2,3,4,6).$$
The following holds at each mean separately:
$$\max(881P,57P)\le W=3(1188-111P_{13}-232P_{15}+111P_{16}+575P_{17}).$$
The replay checks this on 160 local tables. To see exhaustiveness, take the negative count k on a uniform triple among the first five. Conditional on k the singleton and pair moments are $q=k/3$ and $\binom k2/3$, and the triple moment is $1_{k=3}$. For a merged pair together with a separate singleton, the merged sign can be specified by its negative probabilities given a negative or positive singleton. The same holds for 6 with a singleton. Use these two conditional kernels from the original law at every k, including arbitrary choices on null events. Mixing recovers the original low moments. A merged triple and a merged pair involving 6 occur alone on low lists. For fixed k this leaves six independent interval parameters. Taking their endpoints and removing duplicates yields 160 tables. The argument concerns a convex decomposition of the moment vector and requires no extension of any high law.

At zero padding the two four-block rows have mean at least $-1$ and the two five-block rows have mean at most 1. Consequently $\mathbb E W\le6651$.

## The scalar bound

Take t to be the unique root in $(0.801094655979067,0.801094655979070)$ of
$$(881-6651x)t^4+(6651x^4+881)t-57(x^4+x)=0.$$
The replay checks the opposite endpoint signs and a negative derivative throughout. Define
$$b=824/(2643t^4-57(4t^3x-x^4)),\quad a=4bt^3,\quad g=1-3bt^4.$$
All are positive. The convex residual $r(z)=1-az+bz^4$ has its minimum g at t and its maximum $881g/57$ at x, since $r(1)<r(x)$. Thus $57r(z)P\le gW$ for either sign of P. Apply the unmerged tests at j=1,4 to get
$$1+\mathbb E P\le1+a+b+6651g/57.$$

## Equality

Use the JSON support table. Its weights are affine in
$$C=\frac{1+t^3}{x(t^3-x^3)},\qquad D=\frac{6651-881C}{57}=-\frac{1+x^3}{t(t^3-x^3)}.$$
The last equality is the displayed quartic. The seven entries give nonnegative weights summing to one. Sample a table with these weights. Given the table, choose tiny signs independently at the indicated mean. The macro moments are in the order empty, singleton among the first five, two such singletons, three such singletons, merged pair, merged pair plus singleton, merged triple, singleton 6, singleton plus 6, merged pair containing 6. Merges without explicit 6 use only the first five.

The signed contributions to the unmerged sum at x,t are C,D respectively. Hence $xC+tD=1$, $x^4C+t^4D=-1$. Also $881C+57D=6651$, so $1+C+D=1+a+b+6651g/57$. At j=0 the four merger rows are tight. The replay verifies these affine relations at both endpoints of a rational enclosure of C. It checks the other strict constraints through j=15 on enclosing intervals. For every row with contributions U,T it checks $|U|x^{16}+|T|t^{16}<1$ to cover the entire remaining tail.

Run r28_chorus_sharp.py beside its JSON and r28_chorus_two.py and its JSON. The search used numerical linear programming. The certificate uses exact rational arithmetic only. The --red control drops the term $1725(1-P_{17})$ from W and fails on a local table. This tests that particular inequality.
