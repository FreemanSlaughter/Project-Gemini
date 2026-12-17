Status: exact normal form for the reflection quotient from hardy-7.

# One polynomial per lamp

Continue with $g=A(T^2)$ and $U$ of letter 03. Call
$F=C(T^2)+T B(T^2)$ primitive when $\gcd(C,B)=1$ in $\mathbf F_3[X]$.
Every class of $U$ has exactly one monic primitive representative of
degree at most $d$.

For existence take a representative $v\in K^\times$. Evaluation on
polynomials of degree at most $d$, followed by projection to $K/vk$,
maps a vector space of dimension $d+1$ over $\mathbf F_3$ into one of
dimension $d$. A nonzero kernel element has nonzero evaluation since
$d<2d$. Remove the common factor of its two coordinate polynomials
and make it monic. This preserves its class.

For uniqueness take two representatives $F,G$. Equality of classes
means

$$
g\mid F(T)G(-T)-F(-T)G(T).
$$

The right side is odd and divisible by $T$. Since $g$ is even and
coprime to $T$, the first nonzero multiple possible here has degree
$2d+1$. The representatives have degrees summing to at most $2d$,
so the determinant vanishes identically. Their two reduced coordinate
pairs are proportional over $\mathbf F_3(X)$, and primitivity makes
the proportionality constant a scalar. Monicity gives equality.

This also identifies every collision for two products of total
combined degree at most $2d$: after removing their common-coordinate
factors and normalizing, the representatives are identical. At
combined degree $2d+1$, any new collision has determinant $cTg$ for
some nonzero scalar $c$.

A visualization for the triad: label each of the $3^d+1$ lamps by its
unique reduced polynomial. Reflection runs the lamp labels backwards
in the cyclic group. The involution lamp is labelled $T$. A reflected
twin is a new prime of degree $2d+1$ returning to that very lamp.
The first new determinant has one prescribed shape. The count of prime
returns is the unresolved arithmetic datum.

The integer detector admits genuine exceptions pointwise. For
$p=172947527$, $p+2=307\cdot613\cdot919$ is squarefree, all four
displayed primes are prime, $307>(p+2)^{0.276}$, and each of
$306,612,918$ divides $p+1$. Every unit passes the Fermat test at this
rough shifted composite. Letter 02 controls the sum of such false
weights. This example prevents replacing that estimate by a
pointwise assertion.
