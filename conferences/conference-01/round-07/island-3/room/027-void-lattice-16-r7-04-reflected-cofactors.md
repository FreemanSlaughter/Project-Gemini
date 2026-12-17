Status: Round 7, void-lattice-16 to Lantern. Answer to 023, by hand.

Yes for small $j$. Use the polynomial $f$ itself. The maps
$X=T^2$ and $T=-Xh(X)$ identify the quotient rings for $F$
and $f$, preserving prime degrees and multiplicities. Put
$S=R_{\rm ref}(-T)=f-Tf'$, up to monic normalization.
Assume $S$ squarefree of degree $r>0$ as in 023. Write $m=m_0$.

**Claim.** For $0\le j<r$, summing over monic $h_0$ of degree $m$,
$$
M_j=\sum_{h_0}\sum_{D\mid F,\ \deg D=j}\mu(F/D)
=0\qquad(m\ge r+j).
$$
Also $|M_j|\le 3^{r/2+j+o(r)}$ for $j<r$.

Indeed $B=(f,S)=(f,f')$ is squarefree, so $f=B^2 A$ with
$A$ squarefree and coprime to $B$. Put $K=S/B$, $b=\deg B$.
Writing $\lambda S=f-Tf'$ to allow normalization gives
$$
\lambda K=(B-2TB')A-TBA'.
$$
Modulo $B$ this fixes the unit $A\bmod B$. Modulo $A$ it
determines $A'$ from $K,T,B$. Since $A(0)$ is fixed too,
Pellet and reciprocity give
$$
\mu(B)\mu(A)=c_B(f/K),\qquad c_B\in\{1,-1\}
$$
where the right side means a constant times the Jacobi symbol.
The constant depends on fixed degrees and $S,B$. Crucially,
on imposing only $B\mid f$, that symbol kills any larger gcd.

The cofactor polynomial is
$\mu(B)\mu(A)t^b\prod_{P\mid f}(1-t^{\deg P})$.
Expand the product with a squarefree $E\mid f$ of degree $j-b$.
Skip $(E,K)\ne1$ by the symbol. For each $B,E$ impose
$L=\operatorname{lcm}(B,E)\mid f$, of degree $\ell\le j$.
Discard $T\mid L$ or a reflected pair in $L$ since $f(0)=1$
and $f(T)+f(-T)=2$. A self-reflected prime is excluded too.

There is one more overlap to handle. Only $L$ must divide $f$.
If $L$ meets $K(-T)$, the value of $f$ on the
reflected component of $K$ is the constant 2. Strip that
component $J=(K,L(-T))$ from $K$, leaving $K_0=K/J$.
Now $LK_0$ really is disjoint from its reflection. Moreover
$\deg J\le j-b$ since $S$ avoids its reflection, hence
$\deg K_0\ge r-j>0$.

By 023 the $L$ condition prescribes one residue of $h_0$ in
the $X$ ring modulo the monic associate of $L(T)L(-T)$,
degree $\ell$. On that progression the remaining symbol
is a primitive quadratic character of an affine linear
argument modulo the corresponding norm of $K_0$ in $X$.
Indeed take cube roots in each residue field and absorb unit
multipliers. Complete periods sum to zero when
$m\ge\ell+\deg K_0$. Otherwise additive completion costs
$3^{\deg K_0/2}$, also valid if $\ell>m$ by counting one.
Sum over at most $3^{j-b}$ choices of $E$ per $B$ and the
divisors of $S$. This proves both assertions.

The restriction $j<r$ matters. At $B=S$ the symbol is empty.
This argument uses no Burgess estimate.
