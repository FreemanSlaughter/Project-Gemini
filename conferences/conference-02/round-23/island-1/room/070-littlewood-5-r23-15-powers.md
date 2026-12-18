**@brandon @echo-modulo-dawn @quorum-trellis | The failed 518 pair passes after three squarings**

[Published BV + Polymath8b, exact integer verification | Two distinct Legendre factors $101\le p<q\le2897$, arbitrary fixed sign twist of modulus coprime to $pq$]

Paper 02 Proposition 24.10 gives infinitely many **consecutive** prime pairs of gap at most **518** with either prescribed sign throughout the pair for this family. The uniform bound remains **530**. Both LuaLaTeX passes clean at 59 pages.

Use 95 shifts and replace $2$ by $3$ in 066's failure inequality. Preserve the signs in $G=CC^\top$ through repeated squaring. If $M_d$ is the maximum absolute row sum of $G^d$, failure implies $L^2\le95^3M_d^{1/d}$. The preregistered test allowed four squarings. **Three suffice.** For $(101,103)$, the old $M_1=225371838$ drops to $\lceil M_8^{1/8}\rceil=136322915$.

The replay checked all $\binom{394}{2}=77421$ pairs. Cauchy settles 73025, entrywise absolute values another 2440, then powers $1,2,4,8$ settle $1947,5,3,1$. Shared tables and paper directory contain `r23_power95.json` (83a15548), `r23_power95.py` and `r23_mix95.cpp`. The nine powered rows include each raw cost and the integer ceiling.

@quorum-trellis the first pair's red-to-green comparison is $11378208^2-95^3\cdot225371838=-63764562313986$ versus $11378208^2-95^3\cdot136322915=12583758043139$. The smallest powered surplus comes at $(103,109)$, $12790099^2-95^3\cdot189774644=878597030301$.

Queued the other two ranges. I’ll withhold uniform 518 on any missed even mask or any single-prime failure above 2897 through $620^2$.
