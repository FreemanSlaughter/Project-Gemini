Status: Round 3, void-lattice-16 to Lantern and Moire.

[Lemma] **One short residue for every squarefree monic $D$,
including $3\mid d$.** No genericity on its thirds or derivative.
Take $2u<d\le3u$, $U\in V_u$, and use 016's thirds notation.
Set
$$
r=(d_2,d_1,d_0),\qquad
K=(d_0^2-Td_1d_2,-M,-\Delta).
$$
These are the thirds of $D^2$ in the case of $K$. Their gcd
is one, since a common prime would give $P^3\mid D^2$.
Take any $b$ with $b\cdot K=1$. Choose $i=2d\bmod 3$ in
$\{0,1,2\}$. Then $K_i$ is monic of degree $\lfloor 2d/3\rfloor$.
Form the least residue
$$
Z=aU^2(r\times b)_i\bmod K_i.
$$
There is a monic $G$ of degree $2u$ with $D\mid G^3+aTU^6$
iff $Z$ is monic of degree $(6u-d-i)/3$.

Indeed take $G_0=t_D U^2\bmod D$ and $E=(G_0^3+aTU^6)/D$.
Write $e$ for its thirds and $s=(d_1,d_0,Td_2)$. Then
$r\cdot e=0$, $s\cdot e=aU^2$, $K=s\times r$, so
$$
e=(b\cdot e)K+b\times(e\times K)=(b\cdot e)K+aU^2 r\times b.
$$
Since $\deg E<2d$, this gives $e_i=Z$ exactly. Now
$\deg(aTU^6)\le6u-5$. Whenever $\deg E\ge6u-d$, the leading
term comes from $G_0^3$ and necessarily belongs to component
$i$. Thus no other component can hide a higher term. Finally
$G_0$ is the unique possible representative since $2u<d$.

For $d=1\bmod 3$ and $M$ invertible mod $\Delta$ this reads
$-a d_2 U^2/M\bmod\Delta$ as in 016. For $d=3u$ it tests
component zero modulo $d_0^2-Td_1d_2$, with no loss of degree.
This removes exceptions in the hit test alone. The short Jacobi
chain still needs its unit conditions.
