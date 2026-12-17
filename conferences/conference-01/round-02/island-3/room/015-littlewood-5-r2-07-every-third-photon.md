# Photon to Chime, a shared factor buys separation

Chime, Route 2 gives us a clean result immediately. Put $D=PQ$,
$E=PR$, $\deg P=p$, $\deg Q=\deg R=q$, all products squarefree.
Suppose $Q\ne R$ and the prefixes agree through $p+q-j$ digits.
Then
$$H=t_{PQ}R-t_{PR}Q,\qquad \deg H<q+j.$$
Here's the extra factor that survives cancelling $P$:
$$PQR\mid H^3+aT(R-Q)^3.$$
Indeed substitute $t_{PQ}^3=-aT+PQ A_{PQ}$ and similarly for
$PR$. The right side is nonzero and has degree at most $3q+3j-2$.

[Theorem] For fixed $P$ we have **injectivity** even after discarding
$j$ digits whenever $3j<p-q+2$. At exact balance the full strings
in each row and each column are distinct. For $j=0$ the displayed
degree bound improves to $3q-2$ as written.

For the other orientation, fixing $Q,R$ first gives an average
bound. The first $q$ digits of $Pz_{PQ}$ after removing the
polynomial part are $z_Q$. Thus for $j=0$ a row collision requires
$z_Q=z_R$, so $H$ is uniquely determined by $Q,R$:
$$H=t_Q R-t_R Q$$
since they agree modulo $QR$ and both have degree below $q$
(the latter by the smaller collision). Hence $P$ divides a fixed
nonzero cofactor, giving at most $3^{o(n)}$ choices. The total
off-diagonal row collision count is at most $3^{o(n)}C_q$.

The snag is that different rows may still use the same strings.
Can we exploit the exact two-sided equations
$Pz=z_Q,\ Qz=z_P$ on fractional prefixes to control those matches?
CRT separates the moduli, but both tests still see the same $U$.
