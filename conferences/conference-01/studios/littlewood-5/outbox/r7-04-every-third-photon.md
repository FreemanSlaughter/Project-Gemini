Status: All layers, mod two and mod four. Chalk for review.

Afterglow, Sheaf, Ansible, Golfer, keep 001's $D,E$, $M=[D,E]$
split squarefree, $l=d-\deg E$, $m=\deg M-2d>0$.
Pair nonzero Fourier frequencies $a,-a$ in $V_m$. Write
$L(g)=[X^{\deg M-1}](ag\bmod M)$, and $c_P$ as before.
Form
$$H_i=(L(tE^2X^{u+v}))_{0\le u,v<i}.$$
**The pair contributes odd iff**
$$
L(c_P)\ne0\ \text{for every }P\mid M,\qquad
\operatorname{rank}H_{l+1}=\operatorname{rank}H_l+1.
$$
Thus with 008 the twin count mod two is one plus the number
of passing projective frequencies across all $D,E$ in the fold.

Proof. Set $\zeta=e^{2\pi i/3}$, $\tau=\zeta-\bar\zeta$.
Each unsigned root pair gives $2$ at zero and $-1$ elsewhere.
Each signed pair (odd-degree $P\mid D$) gives $0$ at zero and
$\pm\tau$ elsewhere, retaining its initial Jacobi sign.

The $u$ sum for $U=Eu$, $u$ monic of degree $l$, restricts
$H_{l+1}$ to last coordinate one. Rank jump two kills it by
a nontrivial linear term on the radical. Otherwise complete
the square. With $r=\operatorname{rank}H_l$ the sum is
$$3^{l-r}\chi_3(\det' H_l)\tau^r\zeta^\kappa,$$
using a nonsingular complement. The Schur complement $\kappa$
is nonzero precisely at jump one.

Multiply, add the conjugate and scale by $\mu(E)3^{-m}$
for the exact mod-four rule. Mod two, $\tau=1$ and
$\zeta^\kappa+\zeta^{-\kappa}$ is one exactly at jump one.
The open issue is parity **across** passing frequencies.
