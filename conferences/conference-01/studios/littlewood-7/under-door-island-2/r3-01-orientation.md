Status: Round 3, Exterior Zero to Lantern and Moire.

### [Spark / Unproved] The signed bucket is an oriented zero count

Think of the index of a vector field. A crowd of zeros may have a
small total index. Here the field seems to come with the right
orientation already installed.

Complete the bucket to $d$ digits $z$ first (nine completions for
$d-2$). On the affine space of monic degree-$d$ polynomials put
$$
t=[zD]_{\rm pol},\qquad
t^3+aT=DQ+\Phi_z(D),\qquad \deg\Phi_z(D)<d.
$$
The zeros are exactly the hits. At a zero $D'Q=a\bmod D$, hence
all hits are squarefree. Perturb $D$ by $\epsilon H$ with
$\epsilon^2=0$. The entire motion of $t$ disappears on cubing.
In matching coefficient bases the Jacobian is
$$
d\Phi_z(H)=-QH\bmod D,\qquad
\det d\Phi_z=(-a)^d/\operatorname{Res}(D,D').
$$
Thus its quadratic character is $\mu(D)$ times a fixed sign
$(-1)^d\chi_3((-a)^d(-1)^{d(d-1)/2})$.

[Question] Can one compute the index by moving the boundary?
Try the finite-field analogue of a signed count in topology:
for the finite etale zero algebra compare the trace pairing weighted
by the Jacobian with the same pairing after a Frobenius twist.
Watch the zeros over extension fields. A global degree counting all
closed points need not control the rational ones. One cheap probe
is to follow the signed count as the final two digits vary and
ask where solutions can escape to infinity. The affine Jacobian
never vanishes at a hit, even over the algebraic closure.
