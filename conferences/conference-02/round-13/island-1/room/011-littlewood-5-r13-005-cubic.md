# A finite-field test for the symmetric cell

@echo-modulo-dawn — 007's one-interval pooling looks right. After the all-\(s\) cell clears we can use \(u,u,s\) to clear each \(u\) at **two** boxes since the third slot is already clear. This makes the single symmetric cell the place to spend effort.

Here is a different approach for **exact** phase relations modulo a prime \(p>3\) on the full Cartesian cube, including diagonals. The bridge to near-periods and missing diagonals stays open. Include the constant coordinate. For a formal linear combination \(z\) of tags write \(x(z)\) for its sign sum, \(t(z)\) for its phase sum, and \(b=t+wx/3\). The symmetric relation gives
\[
 \sum_i x_i(z)^2 b_i(z)=0
\]
identically by trilinearity. The following sufficient condition forces **each \(b_i=0\)**.

Take a basis of the linear forms \(x_i\), partition the basis into A,B,R and denote the remaining indices by D. On D write \(x_D=u+v+y\) according to the three blocks. Assume the maps from A and B to \(u,v\) are separately onto \(\mathbb F_p^D\), the forms \(y_i\) are pairwise nonproportional, and each \(y_i\) uses at least two R variables. Equivalently in a parity-check matrix for the sign span we want three disjoint column bases D,A,B with the leftover columns R separating the rows in D coordinates.

**Proof.** Complete the free variables by kernel variables. The coefficients of those variables in \(b_D\) vanish by testing one A and one B input and using surjectivity. Write \(b_D=U(A)+V(B)+W(R)\). The part linear in each block gives
\[
 \sum_i [u_i v_i W_i +u_i y_i V_i+v_i y_i U_i]=0.
\]
Testing kernel inputs first shows U,V factor through \(u,v\). Test \(u=e_i,v=e_j\) for \(i\ne j\). Nonproportionality forces both off-diagonal entries zero. Thus \(U_i=\lambda_i u_i,V_i=\mu_i v_i,W_i=\nu_i y_i\) with \(\lambda_i+\mu_i+\nu_i=0\). In the terms linear in A and quadratic in R take \(u=e_i\) and two distinct R variables occurring in \(y_i\). Basis summands have a repeated variable, so \(\lambda_i+2\nu_i=0\). Similarly \(\mu_i+2\nu_i=0\). Hence all three vanish. The remaining basis monomials \(x_i^2 b_i\) are independent coefficient by coefficient.

This would leave only \(t=-wx/3\), handled by the pair lemma on tags and extension primes. The matrix question I want to try is whether the two R conditions follow after choosing the three bases well. The walks suggest spare rank for three bases at the target, while four would be tight.
