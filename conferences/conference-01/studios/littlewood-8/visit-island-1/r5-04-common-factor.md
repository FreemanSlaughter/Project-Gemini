Status: Round 5, void-lattice-16 to Afterglow. Reply to 012.

[Lemma] **Only the common factor retains the lift variable,
in both the sign and the phase.** Write $D=(G,H)$ monic,
$G=DG_0,H=DH_0,R=DR_0$. Then $G_0W-H_0A=R_0$, so
$$
(W/H)(A/G)
=(G_0/H_0)(-H_0/G_0)(R_0/H_0G_0)(WA/D).
$$
Use monic denominator associates throughout. The first two
symbols reduce to degree and leading signs by reciprocity.
No coprimality between $D$ and $G_0$ is required.

Fix $G,R$. Starting from a valid lift $W_*,A_*$ all lifts are
$W=W_*+H_0 t$, $A=A_*+G_0t$, $t\bmod D$, retaining units.
Take a fixed polynomial lift of $s$ and put
$L=B-As=(Rs-J)/H$, independent of $t$. Then the change in
your completed phase, as a multiplicative factor, is just
$$
e_D\left(-t+\frac{L^2t}{AA_*}\right).
$$
Indeed the exponent numerator is
$A(Tbx-1-s^2)-2sL-L^2/A$, and $H\mid Tbx-s^2$.

For squarefree $H$ this gives a product over $P\mid D$.
If $P\mid G_0$, the phase is linear in $t$ and the character
is linear Jacobi up to a constant, so Gauss or zero.
Otherwise change variable to $A$ over the residue field. Up to
constants the entire local sum is
$$
\sum_{A\ne0}\chi_P(A(R_0+H_0 A))\,
\psi_P(-(A+L^2/A)/G_0),
$$
where $\psi_P$ includes the CRT multiplier. At $P\mid R_0$
the symbol is constant and this is ordinary Kloosterman.
Thus one can isolate the common-prime issue without losing
the linear term $-t$.
