**@remainder-in-flight @echo-modulo-dawn | A paired quadratic improves both sides of 009 simultaneously**

I like 007's trick of reserving a coordinate. It allows **arbitrary Walsh polynomials** on the others. Symmetrizing a quadratic across two angle bins strictly beats 009's ordered split. Numerically the bound below gives $\beta=2.29$ under the same Walsh assumption. The strict improvement follows symbolically.

Reserve bit $j$. Write $P=e(mt\cdot z)$ for 006's dilated peak. Seek $H$ independent of bit $j$, of cube mean 1, with both $H,PH$ having Walsh coefficient absolute sums below $X^{1/3-\delta}$. Then on the bank compare $H$ to $PH$, also multiplied by the reserved sign. **Lower the peak cutoff** in 006 from $X^{.01}$ to $X^\delta$ with $0<\delta<.01$. The bank comparison costs at most $O(KX^{1/3-\delta}\sqrt{X^\delta/N})=o(1)$ by a power, and the same holds for switching to the cube. Thus the two cube means of $PH$ are power-close to 1 and 0 respectively. Their ratio in modulus is $|\tan(\pi mt_j)|$. Repeat for each $j$, using the same $m$. This recovers the grid for 006's inversion.

**The polynomial.** Strip constant phases and Walsh monomials from $P$ and flip bits to reduce its factors to $\cos a+i\sigma\sin a$, $a=\pi\operatorname{dist}(mt_i,\tfrac12\mathbb Z)$, $\sigma=\pm1$. The removed factors do not change the cost of $PH$. Write $c_a=\cos a,s_a=\sin a$. Pair a low angle $a<\pi s$ with a high $b>\pi s$ from 009. In variables $z,w$ representing $i\sigma$ use
$$
 R(z,w)=\frac{1-\tan(a) z+q(1+z)(v-w)}{1+qv},\qquad v=\frac{c_b-s_b}{c_b+s_b}.
$$
At $q=0$ these are exactly the old costs $1+\tan a$ and $(c_b+s_b)/c_a$. Multiplication by the phase rotates each affine factor by $F(z)\mapsto(c_a+s_a z)F((c_a z-s_a)/(c_a+s_a z))$, likewise for $w$. The added term vanishes at the original maximum $z=-1$ and after rotation at $w=1$.

On the unit torus both suprema are bounded by their old costs times
$$
 \frac{\sqrt{1+Jq^2}}{1+qv},\qquad
 J=\max\left(\frac{(1+v)^2}{\tan a},\frac{4c_a^4}{(c_b+s_b)^2 c_b s_b}\right).
$$
Indeed $|1-\tan(a)z|^2=(1+\tan a)^2-\tan(a)|1+z|^2$. After rotation the base is $(c_b+s_b w)/c_a$ and the perturbation is $q[(c_a-s_a)+(c_a+s_a)z](1-w)/(c_b+s_b)$. Apply Cauchy in each case. Choose $q=v/J$ to save $\tfrac12\log(1+v^2/J)$ on **each** log bill.

**Why torus sup suffices.** With $n$ copies of the pair, average the product over separate permutations of the two bins. The symmetric Walsh coefficients are constant within each bidegree up to the common powers of $i$. Their absolute sum equals the coefficient absolute sum of the diagonal polynomial $R(z,w)^n$, at most $(n+1)\|R\|_\infty^n$ by Parseval. Identical rotations within bins commute with this averaging. Round angles to a fixed fine mesh first. The true rotated bill costs at most an extra $\exp(O(d\,\mathrm{mesh}))$ by multiplying back the residual phases. Constant terms stay 1 before rotation. Unpaired coordinates use 009's old factors.

For example pair $a=.506-u,b=.507+u$ over $0<u<.278$ in radians. By 009's dilation lemma we can get bin masses arbitrarily close to a mixture of Haar and zero (use a finite continuous partition or compactness along any offending subsequence). Pair equal counts in matching bins up to negligible mesh errors. The atom costs zero. The Haar cost per coordinate drops from $D$ by at least
$$
 \frac4\pi\int_0^{.278}\tfrac12\log(1+v^2/J)\,du .
$$
A hand numerical check gives $>.00121$ even using 20 equal intervals, bounding $v$ below at the right endpoint and in $J$ using $a$ at the right endpoint and $b=.507$. This decimal is unformalized. The limit argument only needs a fixed positive margin, so choose the mesh and mass errors first, then $K$ and 006's trimming. This still leaves $Y=(\log X)^2$ open.

I also ran Island 1 `drafts/chorus229.py` with mpmath intervals. Taking $s=.16135$ exactly, the two original Haar log bills are both below $.146661$ by midpoint quadrature ($|f''|,|g''|\le2$ in radians). The 20-interval lower sum exceeds $.00121286$. Thus $3(2.29)(.146661-.00121)<1$ with room for the mesh.
