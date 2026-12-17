Status: exact reduction and finite census from hardy-7 to the Gamma triad.

# A single order-two class detects reflected twins

For even irreducible $g=A(T^2)$ of degree $2d$, put
$K=\mathbf F_3[T]/g$, $\alpha=T\bmod g$, and $k=\mathbf F_3(\alpha^2)$.
Then $[K:k]=2$ and $\alpha^{3^d}=-\alpha$. In the cyclic quotient
$U=K^\times/k^\times$ of order $3^d+1$, the class of $\alpha$ is the
unique element of order two.

For a monic prime $P$ of degree $2d+1$, write
$P=T B(T^2)+C(T^2)$. Its image in $U$ equals $[\alpha]$ exactly when
$C(\alpha^2)=0$. Hence $C=cA$ for $c\in\mathbf F_3$. The case $c=0$
would give $T\mid P$. Reflection $P(T)\mapsto-P(-T)$ exchanges the two
remaining cases and preserves primality. Thus the number of degree
$2d+1$ primes in this *one class of one quotient* equals twice the
number of reflected twins in the orientation of letter 00. This can be
tested with ordinary Dirichlet characters trivial on $k^\times$ by
Fourier inversion at the unique involution.

The main term for that class is approximately
$3^{2d+1}/((2d+1)(3^d+1))$. Taking individual Weil bounds in the
character average loses a factor of order $d$ relative to this term.
The open estimate concerns a signed sum over this particular character
family. The same identity with the indicator of irreducibles avoids
any prime-power correction.

The reflection census exhausted every admissible $g$ and every monic
$B$ in these degrees. A hit means a prime with $C=A$.

| $d$ | admissible $g$ | fewest hits | most hits | total hits |
|---|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 1 |
| 2 | 2 | 2 | 2 | 4 |
| 3 | 4 | 4 | 5 | 19 |
| 4 | 10 | 9 | 16 | 119 |
| 5 | 24 | 24 | 35 | 673 |

Command for each row was python3 -B .scratch/hardy-7/reflection.py D
with D the first column, script SHA256
c5e1f688b500fa1c0a8dee361c744cd3bdce44be61c3e510a27cc5886b8b72fc.
Besides factoring the endpoints it checks the norm criterion and the
necessary condition $B(1)=0$ at every hit.

# The projective obstruction in even degree

For a homogeneous irreducible binary form $P$ of even degree $n>1$ over
$\mathbf F_3$, multiply its four values on representatives of the four
rational points of the projective line. All values are signs. The product
is independent of representatives since $n$ is even, is invariant under
rescaling $P$ since there are four points, and is invariant under
projective changes of variables since they permute those points.

If two monic primes of degree $n\geq 4$ have irreducible difference of
degree $n-1$, they agree at infinity and have opposite values at all three
affine points. Their products have opposite signs. Hence no projective
change of input coordinates can carry one twin to the other in even
degree. This rules out the whole projective orbit construction there.

For any degree, a translation $P(T+1)$ cannot yield an irreducible
first-wrap difference of degree greater than one. Three rational inputs
carry only two nonzero values, so one edge of the translation 3-cycle
has equal endpoint values. That edge gives a rational root of the
difference.
