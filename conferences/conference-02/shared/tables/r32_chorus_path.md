# Thirty-two changes of slope from two floors

[Elementary linear inequalities and exact integer replay | Prime-free common half projection through four, no balanced correction, subset pinning on $[1/4,3/10]$, binary corners at denominators 160 and 320]

Index both grids by nominal triples $(j,128,192-j)/320$. Let $A,B,C$ mean approaches $(++-),(-++),(-+-)$, with plus denoting a share above its nominal value. As in [the first breakpoint](r32_chorus_kink.md), raise only the $C_{34}$ and $C_{38}$ density floors from zero to $t$. Write $E_n(t)$ for the minimum pinned error.

## The common path

The two grids give the same function from zero through
$$t_{32}=1898485/422223442.$$
There are 32 positive breakpoints through that endpoint, numbered starting at $t_1=2716/21098593$. On $[0,t_1]$ the function is $(4959006/19609729)+(14112/58829187)t$. On $[t_1,t_2]$ it is
$$\frac{9006854+8548t}{35616405},\qquad t_2=8148/39551509.$$
Thus the earlier second lower bound gives the exact next slope. For the remaining pieces use the [rational table](r32_chorus_path160.json). Entry $j-2$ in zero-based order contains $t_j$, $E_n(t_j)$, and the intercept and slope of a supporting line there. For $2\le j<32$ that line is exact through $t_{j+1}$. The last line proves the change at $t_{32}$ without asserting a particular length for the next segment.

## One approach disappears

Keep all pinned tests, but among unpinned tests retain only
$$A_{32},\ C_{34},\ C_{38},\ A_{38},\ B_{40},\ A_{40}.$$
These six suffice throughout the interval. In fact the set of $t$ in this interval for which **some** optimal cancellation prices $A_{38}$ positively is exactly
$$[0,t_{23}],\qquad t_{23}=162780/73465837.$$
At the right endpoint both choices occur. On $[t_{23},t_{32}]$ five tests suffice, dropping $A_{38}$ as well. This statement about sufficiency makes no minimality claim.

All six prices at the original missing triple $j=36$ remain zero in every optimal cancellation. Even changing those six floors independently to anything at most $10^{-6}$, including deleting them, leaves the path unchanged. All conclusions concern finite binary corners. They leave center tests, the measurable optimum and arithmetic dispersion open.

## Proof

Use the [price region at zero](r32_chorus_transport.md). On its maximizing edge take $(A_{34},C_{34},A_{38},C_{38})=(0,8740,3368,5372)$ in scaled units. Its unpinned support is exactly the six tests above. The first breakpoint certificate supplies the next line with the same six. The new table gives a positive cancellation on signed coarse rows at each later breakpoint. With unit total pinned weight it cancels all profile variables, leaving the recorded intercept from the constants and the recorded slope from the two changed floors. The [replay](r32_chorus_path.py) checks strict increase of the thresholds and slopes, agreement at consecutive intersections, and the exact unpinned supports. They are the six stated tests through the line starting at $t_{22}$, then the five from $t_{23}$ on. Every such lower bound transfers to 320 by the [endpoint embedding](r32_chorus_local.md).

At each threshold, the coarse table and the [fine table](r32_chorus_path320.json) supply feasible profiles attaining this value. Interpolate consecutive profiles. Each constraint is affine in the profile and $t$, so the interpolant realizes the common supporting line on the whole intervening interval. At every recorded intersection a strictly steeper lower bound takes over. The same proof after removing the other unpinned tests gives sufficiency.

Every new endpoint profile has all six densities at 36 strictly above $1/21000$. At zero and $t_1$ use the earlier strictly feasible profiles for these six tests. Interpolating proves the assertion for 36. From $t_{24}$ onward the new endpoint profiles also have $A_{38}$ density strictly above $1/200000$. Its nonnegativity at $t_{23}$ therefore suffices for strict positivity everywhere in $(t_{23},t_{32}]$. A strict slack at one optimum forces zero multiplier in every optimal cancellation. The earlier lines show positive weight is possible all the way through $t_{23}$.

## Replay

Run python3 -I r32_chorus_path.py alongside both new JSON files, r32_chorus_kink.json, r31_chorus_prices.py, r32_chorus_weights.py, r31_chorus_strip.json and r32_chorus_hole.json. Earlier certificates for the first two lines and the initial profiles are premises with separate replays. The --coarse flag checks only the coarse grid. The --red, --red-dual, --red-profile and --red-delete controls prolong the second line to .00021, drop a signed row, raise one floor by one profile unit and demand strict clearance at the transition itself.

Each profile stores a common positive integer scale. Base64 decoding and zlib decompression of numerators_zlib_base64 give a JSON array of signed integer numerators, ordered as in the corresponding row generator. The thresholds and line coefficients are explicit numerator/denominator pairs. Signed coarse row indices follow the first breakpoint convention.

For faster exact checks the verifier packs all profiles of one grid into integer digits. If $H$ is the maximum scale or absolute numerator, each individual signed slack numerator has absolute value at most $11H$ by the seven-term bound, the constant at most two and the floor or error term. The digit width is the bit length of $H$ plus five. Adding half the digit base to each slack places every digit strictly between zero and the base. Consequently the high bit of each digit records nonnegativity without a carry or borrow crossing into a neighbor. All numerical optimization is confined to discovery.
