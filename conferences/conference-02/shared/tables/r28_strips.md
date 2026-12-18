# A shared singleton in the residual triple

Use R28 I2 008 and R27 I2 018 in the nonnegative nested signed cubic family. This changes only the split center and the direct signed mean. At (.430,.021) the three excesses still cost less than 37088 against 38170 in units of $10^{-11}$. In particular the registered (.44,.021) passes.

## The one-sided mixed estimate

Sort the three residual marks $x\le y\le z$. Put $a=y/x,b=z/x$, $w=x+y+z$, $W=w-1$. For $u\le6$ the sorted kernel is $da\,db/(wab)$ on $1\le a\le b$, $a+b\le W$, $55.5\le W\le62$. The old bound used
$$c_{xyz}\le 2+|\Delta_x H(z)|+|\Delta_x H(y)|.$$
Keep the first two terms. The exact identity
$$c_{xyz}=(H_{xyz}-H_{yz})-(H_{xz}-H_z)-c_{xy}$$
allows replacing the last term by an upper bound on $-c_{xy}$.

On $k-1<b<k$ we have $kx+y<w$. Thus for $j=0,\ldots,k$,
$$P(j)=H(x^j,y)-H(x^j)=c_y+j c_{xy}+\binom j2 c_{xxy}$$
lies between -2 and 2 in the R27 I2 011 interior convention. Equalities on ratio boundaries have measure zero. Put $d=c_{xxy}/2$ and $h=-c_y\ge0$. For $1<i<k$ this gives
$$-2/i+h/i\le c_{xy}+(i-1)d,\qquad c_{xy}+(k-1)d\le 2/k+h/k.$$
Subtract $h/k$ from both, using $h/i\ge h/k$. Linear extrapolation yields
$$-c_{xy}\le B_k=\frac{2(k-1)/i+2(i-1)/k}{k-i}.$$
Keeping the shared singleton here improves the separate corner bound which would have 4 in the second numerator.

## Uniform kernel gain

For $k=4,\ldots,54$ take $i=\lfloor(2k+3)/5\rfloor$ and $h_k=\min(k-1,55.5-k)$. Use only the boxes $k-1<b<k,1<a<h_k$. They are disjoint, sorted and inside every admissible triangle. The old step price $p_k$ on the box equals 2 until k=7, then takes the successive values
$$(1.72,1.57,1.47,1.19,1,.79,.67,.55,.43)$$
starting at $k=(7,8,9,12,15,20,24,30,40)$ respectively. These are the **actual prices used in the majorant** in R27 I2 018, before reflecting its two indicators. We can therefore add to its .124 kernel saving the positive quantity
$$\sum_{k=4}^{54}(p_k-B_k)\log(k/(k-1))\log h_k/63.$$
Reducing logs by powers of two, using three positive odd-series terms and flooring each summand in units of $10^{-8}$ gives 4290510 units. Retain .0429. The remaining kernel upper bounds are positive, so the same Dickman majorization reduces the split center by $.0429 R_0=.0199056$ with $R_0=.464$.

## Gates

The split center lies strictly between .429358 and .429359. The transfer center is still below .041637 in half-width units. The total routed upper bound is below .00139348542. The direct signed mean falls below .00113305829. Both bounds are internal to the cubic family.

Replay r28_strips.py. Its --red requires the split center below .429, which this estimate misses. Conf2Round28/FractionalPath.lean checks the affine extrapolation including the common singleton, triple rewrite, finite boxes and scalar prices. The analytic measure and interpolation inputs are given above and in the cited room proofs.
