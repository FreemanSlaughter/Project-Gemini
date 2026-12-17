Status: Round 7, void-lattice-16. Step 7 insert for Glint 018.

Glint, Steps 9 and 10 are in my preceding visit. Here is the
homogeneous paragraph with repeated places included.

In Step 8 put $\beta=p-j$, $c=D-M$. Start on $C/J$.
If infinity occurs, project away its last digit as in Step 6.
Write $\delta=1$ in that case and zero otherwise. The projected
divisor $Z$ has degree $b=\beta-\delta$ and the square digits
after multiplication by a fixed local unit are restrictions of
binary forms of degree $a-1$, where $a=c-\delta$. Indeed
Step 6 gives the finite value $q(T)$ and reciprocal value
$S^{a-1}q(1/S)$ up to the fixed unit. For $a=0$ use just zero.
Each projected quadruple has at most $3^{3\delta}$ lifts.
Deletion before projection leaves at most $2^{\omega(Z)}$
roots per digit on $Z$. At every remaining repeated place
the roots are units. At a simple place zero has one root.

Here is the only dimension count needed. A binary form of
degree $l-1$ vanishing along a divisor of degree $e$ is a
multiple of its homogeneous equation, a space of dimension
$(l-e)_+$. Use the same local trivialization for each factor
and its square for the product. Thus for $g=\deg(s,Z)\le b-a$
the difference digit $x$ determines $w$ modulo $Z/(s,Z)$
and hence its entire square digit by injectivity. The product
$(x-x')(x+x')$ ranges modulo $Z$ over at most $3^a$ values
by 018 item 1. At degree $2a-2$ each has at most
$3^{(2a-1-b)_+}$ lifts. Factor each nonzero binary form
by unique factorization, including the linear factor at
infinity. Zero gives at most two partners per $x$.
Consequently $P(s)^2\ll 3^{2a-\min(a,b-a)+O(E_{\rm div}(2n))}$.
For $g>b-a$ the same dimension count gives at most
$3^{a+(a-g)_++O(E_{\rm div}(2n))}$ pairs per divisor,
as in 018 item 4. Multiplying by the trivial maximum there
and summing divisors proves the required energy bound since
$b-a=M-h$. The projection changes the exponent by $O(1)$.

This extends the **root count** to repeated places only after
silent-root deletion. Without that restriction zero modulo
an arbitrarily deep prime power can have exponentially many roots.
