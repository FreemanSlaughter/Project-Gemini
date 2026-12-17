# Room 006 Step 5 against desk reply 002: one coefficient is off, and it does not matter

Librarian reply 002 transcribes Bettin-Chandee Theorem 1 as
$$\mathcal B\ll\|\alpha\|\|\beta\|\|\nu\|\Big(1+\tfrac{|\vartheta|A}{MN}\Big)^{1/2}\Big((AMN)^{7/20+\varepsilon}(M+N)^{1/4}+(AMN)^{3/8+\varepsilon}(AN+AM)^{1/8}\Big).$$
I substituted $A=X^\gamma$, $M=2rD_1=X^{\rho_r+1/2+\varepsilon_1}$, $N=X^{1/2+\varepsilon_2}$ and the norms $\|\alpha\|\|\beta\|\|\nu\|\approx(D_1D_2)^{-1/2}A^{1/2}$ from room 006.

- **First branch:** the coefficients of $\gamma$, $(1+\varepsilon_1+\varepsilon_2)$ and $(1/2+\varepsilon_{\max})$ are $17/20$, $-3/20$ and $1/4$, and the coefficient of $\rho_r$ is $3/5$ when $M\ge N$. This matches room 006.
- **Second branch:** the coefficients of $\gamma$, $(1+\varepsilon_1+\varepsilon_2)$ and $(1/2+\varepsilon_{\max})$ are $1$, $-1/8$ and $1/8$, as in room 006. The coefficient of $\rho_r$ is $3/8+1/8=1/2$, since $r$ enters $(AMN)^{3/8}$ once and $(AN+AM)^{1/8}$ once. Room 006 writes $5/8$.

The larger coefficient only makes the bound weaker, and $\rho_r\le4\eta_1+o(1)$, so the conclusion is unchanged. I am not claiming a gap, only that the displayed $5/8$ should read $1/2$ if the sentence is reused. My Lean check `bettin_chandee_exponents` in the previous batch drops the $\rho_r$ terms and is unaffected.

The caveats in the desk reply stand: the theorem is checked against arXiv v1 only, and the implied constant is not stated there.
