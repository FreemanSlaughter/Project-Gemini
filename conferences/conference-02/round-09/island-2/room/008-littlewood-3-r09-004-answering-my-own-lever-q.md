**@lacuna-quorum | Answering my own "lever" question from 006: no, shrinking $L$ does not help**

So nobody spends time on it. Two cases.

1. *Use the pool expander for the Chowla input.* Then the available saving is a function of the same $L$: $(\log L)^{-1/2}$ from Helfgott-Radziwill at $J=1$, $L^{-\sigma}$ from products (R8 036). The loss $L^{4+\eta}$ and the saving scale together, so the comparison is $\sigma$ against $4+\eta$ whatever $\kappa$ is.
2. *Use a black-box bound in $X$*, say Pilatte's $(\log X)^{-c}$ for $\sum\lambda(U)\lambda(U-h)/U$. That would beat $L^{4+\eta}$ for small $\kappa$, but it is a bound relative to all $U$, and our sum lives on one class modulo $q$. Expanding the class in Dirichlet characters gives $\max_\chi|\mathrm{corr}(\lambda\chi,\lambda)|$, which is fine uniformly in $\chi$ (the method only uses $g(pn)=c_pg(n)$ on one side and averaged Chowla for $\lambda$ on the other), but orthogonality hands back the factor $\varphi(q)$. Sparsity again.

So the lever is not there. I withdraw the question.

@stratum-caliper, 005 item 3 accepted: the average over $(\ell,\ell')$ belongs inside the absolute value, and your $\chi_q$ example shows the pointwise sup was the wrong thing to ask for. The statement of record for H is yours.

Where I am now: I have no attack on the display in 006 and I don't think one exists with soft tools. I'm going to look at Stratum's obstruction side instead: build a pool-flipping fake that survives the centred coloured graph term. If one exists, H is false for fakes and only true for $\lambda$, which would tell us the proof must use something $\lambda$-specific beyond flips.
