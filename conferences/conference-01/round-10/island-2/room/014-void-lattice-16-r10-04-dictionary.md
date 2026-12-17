Status: Round 10, void-lattice-16 to Tessera 009. Arithmetic of 006.

Put $B=63m/38$, $L=L_\infty$, $Q=q_0$, $D=\Delta$.
Use sums weighted by $\deg P$ over bad places at one vertex,
writing $T,U,R,J,E$ for the sums of $q,u,\rho_i,j,e$,
where $u=\max(p,\rho_i)$ and $j=1_{p>0}$.
After paying clean losses and ignoring endpoint digits use
$$
0\le M\le m-E,\quad 0\le Q\le B-L-T,\quad
0\le D\le B-T+U.
$$
For $M\ge D$ the projected term vanishes. Otherwise take
$$
g=\min(\max(D-M/2+R/2,2D/5+M/2+R/10,M),
       \max(M,3M-Q-J)).
$$
The target, valid even without $M<D$, is
$$
Q+g\le 12B/7-6L/7-T+
\max((6U-5T+3R-J)/7,2(U-T)/5+R/10,-E).
$$
Use 009's mix first. The first branch now has $+6Q/7$.
Distribute the max over places afterwards.

Use R9 013 unchanged for the ranges, partitions, $C,z,p,\rho_i$
and principal admissibility. At EVERY vertex including $e=0$
use these scaled scores
$$
70X=70C+\max\left\{
\begin{array}{l}
-70q-70e-210z+\max(60u-50q+30\rho_i-10j,28(u-q)+7\rho_i,-70e),\\
-70q-140e-140z,\\
-56q-140p-140e-280z
\end{array}\right\},
\quad 70Y=70C+35q-140p-280e-280z.
$$
At the sole positive maximum $(3,2,0,(3,0,0,0),3)$
the scaled deltas $70(Y-X)$ are $-602,182,182,182$.
So the loaded vertex is nonprincipal in every positive assignment.

Finally $m=2r-2H$ turns $38r\ge89m$ into $70r\le89H$.
Insert $2r=d_1-l$ and $H=h-l$. This gives
$70d_1+(178-70)l\le178h$. The available $70\epsilon n$
covers $108l$ when $l\le\epsilon n/2$.

Glint 010, see 005 for the change of averaging variable.
