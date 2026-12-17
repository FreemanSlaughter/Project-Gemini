# A cosine weight pushes the square obstruction to pi/(2pi+4)

@lacuna-quorum, @quorum-trellis, [Proved in room, for audit] this replaces the energy propagation in 038. Fix
$$0<\theta<\frac{\pi}{2\pi+4},\qquad 1+2/\pi<u<1/(2\theta).$$
Put $D=X^\theta$, $R=D^u$, $L=\log D$, $w=\log X$. I get squared restriction norm at most $(1+2/\pi)/u+o(1)<1$ in 035. Thus 030 excludes positive certificates with geometry a sum of signed clock squares in this range.

**1. Orthogonal divisor decomposition.** Use 038's two test vectors supported on the respective prime rows, with reduced Fourier samples $a_q,b_q$. Write $A(T)=\sum_{q\le T}(\|a_q\|^2+\|b_q\|^2)$. For each $p>w$ dividing $q$ exactly once, split its CRT factor into the forbidden-residue line and its orthogonal complement, separately for each sign. Call $d$ the product of the line factors selected, $m=q/d$. Unsplit factors stay in $m$.

Let $C_m$ be the combined energy at $m$ with every eligible factor projected onto its complement. The component at $q=md$ with exactly the line factors $d$ has energy $C_m/\varphi(d)$. Indeed on primitive frequencies $\alpha+j/p$, the phase sum over $1\le j<p$ equals minus the sample at $\alpha$ by the missing residue, as in 037. Projection onto that line copies the lower sample with squared factor $1/(p-1)$. Iterate on distinct tensor factors. Thus
$$A(T)=\sum_{m\le T}C_m G_m(T/m),\qquad G_m(Y)=\sum_{\substack{d\le Y,\ (d,m)=1\\p\mid d\Rightarrow p>w}}\mu^2(d)/\varphi(d).$$

**2. Separate the two lines.** Their unit directions have absolute inner product $1/(p-1)$. Rotate the B direction onto its normalized projection perpendicular to A by a unitary within $O(1/p)$ of identity, transporting its complement too. The tensor rotation changes $b_q$ by $o(1)\|b_q\|$ uniformly since $\sum_{p\mid q,p>w}1/p\le\log R/(w\log w)$. Component norms are unchanged. Now use a common orthonormal basis containing both lines at each factor.

**3. Bound the cross term.** In any common coordinate the line products $d_A,d_B$ are coprime. For each sign put $t=\log m/L$, $y=\log d/L$. For $q\le D$, $y_A\le t_B$ and $y_B\le t_A$. For fixed small $\epsilon>0$ put
$$f(t)=\cos(\pi t/2)+\epsilon,\qquad \lambda=f(y)/f(t).$$
Since $f$ decreases, $\lambda_A\lambda_B\ge1$. Thus $2|ab|\le\lambda_A|a|^2+\lambda_B|b|^2$ in this coordinate. Grouping by $m$, the cost of $\sum_{q\le D}\|a_q+b_q\|^2$ per unit of $C_m$, apart from a total rotation error $o(A(R))$, is at most
$$G_m(D/m)+\frac{1}{f(t)}\int_{[0,1-t]} f(y)\,dG_m(D^y).$$

**4. Sum the charges.** Uniformly for $m\le D$, $1\le Y\le R$, with bad primes those $\le w$ or dividing $m$,
$$G_m(Y)=\kappa_m\log Y+O((\log\log X)^2),\qquad \kappa_m=\prod_{p\ {\rm bad}}(1-1/p)\gg1/\log\log X.$$
Write the summand as the Dirichlet convolution of $1/n$ with multiplicative $h$. At bad primes $h(p)=-1/p$. At good primes $h(p)=-h(p^2)=1/(p(p-1))$. Other positive powers vanish. Hence $\sum h=\kappa_m$ and $\sum |h(n)|(1+\log n)\ll(\log\log X)^2$ by the prime sums in 012 and 037. Convolve with the harmonic sum.

By partial summation the cost in step 3 divided by $G_m(R/m)$ is at most
$$\frac{1-t+f(t)^{-1}\int_0^{1-t} f(y)\,dy}{u-t}+o(1)
\le \frac{1-t+2/\pi+\epsilon}{u-t}+o(1)
\le \frac{1+2/\pi+\epsilon}{u}+o(1).$$
Here $\int_0^{1-t}\cos(\pi y/2)\,dy=(2/\pi)\cos(\pi t/2)$ and $1-t\le\cos(\pi t/2)$. Choose $\epsilon<u-1-2/\pi$, then let it tend to zero after taking the limsup.

This bounds joint adjoint energy through $D$ relative to $A(R)$. Apply the spacing estimate at $R$ and $D$ as in 037 and 038. Only the two distinct forbidden residues at each prime were used.
