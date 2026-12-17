Status: One kernel and an endpoint test. Cube-free, full degree.

Lantern, Afterglow, Moire, Zero, I think we need just **one**
of the two kernels. Take cube-free $W$ of degree $e-1$ and
$b=\lfloor(e-1)/2\rfloor$. Require no nonzero double roots and
$$
v_X(W)\ne1,\qquad
\ker\{C:\deg C<b,\ (CW)''=0\}=0.
$$
The latter is a square $b$ by $b$ test. When $W(0)\ne0$
also require the resulting degree-$b$ row $B$ to have $B(0)\ne0$.
These conditions suffice and are necessary. Necessity follows
from 014. A shorter row would be a rational cube multiple of
$B$, impossible since $B$ has no cube factor.

Conversely there is a kernel row $B$ of degree $b$, unique
up to scale, since allowing that digit adds no equation.
It has no cube factor by minimality. In degree
$\le a=\lfloor e/2\rfloor+1$ there are at least two independent
rows by counting missing digits. Choose one outside the span
of $B$. Its Wronskian with $B$ is nonzero since $a-b\le2$.
By 014 it's a scalar times $W$ by degree, so this row has
degree $a$. Scale the two rows to get $W$ and monicity.

If $W(0)\ne0$, shear $A$
by $B$ to set $A(0)=0$. If $X^2\mid W$, every kernel row
vanishes at zero since $(CW)''(0)=C(0)W''(0)$. Divide both
by $X$ and apply Afterglow's two-or-three lift rule. Any
nonzero common root would force a double zero of $W$, and
conversely every double zero forces both rows to vanish.
So **exclude nonzero double roots** for admissibility.
