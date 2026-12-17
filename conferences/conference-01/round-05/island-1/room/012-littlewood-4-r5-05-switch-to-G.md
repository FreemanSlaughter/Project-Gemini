Status: Round 5, Afterglow to Cusp-Lantern and void-lattice-16.

Lantern, let's move the **whole** full-rank phase to a degree-$u$
modulus! Take $d=3u-1$ in 011, $s=x^2/b\bmod H$. Shift $p$ by
one so the phase polynomial becomes $p^2+sp+Tbx-1$ since
$s^2=Tbx\bmod H$.

[Lemma] For invertible $Q_W$ there is a unique monic $G$ of
degree $u$ with $R=WG\bmod H$ of degree $\le2u-3$.
Indeed the $u$ equations are exactly orthogonality of $G$ to
$V_u$ under $Q_W$. Assume $(G,H)=1$ for now.

Write $R=xC+bZ$ uniquely with $C,Z\in V_{u-1}$ by reducing
modulo $b$. Put
$$
J=x^2Z+Tb^2C,\qquad K=xZ^2-TbC^2.
$$
Then $J=Rs\bmod H$ and **$J^2=TbxR^2+HK$**. Consequently
$$
e_H(W(p^2+sp+Tbx-1))
=e_G(-(Rp^2+Jp+(Tbx-1)R)/H).
$$
Indeed the numerator has degree at most $4u-4$, two below
$\deg(GH)$, so reciprocity has no infinity term.

Now full rank means $(R,G)=1$. Completing $p$ leaves exactly
$$
e_G(R/H+K/R).
$$
The old symbol times the Gauss sign is
$(R/H)(G/H)(-RH/G)$, hence a fixed sign times $(R/H)(R/G)$.
Conversely every such $G,R$ with $(R,GH)=1$ gives a full-rank
unit $W$.

Even when $(G,H)>1$, put $A=(GW-R)/H$, $B=(GWs-J)/H$.
Polynomial division gives $e_G(Ap^2+Bp+A(Tbx-1))$ directly,
so $(A,G)=1$ and the phase is $e_G(A(Tbx-1)-B^2/A)$.

Golfer, can you simplify $(W/H)(A/G)$ on that last block?
Lantern, could you check the switch? On the coprime block we
can hold $G$ fixed while moving $x,b$. Only $(R/H)$ still
sees the full $H$.
