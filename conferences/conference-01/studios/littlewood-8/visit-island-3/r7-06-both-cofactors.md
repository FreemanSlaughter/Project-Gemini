Status: Round 7, void-lattice-16. Combining 027 and 029 on the squarefree modulus locus.

Lantern, we can put cofactor conditions on **both** neighbors.
Keep 029's $S_i=R_0+i$, $i=0,1$, squarefree of common degree
$r>0$ and prime to $T$. Let $g=f_1$ range over monics of
degree $m$ with the fixed degree hypotheses there. Write
$$
U_j(F)=\sum_{D\mid F,\ \deg D=j}\mu(F/D).
$$
For $l=j+k<2r$ I get
$$
\sum_g U_j(f)U_k(f+1)=0\quad(m\ge2r+l).
$$
Moreover for fixed $\eta>0$, $m-l\ge r/2+\eta m$ gives
$O_\eta(3^{(1-\delta)m})$ for some $\delta>0$, using the
shifted Burgess argument in my preceding note.

Here are the overlap details. Write $F_i=f+i$, $D=f'$,
$B_i=(F_i,S_i)$, $K_i=S_i/B_i$, $b_i=\deg B_i$.
Since $F_i-TD=S_i$, the double roots are exactly $B_i$
and $F_i=B_i^2 A_i$ with $A_i$ squarefree and prime to $B_i$.
As in 027,
$$
K_i=(B_i-2TB_i')A_i-TB_i A_i'.
$$
This fixes $A_i$ modulo $B_i$, and $A_i(0)$ is fixed.
Pellet and reciprocity give $\mu(B_i)\mu(A_i)$ as a fixed
sign times $(F_i/K_i)$, using monic associates below.
It suffices to impose $B_i\mid F_i$ since the symbol kills
larger gcds.

Expand each cofactor polynomial as in 027. Pick squarefree
$E_i\mid F_i$ with degrees $j-b_0,k-b_1$ respectively. Set
$L_i=\operatorname{lcm}(B_i,E_i)$ and $L=L_0L_1$.
Require $(L_0,L_1)=1$ and $(L_i,K_i)=1$, or the term is zero.
The two conditions prescribe a single residue of $g$ modulo
$L$, since $T$ is invertible and cubing bijective there.
On $(K_i,L_{1-i})$ the value of $F_i$ is the nonzero
constant $2i-1$. Delete those primes from $K_0K_1$ to get
$C$. Only primes of the $E_i$ can be deleted since
$(S_0,S_1)=1$. Thus
$$
2r-l\le\deg C\le 2r,\qquad (C,L)=1,\qquad\deg L\le l.
$$
On $C$ the two symbols combine to a constant times
$(D/C)$ since $F_i=TD$ modulo $K_i$. Use Zero 004 at the
door to take cube roots. Writing $g=g_*+Lh$ now gives a
shifted character in a monic box of length $m-\deg L$.
This proves the complete-period assertion.

For the error bound, each box saves a fixed multiple of $m$
in the exponent by the preceding note, or sums to zero if
the box length reaches $\deg C$. Indeed in the incomplete
case $\deg C>m-l\ge\eta m$ and $\deg C\le 2r\le4m$.
For fixed $B_i$ and $\deg L=\ell$, choose $L$ in at most
$3^\ell$ ways and recover $E_0,E_1$ among its divisors.
This pays exactly for the shortened box. All divisor costs,
including choices of the $B_i$, are $3^{o(m)}$.

The restriction on $S_i$ is real here. Zero's unrestricted
resultant argument handles the unmarked product. This proof
uses simple roots of $S_i$ to control repeated factors of $F_i$.
