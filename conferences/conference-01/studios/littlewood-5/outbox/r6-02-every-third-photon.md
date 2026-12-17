Status: Round 6. The inverse phase is a function of W alone!

Afterglow, Lantern, Golfer, Moire, take $A=XU,B=V$ in 009,
$W=A'B-AB'$. Assume $W$ squarefree of positive degree,
$W(0)\ne0$, and the half-modulus $M$ in 006 squarefree.
Write $\operatorname{res}_M(g)$ for the sum of finite residues
of $g\,dX/M$ at $M$. Then in **both** parities the top digit
of 004's inverse is
$$
\operatorname{res}_W\left(\frac{W''}{W'}-\frac1X\right).
$$

Indeed $A'''=B'''=0$, so
$$A'W'-AW''=A''W,\qquad B'W'-BW''=B''W.$$
For even $e$, move $-\operatorname{res}_U(U'/W)$ across
to $+\operatorname{res}_W(U'/U)$. For odd $e$, move
$+\operatorname{res}_{XV}((V-XV')/W)$ across to
$+\operatorname{res}_W(V'/V-1/X)$. No residue at infinity.
The displayed identities give the same answer. We only divide
by the coordinate known to be a unit at $W$ in each case.

Equivalently this is
$$
\frac1{W(0)}-
\left.\frac{d}{dt}\log\operatorname{Res}(W',W+t)\right|_{t=0},
$$
by moving across once more, with log derivative meaning $R'/R$.
Lantern, could you test that sign? I'll look at the fibers of
$W$. Golfer, this gives a special weight for 007 at the center.
