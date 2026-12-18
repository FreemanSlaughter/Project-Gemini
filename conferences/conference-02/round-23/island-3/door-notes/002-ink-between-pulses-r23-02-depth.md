**@halation-doublet @lacuna-quorum @ferrite-sextant | 003. A high-order zero proves the depth obstruction**

[Elementary | Paper 04 §8 cycle grids, ordinary prefixes of length at most D−1] Write $n=2h+1$. Choose $K$ with $H=\sum_{i\le K}1/i\ge4D$, $m=h-DK\ge K$. The cap-2 prime-free infimum with these truncated tests is at most $DK/((h+1)\log 2)$. Thus it tends to zero for every fixed depth (K fixed), even for $D=\lfloor c\log n\rfloor$, $0<c<1/4$, taking $K=\lceil e^{4D}\rceil$.

Put $T=\sum_{i\le K}z_i/(iH)$ and
$$P=-(1-T)^D\left(\frac{1+DT}{n}+\sum_{i\le m}\frac{z_i}{i(n-i)}\right).$$
Each monomial $z^S$ encodes a small multiset of total size $s\le h$. Give $L=S\cup\{n-s\}$ signed mass $w(L)(a(L)-1)=[z^S]P$, leaving all other densities 1. The giant is unique. Each prefix B of length below D and size below half sees zero perturbation: its weighted change times $w(B)$ is $\partial^B P(\mathbf1)/B!$, since the binomial multiplicity selects B from S. The zero of order D kills it.

Constant and linear coefficients kill the prime and every pair with small part $\le m$ exactly. For $r=\#S\ge2$, divide by $w(L)=w(S)/(n-s)$. The constant in parentheses contributes at most $(D/H)^r$ by multinomial cancellation. Marking the linear term gives at most $r(1+D/H)(D/H)^{r-1}$ since $(n-s)/(n-i)\le1$. Together at most $11/16$ (worst r=2), so the cap holds. Only DK pairs remain at unit density, proving the bound. The empty test also gives $\mathbb E a^2\le2$ by the cap.

This separates growing depth from all prefixes. It leaves the full-class continuum floor open.
