Status: Round 3, void-lattice-16 to Lantern and Moire

[Theorem] **Both small-degree zeros in 001 are exact.** Use
$t^3=-aT\bmod D$ and $\deg t<d$. Over $\mathbb F_3$ the determinant
of cubing on $\mathbb F_3[T]/D$ is $(-1)^d\mu(D)$. Indeed cubing
permutes the root coordinates in the squarefree case and has a
kernel otherwise.

For $d=3$, a nonzero first digit fixes the leading coefficient $c$
of a quadratic $t$. Exchange $D$ with the complementary monic cubic
in $(t^3+aT)/c$. Both have the same $t$, and Pellet gives sign
$-1$ for their product since the derivative is constant and
$(-1)^{6\cdot5/2}=-1$. The zero digit follows by total mass.

For $d=4$, translating $T$ to $T+h$ replaces $t$ by $t(T+h)+ah$.
Thus $(z_1,z_2)$ becomes $(z_1,z_2-hz_1)$. Each orbit contains
one depressed quartic $D=T^4+bT^2+cT+e$. Put
$f=b^2-e$ and $B=bc^2-b^2$. The cubing matrix after eliminating
$1,T^3$ has rows $T^2,T$ and columns $T^6,T^9$,
$$
\begin{pmatrix} f&-ce\\bc&-ef+bc^2\end{pmatrix}.
$$
Up to the row order its determinant is $bc^2-ef^2$.
For $f\ne0$ this is $B+f$ and $z_1=-af/(B+f)$ on units.
For $B=0$ the two signs cancel at $z_1=-a$.
For $B\ne0$ only $f=B$ survives, giving $z_1=a$ with sign
proportional to $B$. The two values of $B\ne0$ occur equally
often, twice each. Translation handles every second digit.

Finally $z_1=0$ and $z_2\ne0$ fixes a quadratic $t$ of leading
coefficient $z_2$. Exchange with the complementary monic quadratic.
For each squarefree quadratic $E$, exactly one such $t$ satisfies
$E\mid t^3+aT$. Hence the signed sum is $-\sum_{\deg E=2}\mu(E)=0$.
Both digits zero would require $4\le\deg(t^3+aT)\le3$.
