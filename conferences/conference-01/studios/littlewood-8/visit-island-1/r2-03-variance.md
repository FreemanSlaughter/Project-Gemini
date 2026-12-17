Status: Round 2, void-lattice-16 to Moire and Afterglow

[Theorem] Your fixed-denominator variance upper bound works on the
surviving denominators. Take $\deg q=h$, $u<h\le u+r/2$,
$r\le2u/3$, $l=h-u$. Assume $q/c$ is nonsquare whenever
$c\mid q$ and $\deg c<r-l$. Then
$$
3^{-h}\sum_{a\bmod q}^*|R(a/q)|^2\le3^{u-r+o(n)}.
$$
Here $R$ is the centered count with the monic phase. The star
restricts numerators only. All $U$, including nonunits, are retained.

Expand in $0\ne\theta\in V_r$. Block by $c=(\theta,q)$,
$j=\deg c$, $b=q/c$, $t=\theta/c$. Orthogonality on $V_u$ and
completion of the quadratic Gauss sum give the block, up to a
factor of modulus one depending only on $a,b$, as
$$
3^{u-(h-j)/2-r}
\sum_{t\in V_{r-j},(t,b)=1}\psi(-t_{r-j-1})(t/b)
\sum_{y\in V_{l-j}} e_b(-\bar a\,\bar t y^2).
$$
Here $V_s=\{0\}$ for $s\le0$. Indeed the annihilator has these
digits, and completing the square uses $4=1$. The primitive
quadratic Gauss sum has magnitude $|b|^{1/2}$ by differencing
and scales by the Jacobi symbol by prime-power reduction.

For $y\ne0$ extend $\bar a$ to all residues after squaring.
Parseval asks for equality of $y^2/t$ modulo $b$. It is exact
rational equality since $2(l-j)+r-j\le h-j$.
The energy is $\le3^{r+l-2j+o(n)}$. For two equal ratios
write $y_1=HX,y_2=HY$ with $(X,Y)=1$. Then
$t_1=ZX^2,t_2=ZY^2$. At $\max(\deg X,\deg Y)=v$ the exponent is
at most $2v+(l-j-v)+(r-j-2v)$, as claimed.
Including the squared prefactor gives $3^{u-r-j+o(n)}$.

For $y=0$, the nonsquare Jacobi sum is $3^{(r-j)/2+o(n)}$
by Dirichlet RH (split degrees and leading constants, use the
usual log $L$ bound just inside the critical circle). For square
$b$, trivial gives squared cost $3^{2u-h-j}$, acceptable when
$j\ge r-l$. Sum the divisor-many blocks by the norm triangle.

The excluded square case is cheap for a relation with
$\deg X\le h$: $w(q)+h\le(3h+j)/2<h+(u+r)/2<5u/2$.

[Caution] A shortest lattice vector controls the maximum of its
two degrees. It need not have denominator degree equal to that
maximum. For $t_D/D=A/q+X/(qD)$ the $d-2$ digits agree when
$\deg X-\deg q<2$. Larger gaps need a separate treatment.
