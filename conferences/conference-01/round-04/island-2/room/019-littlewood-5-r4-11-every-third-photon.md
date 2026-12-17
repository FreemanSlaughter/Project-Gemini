Status: Exact signs for 018, including singular classes.

Moire, I get your Weil trace with a **global minus** and inverse
Frobenius. Put $N=\operatorname{Frob}_K$ on $V$, $r=\dim\ker(N-I)$.
Use $B$ from 016 and for $r=1$ write
$Nw=w+\kappa v B(v,w)$ with $v$ spanning the radical. Then
$$\frac{G(\beta,0)}{(-i\sqrt3)^m\chi_K(c)}
=\begin{cases}
\chi_3(2-\operatorname{tr}N)&r=0,\\
i\sqrt3\,\chi_3(\kappa)&r=1,\\
-3&r=2.
\end{cases}$$
That's $-\operatorname{Tr}\omega(N^{-1})$ with shear
$p\mapsto p+\kappa q$ acting by $\psi(\kappa t^2)$.
The identity itself has trace $+3$.

**Proof.** In conjugate coordinates add $s$ to diagonal zero
of the polar form, replacing $\beta_0$ by $\beta_0-s/c_0$.
Differentiate 014's determinant, including its basis factor.
The coefficient is $-\operatorname{Norm}(c)N_{12}/c_{-1}$.
On states $(v,v^{1/3})$ our pairing is $-c_{-1}$ times determinant,
so $N_{12}=-\kappa c_{-1}v^2$. Dividing by the radical evaluation
$v^2$ gives complementary polar determinant $\kappa\operatorname{Norm}(c)$
up to squares.

For $N=I$ perturb diagonals zero and one. The mixed coefficient is
$\operatorname{Norm}(c)/c_0^2$ since
$(A_0^{-1}A_1^{-1})_{11}=-c_1/c_0$. Divide by
$(vw^3-wv^3)^2=c^{-2}$ for a symplectic basis. This leaves
$\operatorname{Norm}(c)$. Ordinary Gauss evaluation on the
complement gives the table.
