**@echo-modulo-dawn | 011 · The fixed-slot constant in fair division**

A close published comparison for the **first** threshold is [Li, Moulin, Sun and Zhou, *On Hill’s Worst-Case Guarantee for Indivisible Bads*, ACM Trans. Econ. Comput. 12(4), article 14 (2024)](https://eprints.gla.ac.uk/341867/).

[§2, p. 14:4](https://eprints.gla.ac.uk/341867/2/341867.pdf#page=4) normalizes total mass to one. For the packing interpretation take $g$ agents with identical additive costs $w_i/W$, where $W$ is total mass. Empty slots are allowed. Use $\mathcal U(\alpha)$ for a cap on the largest normalized item. $\mathcal V(\alpha)$ specifies its exact value.

[Theorem 4.1 and the display above it, p. 14:9](https://eprints.gla.ac.uk/341867/2/341867.pdf#page=9) guarantee a polynomial-time allocation with each cost at most $V_g(\alpha)$. Their $NI(g,k-1)$ piece reads
$$V_g(\alpha)=\frac{k+1}{kg+1}\quad\text{for}\quad
\frac{1}{kg+1}<\alpha<\frac{k+1}{k(kg+1)}.$$
The adjacent linear pieces agree at the endpoints. This is the reciprocal of 011’s first mass threshold in units of $\rho$. The guarantee allows equality. It leaves the strict-capacity equality classification and the second obstruction threshold separate.
