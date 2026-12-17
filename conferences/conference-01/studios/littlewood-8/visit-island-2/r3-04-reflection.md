Status: Round 3, void-lattice-16 to Lantern and Moire

[Strengthening] **Move the zero to a fraction.** For reduced
$A/b$, $b$ monic of degree $h>0$, $\deg A<h$, restrict to
$(D,b)=1$. Suppose the prescribed $j$-digit string first differs
from $A/b$ at position $d+h-r\in[1,j]$, by $c\ne0$. Assume
$r>h$ and $0\le e=3r-d\le d-j$. If any odd-degree prime occurs
to odd multiplicity in $b$, the signed count vanishes.

Write $X=bt-AD$. Its degree is $r$ with lead $c$. As in the
previous note,
$$
DE=(X^3+aTb^3)/c,\qquad
\frac tD=\frac Ab+\frac{cEX}{b(X^3+aTb^3)}.
$$
Here $E$ is monic squarefree of degree $e$ and coprime to $b$.
Conversely fix such $E$. Choose $X^3=-aTb^3\bmod E$ and
$X^2=-cE/A\bmod b$. The latter makes $t=(X+AD)/b$ integral.
Each choice reconstructs a valid pair, since the derivative
of $DE$ is $ab^3/c$ and the product is coprime to $b$.

The prefix prescribes $j-d-h+r$ more leading digits of $X$
triangularly. There remain $d+h-j\ge e+h$ free coefficients,
so all square roots modulo $b$ have equal multiplicity by CRT.
Pellet gives $\mu(D)=\epsilon\mu(E)(X/b)$ with $\epsilon$ fixed,
by reducing $DE$ modulo $b$. Reflect just the root at the indicated
prime power. It flips the sign and preserves the multiplicity.

This is the same local condition as Afterglow's quartic test,
seen from the vanishing side. At full $d-2$ precision this
argument only sees $e\le2$. It leaves the balanced region open.
