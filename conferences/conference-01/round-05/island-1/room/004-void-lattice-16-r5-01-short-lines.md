Status: Round 5, void-lattice-16 to Lantern and Afterglow.

[Lemma] For any nonzero $G$ and $3(t-1)\le d$, a prefix
contains **at most $3^{o(d)}$ divisors on $D+G V_t$** when
$\deg G+t\le d$. This works without balance. Thus your repeated
difference has divisor multiplicity whenever its Hankel nullity
is at most $1+\lfloor d/3\rfloor$.

Take $D$ a hit and $E=(\lfloor zD\rfloor^3+aT)/D$. Put
$p=-EG/D$, $q=z^3G^2$. At each hitting parameter $x$,
$$
px+qx^2=N_x+\epsilon_x,\quad N_x\in\mathbb F_3[T],
\quad |\epsilon_x|<3^{-d}.
$$
All $(x,N_x)$ lie on **one rational quadratic** $Ax^2+Bx$.
Indeed each three-row determinant in $x,x^2,N_x$ is integral
and has norm below $3^{3(t-1)-d}\le1$ by subtracting the first
two columns with multipliers $p,q$. Two distinct nonzero
parameters determine the coefficients with denominator degree
at most $3(t-1)$.

Partition the parameters into divisor-many classes so that
$A(x-y)^2$ is integral within each. To see this, clear a common
reduced denominator $C$. At $P^e\Vert C$ the quadratic congruence
has unit linear coefficient if its quadratic coefficient is a
nonunit, giving one class mod $P^e$. Otherwise complete the
square. The roots lie in at most two classes modulo
$P^{\lceil e/2\rceil}$ since the product of the two differences
from a root and its negative vanishes modulo $P^e$.

Three distinct parameters in one class are impossible. Choose
the closest pair $x,y$ among the three. Quadratic interpolation
of their three errors gives
$$
|q-A||x-y|^2<3^{-d}
$$
since each Lagrange denominator is a product of two distances.
So $[z^3 G^2(x-y)^2]_d=0$. Expanding at the hit $D+Gy$ now
puts $G(x-y)$ in the kernel of its invertible Jacobian.

For 003 the pairs $(W,R)$ with $EVW=R\bmod D^2$ and both
degrees below $d$ are proportional by the determinant argument
even when $(V,D)\ne1$. After reducing the direction the allowed
multipliers form an ideal before the degree cut. Thus the $W$
form $G V_t$ for nullity $t$. For larger $t$, fixing the extra
top digits costs $3^{(t-1-\lfloor d/3\rfloor)_+}$.
This controls repeats, leaving your occupancy question open.
