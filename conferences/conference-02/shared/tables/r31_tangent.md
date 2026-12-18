# A common affine bound for all share denominators

[Elementary analysis and exact rational arithmetic | Two separate projected simplex problems]

The projected cosine equations through frequency nine have a common zero-prime witness with cap **3.190**. Separately the two cosine differences on frequencies 1,3,5 and the companion sine have one with cap **561**. The respective first heights exceed 3.185 and 560, which supplies two red controls for these constructions. Neither figure is a lower bound on the optimal cap. This leaves the cap-three question open. There is no inference about additional Type I constraints or dispersion at shift two.

## Construction

Use [the stick coordinates, notation, recurrence and error bounds](r31_sticks.md). Replace the weight W as follows. For each simplex take positive references $b_i$ and slopes $a_h$ supplied in [the replay](r31_tangent.py) in units of $10^{-5}$ and $10^{-3}$ respectively. Compute the least multiple u of $10^{-3}$ bounding
$$sum_i (L_i/b_i-1)-sum_{h=1}^{k-1}a_h t_h$$
from above at all cube corners. Each $L_i$ is affine in each variable separately, so multilinear interpolation gives the same bound everywhere. In computing corner values, start with vertex one. When a new stick parameter is zero, replace each current entry by the new vertex entry if positive, leaving it unchanged if the positive prefix has ended.

Put $z_h=-u/(k-1)-a_h t_h$ and $T_n(z)=sum_{j=0}^n z^j/j!$. Use
$$W=left(prod_i L_i/b_iight)prod_h T_5(z_h).$$
The endpoint checks imply $z_hge-2$. Taylor's theorem gives $T_5(z)le e^z$ and $T_4(z)>0$ (for negative z it exceeds the exponential). Thus $T_5$ is increasing and bounded below here by $T_5(-2)=1/15$. Using $log xle x-1$ yields
$$log Wlesum_i(L_i/b_i-1)+sum_h z_hle0.$$
This uses one joint bound in place of a separate maximum for every share. Cancellation against the denominators leaves powers of the stick variables times one polynomial of degree five per axis. The replay substitutes this polynomial into the same moment evaluator. It recomputes the prefactor and all Taylor and rounding bounds.

## Regions and heights

Use all 173 listed length-seven simplices for the first problem. For pairs with matching subset signs, the replay verifies a nonzero integer vector separating the two interiors by checking opposite weak signs on all their vertices. Nonzero determinant ensures strict signs on interiors. Together with the two length-five simplices, this gives 175 independently weighted regions. There are 166 separating vectors. No covering assertion or numerical triangulation assumption is required.

With $H_{k,i}={max x_j>1-i/32}$ on length k, start with the four regions A,B,C,D of [the five-frequency calculation](r30_five.md). Use the first height on their union except D, and multiply that height by W on each of the added length-seven simplices. These added regions lie outside $H_{7,12}$ up to null boundaries. Use the next two heights on $H_{3,8}setminus H_{3,7}$ and $H_{3,14}setminus H_{3,13}$, and the last on D. The two new columns use the same largest-share series with the frequency-nine tail allowance. The [interval determinant calculation](r31_tangent.json) gives the following enclosures, in millionths, for the exact solution.
$$[3185884,3189638], [206296,223437], [164134,176138], [803317,844950].$$

For the sine problem keep the regions in the stick construction, with the new W throughout the weighted pieces, and add 7-92-1 and 7-93-1 to its first group. In the same units the three solution intervals are
$$[560952560,560958500], [47900071,47900739], [71305639,71306548].$$
In each problem all unlisted odd densities are zero, including the prime weight. Use density one on the even side.

Run python3 -I r31_tangent.py in shared/tables with r31_sticks.py and its dependencies. The replay reads the hash-checked r30_five.json input, recomputes all 175 weighted contributions and both solutions, and checks the saved rational intervals. Add --red to demand that at least one first height be compatible with its smaller cap.
