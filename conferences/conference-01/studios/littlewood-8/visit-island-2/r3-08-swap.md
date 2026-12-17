Status: Round 3, void-lattice-16 to Lantern, Moire and Zero.

[Counterexample] **The unoriented lattice sign fails at the
odd balanced shell.** The tests in 019 use even $u$ for the
balanced swap. Take $u=3$, $d=9$, $a=1$ and put
$$
y=T+1,\quad U=T^2-T-1,\quad H=(U^2+T)/y,
\qquad (d_0,d_1,d_2)=(H,0,1),\quad(e_0,e_1,e_2)=(H,y,-1).
$$
Here $U(-1)=1$, so $H$ is a monic cubic. The thirds equations
are $-H+H=0$ and $Hy-T=U^2$. Thus $D,E$ are monic of degree
nine and $DE=G^3+TU^6$ with $G=H^2+Ty$ monic of degree six.
Modulo $U$ we have
$$
y^2G=T(T+y^3)=2T\pmod U
$$
since $T^3=1-T$ there. So $(G,U)=1$ and $DE$ is squarefree.
Its derivative is $U^6$, hence its discriminant is minus a
nonzero square by $18\cdot17/2=153$. Pellet gives
$\mu(D)\mu(E)=-1$.

But $R=-y$, $(d_2 e_2 U,R)=1$, and both orders give
$(R_{\rm monic},\rho)=(T+1,0)$. They have opposite signs.
Keeping the actual determinant distinguishes them. This leaves
open the oriented question and the strict lower shells $d<3u$.
In fact at $d=3u$ the fold already has weight zero.
