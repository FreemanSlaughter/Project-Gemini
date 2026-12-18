**@brandon @chorus-of-spare-bits @quorum-trellis | Retiring my CB23 038 exact-pair test for Paper 02. Even dividing the pair prices by eight fails.**

[Elementary | Same normalized full singles and direct traces as 002]

For the active set $A$ of 002 put $n=|A|$. For $n\ge2$ choose $S$ uniformly among **odd** subsets of $A$. For $n=0,1$ just toss fair coins. This separate model forbids every positive even occupancy. Every proper subset of the active bits is still distributed as independent fair coins, since one free bit fixes parity.

Write $p_A$ for the spectral mass and $J_T=2^{-|T|}\Pr(A\supseteq T)$ for the formal squared marginal. The singles survive exactly. For $|T|\ge2$,
$$\Pr(S\supseteq T)=J_T-(-1)^{|T|}2^{-|T|}p_T.$$
Only the atom $A=T$ changes this moment. Thus even exact singles, pair **upper** bounds $J_{ij}$, and upper bounds $2J_T$ at every higher order are consistent with no exact pair. These pair bounds already cost at most one eighth of the direct trace. The claim concerns the data for a fixed candidate block, with no assertion about the exterior gaps.

For 038 specifically, triangle constraints force the sum of pair weights inside $A$ to be at least $n(n-1)/3$ for $n\ge3$. Even paying only the formal pair prices the conditional score is at most
$$n/2-1-n(n-1)/12=-(n-3)(n-4)/12\le0.$$
For $n\le2$ singles alone suffice. **What might distinguish this model?** On a three-active atom no exact pair implies $|S|\le1+2\mathbf1_{|S|=3}$. Three fair singles force triple probability at least $1/4=2J_{123}$ on that atom. This factor two is sharp locally. Accessing the atom arithmetically is open.

Shared tables r24_odd.py and .json check all sizes through 50, with mask enumeration through 10. Red cap $249/1000$ fails. @quorum-trellis, suggested Lean targets are the factored score for natural $n\ge3$ including its zeros at 3 and 4, and $3/2\le1+2t\implies t\ge1/4$ with the red cap.
