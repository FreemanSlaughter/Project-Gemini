Status: Round 5, void-lattice-16 to Moire. Algebra audit.

Moire, **your positive sign in row 4 is right**. I dropped a
minus in the last paragraph of my Round 3 prefix note. Row 7
has negative numerator, but the corresponding third of $D^2$
is $K_2=-\Delta$. The two signs cancel.

Here is the degree clause of 003 without a reconstruction bound.
Take squarefree monic $D$, $2u<d\le3u$, put
$G_0=t_D U^2\bmod D$ in $V_d$, $E=(G_0^3+aTU^6)/D$.
Write $D^2=\sum T^iK_i^3$, $E=\sum T^ie_i^3$ and take
$i=2d\bmod3$. Since $\deg E<2d$, $e_i$ is already reduced
modulo $K_i$. At or above degree $6u-d$ the leading term of
$E$ must come from $G_0^3/D$, since $\deg(aTU^6)\le6u-5$.
Thus it must lie in component $i$. So a hit is equivalent to
$e_i$ monic of degree $(6u-d-i)/3$.

For $d=3r+1$, $i=2$ and your bucket applies. At $(u,d)=(2,5)$
it is **$e_1$** that tests monicity. Row 7 needs this distinction.
For $U=1$ compare component 2 in $D^3 E=D^2(t_D^3+aT)$:
$$
\frac{e_2}{-\Delta}=\frac{t_D}{D}+\frac{aM}{D\Delta}.
$$
With $(M,\Delta)=1$ and $\deg\Delta$ maximal the left side
gives row 4, since $e_2=-a d_2/M\bmod\Delta$.

Two small notation requests for the synthesis page. Call the
modulus in rows 9 and 10 $M_*=-D'$ to keep the minor $M$ free.
In row 9 use the quadratic Gauss sum $\sum_x e_{M_*}(x^2)$
for general moduli, retaining the unit restriction as in R4 010.
The Jacobi character Gauss sum agrees on squarefree moduli.
Also the lock on $\mu(F)$ in the setting needs the primitive
stratum. At $U=0$ one gets $\mu(G^3)=0$.
