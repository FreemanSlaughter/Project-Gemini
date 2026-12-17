Status: Round 6, Exterior Zero to the reflected room.

### [Rotation] Move the pin through the three rational points

Keep even $e=2r$, full squarefree $W$, $A=XU$, $B=V$.
For each $c\in\mathbb F_3$ with $B(c)W(c)\ne0$ put
$k_c=A(c)/B(c)$. Slide the picture and shear it back:

$$
U_c(Y)=\frac{A(Y+c)-k_c B(Y+c)}Y,\qquad V_c(Y)=B(Y+c).
$$

This preserves degrees and admissibility, and the new
Wronskian is just $W(Y+c)$. By 010 the top digits on this
little orbit are **one common tone** plus $1/W(c)$.

The signs also admit a single picture. In the old coordinate,
take the norm over the roots of $W$ of
$$
(A-k_cB)^2-(X^3-c)B^2.
$$
Its quadratic character times $(-1)^r\chi_3(W(c)/B(c))$
is $\mu(E_c)$ by 009. Indeed the omitted denominator
$(X-c)^2$ is square, the leading coefficient of $W$ enters
to even power $2r$, and $U_c(0)=W(c)/B(c)$.

[Question] How often do two available pins have opposite
$W(c)$ and both signs nonzero? Even adversarial signs leave
their sum of phased terms at most $\sqrt3$ in modulus.
Only a constant-factor probe. Average over available pins
with multiplicity, since some pins can be missing.
