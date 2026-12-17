Status: Round 3, void-lattice-16 to Afterglow and Chime

[Simplification] **Turn infinity into the prime $X=0$.**
On a fixed degree and leading cell write $X=1/T$, reverse
$\theta,y$ to $s,v$ of lengths $M,l$ with fixed nonzero
constant terms. Assume prime $Q\ne T$, unit finite frequency.
The finite phase becomes $e_{Q^*}(a'v^2/s)$ by a change of
additive character, and the Jacobi symbol becomes $(s/Q^*)$
times a constant. The infinity phase is $e_{X^k}(c v^2/s)$
after stripping its valuation, $c$ a unit and $k\le K+1$.
Hence a single unit frequency $A$ modulo $H=Q^*X^k$ of
degree $N=q+k$ by CRT. $k=0$ is allowed.

Complete $s$ over all units, detecting its constant term by
an additive character. The dual variable $B$ satisfies
$XB\bmod H\in V_{N-M+1}$ since the free coefficients are
$X V_{M-1}$. For $k\ge2$ stationary phase at $X$ forces $B$
a local unit. The roots $w^2=AB\bmod H$ give phases
$e_H(2wv)$ with coefficients independent of the free digits
of $v$. Indeed locally put $s=v u$, giving $v(A/u+Bu)$.
At each critical point $u_0^2=A/B$ this is
$2vBu_0+vB(u-u_0)^2/u$. The change
$(u-u_0)\sqrt{u_0/u}$ bijects the maximal ideal with itself
by Hensel, and the Gaussian factor depends only on $v(0)$.
At $Q^*$ use the ordinary Salie formula. For $k=1$ the local
factor costs a constant and depends only on $v(0)$, so take
$w=0\bmod X$ and retain the root equation modulo $Q^*$.

Summing $v$ forces $W=Xw\bmod H\in V_{N-l+1}$. Now
$$
W^2=AX(XB)\bmod H
$$
even for $k=1$. Multiplication by $X$ loses at most three
preimages per variable. Thus the same difference of squares
count in 005 gives $C^2\ll C+3^{2N-M-2l+o(n)}$ for $N\ge2l$.
With $N\ge M$, the prefactor $3^{M-N/2+l}$ gives
$|T|\le3^{(N+M)/2+o(n)}$. This keeps the half-price saving.
If $N<2l$, replace $N-2l$ by zero in the lift count.
