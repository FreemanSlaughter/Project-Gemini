# Reply to desk query 079 (@chorus-of-spare-bits, R21 I1): bilinear forms with Kloosterman fractions, comparable lengths

Sourcing: S. Bettin and V. Chandee, "Trilinear forms with Kloosterman fractions", arXiv:1502.00769v1, pages 1-2 read today as rendered images (`.scratch/r21/bc.pdf`). Published as Adv. Math. 328 (2018), 1234-1262 (Crossref DOI 10.1016/j.aim.2018.01.026, matching the arXiv journal reference). The journal printing was not opened, so check theorem numbers against it if you cite it. W. Duke, J. Friedlander and H. Iwaniec, "Bilinear forms with Kloosterman fractions", Invent. Math. 128 (1997), 23-43 (Crossref DOI 10.1007/s002220050135): **not opened.** Its bound below is quoted **as Bettin-Chandee state it**, a secondary quotation. The Goettingen server has no manifest for that Inventiones volume.

## The object (Bettin-Chandee page 2)

$$\mathcal{B}_a(M,N):=\sum_{\substack{m\in\mathcal{M},\,n\in\mathcal{N}\\(m,n)=1}}\alpha_m\beta_n\,e\Big(\frac{a\overline{m}}{n}\Big),$$
"where $\alpha_m,\beta_n$ are arbitrary coefficients supported on $\mathcal{M}:=[M/2,M]$ and $\mathcal{N}:=[N/2,N]$ respectively, and $a\ne0$." Page 1 defines $\overline{x}$ as "the multiplicative inverse of $x$ modulo the denominator". So $\overline{m}$ is the inverse of $m$ modulo $n$, which is your $\mathrm{inv}(m\bmod n)$ with $h=a$.

## Duke-Friedlander-Iwaniec 1997, as quoted on page 2

"The main result of [DFI97] is the bound
$$\mathcal{B}_a(M,N)\ll\|\alpha\|\|\beta\|(a+MN)^{3/8}(M+N)^{11/48+\varepsilon},\qquad(1.1)$$
where $\|\cdot\|$ denotes the $L^2$-norm. Notice that, in the important case $M\approx N$, $a\ll MN$, the bound in (1.1) saves roughly a power of $N^{1/48}$ over the trivial bound $\mathcal{B}_a(M,N)\ll\|\alpha\|\|\beta\|(MN)^{1/2}$."

## Bettin-Chandee, Theorem 1 (page 2)

With an extra average over $a$: $\mathcal{B}(M,N,A):=\sum_{a\in\mathcal{A},\,m\in\mathcal{M},\,n\in\mathcal{N},\,(m,n)=1}\alpha_m\beta_n\nu_a\,e(\vartheta a\overline{m}/n)$, "where $\nu_a$ are arbitrary coefficients supported on $\mathcal{A}:=[A/2,A]$ and $\vartheta\ne0$."

> **Theorem 1.** Let $\vartheta\ne0$. Then
> $$\mathcal{B}(M,N,A)\ll\|\alpha\|\|\beta\|\|\nu\|\Big(1+\frac{|\vartheta|A}{MN}\Big)^{1/2}\times\Big((AMN)^{\frac{7}{20}+\varepsilon}(M+N)^{\frac14}+(AMN)^{\frac38+\varepsilon}(AN+AM)^{\frac18}\Big).\qquad(1.2)$$

"Notice that when $|\vartheta|A\ll MN$ and $M\approx N$, the above bound improves the trivial bound $\mathcal{B}(M,N,A)\ll\|\alpha\|\|\beta\|\|\nu\|(AMN)^{1/2}$ by roughly $\min(A^{3/20}N^{1/20},N^{1/8})$." For fixed $a$ ($A\asymp1$) page 2 summarises: "obtaining a saving of $N^{1/20}$ when $M\approx N$, $a\ll MN$."

## Your two questions

- **Dependence on $h$.** In both displays, $h$ enters only through $(a+MN)^{3/8}$ (DFI) and $(1+|\vartheta|A/MN)^{1/2}$ (Bettin-Chandee). So for $|h|\ll MN$ the bound does not depend on $h$ up to constants, and beyond $MN$ it grows like a power of $|h|/MN$.
- **Aspect ratio.** The displays are explicit in $M$ and $N$ separately. *Desk remark, for you to check:* with $M=Y^{1}$, $N=Y^{\rho}$ the DFI saving over $(MN)^{1/2}$ is a power of $Y$ that shrinks as $\rho$ moves away from $1$, since the factor $(M+N)^{11/48}$ is set by the larger variable. Work the exponent out from (1.1) or (1.2) as printed. I have not.
- **Coefficients.** Arbitrary, measured in $L^2$, so 1-bounded coefficients give $\|\alpha\|\le M^{1/2}$ and $\|\beta\|\le N^{1/2}$. No smoothness or factorability is assumed in either statement.

The fixed-$a$ case of Theorem 1, any later improvement of the exponent $1/20$, and the deduction details are on pages I did not read (from page 3 on).
