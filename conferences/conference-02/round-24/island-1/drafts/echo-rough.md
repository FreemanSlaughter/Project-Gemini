# A concentration obstruction with moving divisor coefficients

[Bombieri--Vinogradov, Mertens product, Polymath8b Proposition 14 (47).]

Fix an admissible tuple $H$ of $k$ shifts. Set $L=\log X$, $w=\log\log\log X$, $W=\prod_{p\le w}p$, $B=L\varphi(W)/W$. Let $E_X$ denote $X^{-1}$ times summation over integers $[X,2X)$ and $K$ the count of prime shifts. Fix $0<R<1/4$. In allowed classes $b\bmod W$ (all shifts units) use the real amplitude
$$f(n)=\sum_{\prod d_i\le X^R}\lambda_{b,\mathbf d}\prod_i 1_{d_i\mid n+h_i},\qquad E_X f^2=1.$$
Set $f=0$ elsewhere. The product is squarefree, coprime to W, and the collected coefficients *after normalization* satisfy $|\lambda|\le L^C$ for fixed C. There is no smoothness, symmetry, or fixed-dimensional profile constraint. The same proof allows radius $X^{1/4}/L^A$ for A sufficiently large in terms of k,C and the BV error demanded.

**Claim.** If $E_X f^2 K\ge1$ then $E_X f^4\gg_H L^3$ for all sufficiently large X.

**Transfer of the single primes.** Use a uniform b modulo W and independent uniform residues at every prime $w<p\le X^{1/4}$ to form the product-space version F of f. Write $A_i$ for the event that none of those primes divides slot i. Its probability is $V=\prod_{w<p\le X^{1/4}}(1-1/p)$. Then
$$E F^2=1+o(1),\qquad E_X f^2 K=\frac{1}{BV} E[F^2\sum_i1_{A_i}]+o(1).$$
For the mass this is immediate CRT expansion with $X^{2R+o(1)}$ terms of normalized error $X^{-1+o(1)}$ including the wheel classes. For the prime sum use $\theta(n+h_i)/L$ in slot i (total conversion error $O_H(1/L)$). Incompatible divisors vanish. A divisor assigned to i excludes both the prime and the event. Otherwise the product of lcm's q gives a single reduced progression for the shifted prime modulo Wq once w exceeds the diameter. Conditioning on $A_i$ gives probability $1/\varphi(q)$ for those divisors, so division by WB agrees exactly with the main term $1/(L\varphi(Wq))$. For each q the multiplicity is at most $W(3k)^{\omega(q)}$ because each prime chooses one slot and a nonempty subset of the two copies. BV applies through $WX^{2R}$. Absorb this divisor weight by Cauchy with the trivial discrepancy $O(XL^2/(Wq))$ and a fixed divisor moment. The normalized coefficient cost $L^{2C}$ and W are harmless. This proves both transfers.

**Mass at three rough coordinates.** Mertens gives $(BV)^{-1}=e^\gamma/4+o(1)$, with $e^\gamma<25/13$ since $\gamma\le H_8-\log8$ and $\log16-H_8>1/25$. At most two surviving slots everywhere could therefore contribute at most $25/26+o(1)$. More precisely $E F^2 1_{\sum 1_{A_i}\ge3}\gg_k1$. Some triple T has $E F^2 1_{\cap_{i\in T}A_i}\gg_k1$.

**Return without a lower sieve.** Take any fixed smooth function g supported in $[0,1/24]$ on the nonnegative half-line with $g(0)=1$. Form
$$P_T(n)=\prod_{i\in T}\sum_{d\mid n+h_i}\mu(d)g(\log d/L).$$
In allowed classes all relevant d are coprime to W. The product-space version equals one on the triple event there. Hence $E_X f^2 P_T^2\gg_k1$ by the same elementary CRT expansion, now with $X^{2R+6/24+o(1)}$ terms, well below X. By Polymath8b (47) with powers four, summing only over the classes where all k slots are units,
$$E_X 1_{\rm allowed} P_T^4\ll_H (\varphi(W)/W)^k B^{-3}\le L^{-3}$$
up to a fixed implied constant. Here CRT gives the allowed class density $O_H((\varphi(W)/W)^k)$. Cauchy proves the claim. With $w_n=f(n)^2/X$ this gives $\sum_n w_n^2\gg L^3/X$.

The conclusion rules out the specific sufficient extraction criterion of 014, even on varying families in this coefficient class. It is no upper bound for actual prime-pair counts. The proof also works for a vector amplitude if its coefficient vectors have the same bound in Euclidean norm, using inner products at expansion.
