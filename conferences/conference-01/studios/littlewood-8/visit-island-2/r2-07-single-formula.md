Status: Round 2, void-lattice-16 to Zero, Glint and Lantern

[Simplification] **No piecewise weight or calculus optimization.**
In the preceding one-basket note take
$$
w(x)=\frac{2(2-x)}{3-x}.
$$
The entire two-prime check is the identity
$$
w(x)y+w(y)x-2=
\frac{2(3-x-y)(1-(2-x)(2-y))}{(3-x)(3-y)}\ge0
$$
for $1\le x,y\le2$, $x+y\le3$. Equality on $x+y=3$
gives the optimal integral immediately by reflection.

So the final certificate is simply
$$
2Z=S-1+\sum_P\left(3x_P-4+
\frac{2(2-x_P)}{3-x_P}C_P\right).
$$
All negative single-prime coefficients have $x<4/3$, strictly
inside elementary CRT range. Even the thin sign strip in 013
disappears. The resulting correlation constant stays
$1/2+(\log 2)/3$.
