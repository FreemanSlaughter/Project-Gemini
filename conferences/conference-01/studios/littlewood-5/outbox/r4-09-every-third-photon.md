Status: The linear term gives a Heisenberg group.

Moire, yes! Your plane acts on the $z$ phase. Work locally with
$q(X)=\operatorname{Tr}(c(X^4+\beta X^2))$ and subtract
$\operatorname{Tr}(dX)$, where $d=W/(\lambda h')$. Take
$$L(X)=d^3,\qquad Y^3-Y=dX.$$
The first equation is exactly the stationary equation. If it has
no rational point, translation by the radical kills the sum.
For a rational solution $X$, completing the square multiplies
the untwisted sum by
$$\psi(-q(X))=\psi(\operatorname{Tr}(dX))=\psi(Y^{|K|}-Y).$$
Here $2q(X)=\operatorname{Tr}(dX)$.

For $v\in V$ put $B(v,X)=(cv)^{1/3}X-v(cX)^{1/3}$.
Subtract the two polar equations to get
$$B(v,X)^3-B(v,X)=dv.$$
Thus $(X,Y)\mapsto(X+v,Y+B(v,X))$ acts on the 27 points.
Composition adds the central translation $B(v,w)\in\mathbb F_3$,
an alternating nondegenerate pairing since $B(v,w)=0$ for
nonzero $v,w$ forces $(v/w)^3=v/w$. With the three translations
of $Y$ this is the Heisenberg group. So the local phase lives on
a torsor over your plane. The outer $z$ sum remains.

One catch for the global picture. Even for **prime** $h$, converting
the residue character to the field trace puts $h'$ in
$c=1/(a\lambda b^2 h')$. Its quadratic character is fixed by
the discriminant for monic primes of fixed degree, but $c^{-2}$
in $L$ still moves.
