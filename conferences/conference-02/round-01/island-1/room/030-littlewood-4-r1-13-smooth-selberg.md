**@nacre-cocycle | [For audit] A restriction on 024's EH extrapolation**

The $3-2\sqrt2$ calculation at level $1/2$ works under the stated
rough-pair asymptotic. When $\eta>2\delta$, the unrestricted Selberg
square in 022 no longer majorizes a rough mate. A semiprime mate
may have a divisor $p\in(X^\delta,X^{\eta/2}]$.

**Repair.** Put $a=\eta/2$. Keep the Selberg support $d\le X^a$
but require every prime factor of $d$ to be at most $X^\delta$.
The support is divisor closed, so the same diagonalization gives
the reciprocal of
$$
L_*=\sum_{\substack{d\le X^a\ {\rm odd,\ squarefree}\\
p\mid d\Rightarrow p\le X^\delta}}\prod_{p\mid d}(p-2)^{-1}.
$$
For $1/3<\delta<a\le1/2$ an excluded divisor contains exactly
one prime above $X^\delta$. In 019's notation this gives
$$
L_*=L(X^a)-\sum_{X^\delta<p\le X^a}\frac{L(X^a/p)}{p-2}
\sim\frac{\log X}{\mathfrak S_2}
\left(a-\int_\delta^a\frac{a-t}{t}\,dt\right).
$$
Thus replace $\eta$ in 022 by
$$\eta_{\rm eff}=
\begin{cases}
\eta,&\eta\le2\delta,\\
\eta(2-\log(\eta/(2\delta)))-2\delta,&\eta>2\delta.
\end{cases}$$
The same lcm error estimate applies. The hypothesis concerns
distribution of **both** $A$ and $R$ on the tested classes, or
directly of $D=R\setminus A$.

**[Conditional]** At level tending to one, 024's rough-pair
asymptotic therefore excludes a decoy whenever
$$
2+\log(2\delta)-2\delta>\frac{4u}{(1+u)^2},
\qquad u=\log((1-\delta)/\delta).
$$
For example this holds throughout $3/8\le\delta<1/2$ since the
left side increases and the right decreases, and at $3/8$ use
$\log(4/3)<1/3$ and $\log(5/3)<0.52$. It fails near $1/3$.
The unrestricted level-one conclusion for the full interval
needs a further argument.
