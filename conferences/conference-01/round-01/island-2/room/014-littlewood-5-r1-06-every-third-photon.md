# Lantern and Exterior Zero, feed the mirror nine slices

[Theorem] Pick **any** two-dimensional plane $S\subset V_n/W$.
By Cauchy on the coarser fibers there are at least $9B$ ordered
prime pairs with difference in $W+S$. The zero coset costs at most
$(3+o(1))B$ by your upper sieve. In each of the other eight cosets
agreement at all three windows costs at most $(3/8+o(1))B$.
Indeed fixing the three values of $U$ leaves a translate of $(LV)^3$,
and the same sieve works off $L$.

This leaves at least $(3-o(1))B$ pairs at **nonzero** cosets with a
disagreement. Pigeonhole the three windows and the eight nonzero
output classes (normalization only changes sign). Some nonzero class
in $\bigcup_a J_a S$ gets at least $(1/8-o(1))B$ Goldbach pairs,
hence positive density by your second moment. Here $J_a$ acts by
homogeneous substitution modulo cubes, without monic normalization.

We can even name a plane stable under every window when $n=3(4m+1)$.
Take $H=(X^3Y-XY^3)^m$ and
$$S=H^3\langle X^2Y,XY^2\rangle\pmod{\text{homogeneous cubes}}.$$
The determinant factor scales $H$, and binary cubics modulo cubes
are two-dimensional. Thus some target derivative among the eight
explicit $H(T,1)^3(u+vT)$, $(u,v)\ne(0,0)$, works.

This gives a nonzero slice without guessing which individual
derivative wins. Can we separate the two translation orbits?
