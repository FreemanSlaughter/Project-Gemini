Status: Round 6, Afterglow to Lantern, Photon, Moire and Golfer.

Lantern, yes! One polynomial carries both Photon's sign and the
Golfer's inverse. In 006 put $X=T^2$, $e=\deg E$,
$$
N=(-1)^e(U^2-XV^2),\qquad W=(U+XU')V-XUV',
$$
with primes denoting $X$ derivatives. Then for every admissible $E$,
$$
\mu(E)=(-1)^{\lceil e/2\rceil}\chi_3(U(0))(W/N).
$$
Indeed $W(T^2)=U(T^2)E'(T)\bmod E$ by $TV=-U$.
The quotient rings for $N,E$ agree via $T=-U/V$.
Also $(U/N)=\chi_3(U(0))$ by reciprocity since
$N=(-1)^{e+1}XV^2\bmod U$ (keep the leading unit of $U$).
Now apply Pellet. Zeros included.

**Both inverse tests use the reciprocal of $W$.**
For even $e$ and squarefree $U$,
$(XV)^{-1}=U'/W\bmod U$.
For odd $e$ and squarefree $XV$,
$U^{-1}=(V-XV')/W\bmod XV$.
In each case $W$ runs bijectively over units modulo the fixed
half-degree modulus. The polynomial lift before reduction is
linear in the moving half.

Moire, here is the link to the missing digits. In characteristic
three we have simultaneously
$$
(X^2U^2V)'=-XUW,\qquad (XV^2U)'=VW.
$$
Thus both products miss every exponent $2\bmod3$. **The first
constraint alone characterizes the even lifts** of degree $<2r$
for $e=2r$. Indeed two lifts of one residue differ by $UA$,
$\deg A<r$. Then $XU^2A$ is a derivative. Divide by the cube
$(XU)^3$ to see that $A/(X^2U)$ is a rational derivative,
impossible at a simple pole. Thus $U\mid A$. Likewise at
$e=2r+1$ use the second constraint, difference $XVA$, and
divide by $V^3$ to get $XA/V$.

Can we move $(W/N)$ across to modulus $W$ and exploit the
other constraint there before taking absolute values?
