# Absorb one active prefix before counting the rest

Use the nonnegative nested signed cubic family of R27 I2 011 and the three positive charges of R28 I2 003 (r28_fraction.md). Keep the same paths, the same original endpoint marginals, the same fractional center x=69/200 and the same factorial moments. In units of the full width B, split and transfer allowances (.464,.025) suffice with the same total excess bound below 37308 in units of 1e-11. The registered (.47,.029) follows by monotonicity. The direct signed mean is below .00120423150.

## The first active prefix

Use R27 I2 014 notation in the bin $1\le u<2$. Select any active prefix occurrence $a\le u$ if one exists. For $H$ the Boolean sum of coefficients including the constant 1, write $H_{ax}=H(a,x)$ and similarly. We omit the uniform vanishing integrated errors of 011. Thirty copies of a fit below half, so $H_a\in[.45,1]$. For residual marks $x,y$ the smaller, say x, permits fifteen copies of a beside it. Hence $|\Delta_a H(x)|\le1$. The individual bounds are $|c_{ax}|\le2.55$ and $|c_{axy}|\le5.55$ by inversion and the 014 stencils.

In the oriented upper bound absorb the first active occurrence into the residual term before estimating either one:
$$c_x+c_{ax}=H_{ax}-H_a\le .55,$$
$$-(c_{xy}+c_{axy})=-H_{axy}+H_{ax}+H_{ay}-H_a\le2.55.$$
There are no two-prefix terms in this bin. For any integer upper count $N\ge1$ the bounds become $2.55N-2$ and $2+5.55N-5$. If no occurrence is active the raw residual terms are at most 0 and 2, so the same majorants hold. Use $N=N_2+1$ on paths and $N=N_2$ at the original endpoint. The latter includes the tag.

Write $k_1=2/121,\ k_2=4.09 k_1$. The new increment over the residual-only kernel is nonnegative since
$$ (5.55k_2+2.55k_1)N-(5k_2+2k_1)>0.$$
Thus it still extends over the entire tail starting at 1. This lowers the old **upper bound** by $(5k_2+2k_1)R_1$ using only upper bounds for the Dickman ratios. The later bins retain their original estimates. In particular no negative coefficient is integrated against an upper bound separately.

## Same-parity changes

For two active alternatives a,b, write $d_V=H(a,V)-H(b,V)$. Then $|d_\varnothing|\le.55$ and $|d_V|\le2$ otherwise. The differences of the two coefficients are $d_x-d_\varnothing$ and $d_{xy}-d_x-d_y+d_\varnothing$. Their absolute values are at most 2.55 and 6.55. With only one alternative active the earlier individual bounds suffice. Consequently the two changes together cost at most $L'=2(6.55k_2+2.55k_1)$ in the first bin. Use $L'R_1+(H_*-L')R_2$ for this kernel with $H_*=16K_2+8K_1$ from 003. Both multipliers are positive.

## Arithmetic

The centers in half-width units are below .463551 and .049259. As in 003 the first center is charged per endpoint and the second must be less than twice the transfer allowance. The tail coefficients have not changed. The routed total is below .00150720976 including the direct fallback and the old error allowance.

For the direct signed mean use the same improved constant with the original first and second moments from R27 I2 011, without the extra count for transfers. The factor on U is below .380448. The checker multiplies the unrounded factor by U. Run python3 r28_absorb.py. The --red and --red-move switches require .463 and .024 respectively and fail for these centers. They test the bounds only. Conf2Round28/FractionalPath.lean proves the coefficient inequalities and rational gates. The analytic assumptions remain as in the cited derivations.
