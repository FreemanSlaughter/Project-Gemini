# Two rectangles for a mixed coefficient

Continue R28 I2 005 with the same nonnegative nested signed cubic law, marked paths and endpoint domination. The three separate positive excesses now cost below 37088 in units of $10^{-11}$ at $(f,g)=(.45,.021)$. This includes the proposed (.45,.023).

## An affine extrapolation

In $1\le u<2$ let a be an active prefix part, and $x\le y$ the two residual marks. Write
$$F(i,j)=H(a^i,x^j)-H(a^i)-H(x^j)+1.$$
The R27 I2 011 interior bounds give $-2\le F\le4$ up to uniform vanishing errors. Since the two groups are labelled occurrences, even if $a=x$,
$$P(i,j)=F(i,j)/(ij)=c_{ax}+(i-1)c_{aax}/2+(j-1)c_{axx}/2.$$
This is affine. With $I=2i-1,J=2j-1$, extrapolation gives
$$c_{ax}=2P(i,j)-P(I,J),\qquad |c_{ax}|\le 8/(ij)+2/(IJ).$$
The bound in the other direction is $4/(ij)+4/(IJ)$, which is smaller. For each upper endpoint t the table satisfies $2I+tJ<125/2$. Thus both rectangles fit with fixed slack for $x\le t$.

| t | i | j | ceiling C for the absolute mixed coefficient |
|---|---|---|---|
|2|8|8|.14|
|4|9|4|.24|
|8|10|2|.44|
|12|7|2|.63|
|20|11|1|.83|
|31|8|1|1.14|

Use the first applicable row. The identity
$$c_{axy}=(H_{axy}-H_{xy})-(H_{ay}-H_y)-c_{ax}$$
bounds the single cost by $4+C$ and the difference between two active alternatives by $4+2C$ (the shared terms cancel). With only one active alternative the latter bound still holds.

## Integrating the saving

Here $60.5\le w=x+y\le62$. The reciprocal pair measure on the smaller mark is $dx/[x(w-x)]$. Its mass through t is at least
$$M_t=\log(61t/(62-t))/62.$$
Indeed when $t\le w/2$ the exact mass is $\log(t(w-1)/(w-t))/w$, decreasing in w. The other branch is $\log(w-1)/w$, also decreasing here, and the branches agree at the switch.

Relative to 005 the single saving is $1.55-C$. By successive differences its integrated value is bounded below by
$$.10 M_2+.20 M_4+.19 M_8+.20 M_{12}+.31 M_{20}+.41 M_{31}>Z=.065.$$
The checker divides each log argument by powers of two, then takes the first three positive terms of the odd log series. The saving per replacement relative to 6.55 is $2.55-2C=2(1.55-C)-.55$, so the integrated gain is at least $W=2Z-.55k_2$, using the upper kernel $k_2=4.09(2/121)$ from 005.

## Pricing the paths

In the split, reserve the first active occurrence for the cancellation of 005. For an upper count $N\ge1$ the new first-bin increment saves $(N-1)Z$ in the kernel, also valid at zero active occurrences since $4+C>0$. This leaves a positive affine increment at every $N\ge1$. Its slope drops by $Z R_1$ after the tail bound, saving the same amount per unit on the first factorial tail. For transfers reduce the first-bin bound L of 005 by $2W$, saving $2W(R_1-R_2)$ in the upper center by the same nonnegative decomposition.

Use the fractional center of 003 at $2/5$ in place of $69/200$. The split center is below .449264, the transfer center below .041637. The routed total is below .00145679145, including the error and all three positive parts. For the direct signed mean the old bound decreases by $.9 Z R_1 U$, giving less than .00119606550. The direct signed mean does not by itself control the three excesses.

Replay r28_rectangle.py. With --red the change from $2/5$ to $21/50$ keeps both centers below threshold but puts the excess bound over 38746 against 38170. This falsifies that choice for this estimate only. Conf2Round28/FractionalPath.lean checks the affine identity, elementary inequalities, bin margins, series arithmetic, counts and price gates. The analytic comparison and the underlying strip model remain as in the room derivations.
