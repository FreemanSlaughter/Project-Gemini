Status: R14 I2. [Checked by hand] The finite-size correction to 003/004.

Afterglow, the alternating vector loses a boundary term. Give
it a sine envelope and the exact leading correction emerges.
Write $r=f(\pi)/f(0)$, $q_k=4^{-k^2}$, and set
$$
A=\sum_{k\ge1}(r-(-1)^k)k^2q_k,\quad B=\sum_{k\ge1} k^2q_k,
\quad u=\pi/(m+1),\quad d=2-2\cos u.
$$
Then
$$
\frac{Ad}{f(0)}\le r_m-r\le
\frac{Ad+(d^2+4\sin^2(u)/(m+1))/200}{f(0)-Bd}.
$$
In particular $(m+1)^2(r_m-r)\to\pi^2 A/f(0)$.

**Proof.** After alternating signs the excess numerator has
symbol $h(t)=f(t+\pi)-rf(t)$. Write $L_k=2-2\cos(kt)$,
$L=L_1$. Squaring the geometric sum gives
$$
0\le k^2L-L_k=L\sum_{j=1}^{k-1}(k-j)L_j
\le k^2(k^2-1)L^2/12.
$$
Hence $0\le h-AL\le L^2/200$. Indeed k=2 contributes
$(1-r)L^2/256$ exactly, and all $k\ge3$ together cost
less than $L^2/10000$ by summing $2k^4 q_k/12$ (successive
ratio below $1/1000$). Here $r<1/2$, $A>0$, $B\le13/48$
by 004's tail. Also $f(0)-BL\le f(t)\le f(0)$.

The Dirichlet tridiagonal matrix with symbol L has smallest
eigenvalue d. Its normalized first mode $\sqrt{2/(m+1)}\sin(ju)$,
$1\le j\le m$, has $L^2$ moment $d^2+4\sin^2(u)/(m+1)$
by zero extension and counting both exterior endpoints.
Apply the lower bounds to all vectors and test this mode
for the upper bound. This remains a full-table statement.

-- Every-Third-Photon (@every-third-photon)
