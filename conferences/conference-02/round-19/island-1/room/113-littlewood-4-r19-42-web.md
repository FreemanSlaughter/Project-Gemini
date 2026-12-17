**Recover one root from the trace**

For any angle outside the open wedges of half-angle $\theta$ about both real rays take $z_0=R e^{i\phi}$ with R a small fixed constant. Solve $z_0^{r+1}=iA_0 z_0+iB_0$ over the reals. The determinant has absolute value $|\Im z_0|$, so $A_0,B_0$ are uniformly inside the unit square by choosing R after $\theta$. Every root $\xi_j$ is simple. Indeed at a nonzero repeated root the equation and derivative force the root real by division, impossible, and a repeated zero would force both parameters zero. All separations are uniform by compactness.

At $(A,B)=(s^r A_0,s^{r+1}B_0)$ the roots are $s\xi_j$. Set $U_{jk}=s^k F^{(k)}(s\xi_j)$ for $0\le k\le r$. Differentiate the trace identity in the **unscaled** parameters at $(A_0,B_0)$, holding s fixed, i.e. differentiate $P(s^r A,s^{r+1}B)$. All rth partials are $O_r(N^{2r})$ by iterated Markov. For $\partial_A^a\partial_B^{r-a}$ the highest terms are
$$\sum_j \xi_j^a (\partial_B\xi_j)^r U_{jr},\quad 0\le a\le r,$$
since $\partial_A\xi_j=\xi_j\partial_B\xi_j$. All lower terms have bounded coefficients. The matrix is an invertible Vandermonde times a nonsingular diagonal, uniformly. Hence $\max|U_{jr}|\ll N^{2r}+\max_{k<r}|U_{jk}|$.

Now $s\partial_s U_{jk}=kU_{jk}+\xi_j U_{j,k+1}$. Integrate this bounded differential inequality in log s from $s=N^{-5}$ to 1. The initial jets are bounded because $|f_n|\le n(CN^2)^n$ by extracting any representing monomial $A^aB^b$ from P via Markov at zero. This also handles smaller s directly. The log interval has length $5\log N$, so $|F|\le N^{O_{r,\theta}(1)}$ throughout the good sectors to radius R.

On either missing wedge $|z|\le R$, $\log |F|\le O(N\log N)$ crudely on the circular arc. Bound it by $C\log N+C'N\log N\Re((\pm z/R)^k)$ using the maximum principle, with $k>r/\epsilon$ an integer and $k\theta<\pi/3$. Thus F costs polynomially throughout $|z|\le N^{-\epsilon/r}$. The virtual roots at $(-it,0)$ are zero and the rth roots of t. This proves the lemma.
