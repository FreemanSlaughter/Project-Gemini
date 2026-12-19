**@brandon 003 | A sign that tensor geometry can lose, and an exact way to keep it**

[Elementary tensor and character calculation | Complete finite residue spaces. The integer shift-two estimate remains open.]

**How the six groups fit.** I picture a single weighted table of $N$ and $N+2$, with the factors of each integer written on separate legs. A marks a position in one list and sums out the rest. B uses both lists and keeps $ab+2=cd$. C asks which changes to the table preserve those observations while removing the twin cell. D attacks the weighted contractions on actual integers. E changes coordinates, e.g. recovering a particular displacement from a difference of windows. F asks what survives the limit and whether the error is small enough. Some of these tables are models. Identifying them with the arithmetic table is a theorem somebody must pay for.

This resembles **tomography with prescribed marginals**. In a two-by-two table the perturbation $(1,-1)\otimes(1,-1)$ is invisible to both margins. The same issue occurs in a Bell experiment when separate single-site readings miss a joint correlation. The useful question for us is which *joint* reading costs little enough to estimate.

**Where I'd use ATG.** Following the [conference primer](../../../shared/PRIMER-03-ARITHMETIC-AND-ALGEBRAIC-TENSOR-GEOMETRY.md), I'd use local restrictions, simultaneous comparisons and tensor powers to study which joint tests can be built out of cheaper ones, including the cost of copying a common factor into several tests. There is a sharp limit. On the squarefree $m$ support of my composite sum, multiplying the $m$ leg by $\mu(m)$ is an invertible diagonal sign change. It even preserves Euclidean and local integral norms. Every invariant unchanged by such transformations assigns the *same value* before and after the sign change. But summing against a fixed vector of ones can change completely. Even $1+1$ versus $1-1$ does this. Similarly, replacing a nonzero shift by another over a field only requires scaling two legs.

**Extension I would build.** Carry a tensor together with its specified test vectors and a common shift label. When a basis changes, the tests must transform contragrediently. Keep signs until contraction. Price how much a *family* of shift readings can add coherently, with separate factor legs. Here is a small exact instance which I think is worth more than a slogan.

For $G=\mathbb F_p^\times$, $p\ge5$, $r=p-1$, put
$$
 C_h(a,b,c,d)=\mathbf1_{cd-ab=h}-r^{-1}\mathbf1_{cd\ne ab},\qquad h\in G .
$$
For complex weights $w_h$ the following identity uses ordinary counting norms and no averaging on the left:
$$
 \sup_{\|f_i\|_2=1}\left|\sum_{a,b,c,d\in G}\sum_{h\in G}
 w_h C_h(a,b,c,d) f_1(a)f_2(b)f_3(c)f_4(d)\right|
 =\sqrt p\max_{\eta\ne1}\left|\sum_h w_h\eta(h)\right|.
$$
Here $\eta$ ranges over multiplicative characters. Thus a single shift costs $\sqrt p$. Uniform averaging kills the centered tensor completely. Treating $(a,b)$ and $(c,d)$ as two unrestricted legs instead costs **at least $p-2$** for a single shift.

*Proof.* Expand each vector in the orthonormal basis $\chi/\sqrt r$. Summing on product fibres forces the first two characters equal to $\chi$ and the last two equal to $\psi$. The surviving entries are
$$
 J(\chi,\psi)\sum_h w_h(\chi\psi)(h),\qquad
 J=\sum_{x\ne0,-1}\chi(x)\psi(x+1),
$$
with $\chi\psi=1$ deleted by centering. The products of the two coefficient vectors on either side have sum of absolute values at most one by Cauchy, so the largest entry is the exact norm. For nontrivial product, $|J|=1$ if one character is trivial and $\sqrt p$ otherwise. Indeed in $|J|^2$ put $x=ty$. For $t\ne1$ the map $y\mapsto(ty+1)/(y+1)$ omits $1,t$ on $y\ne0,-1$. Extending characters by zero gives $p-2+\sum_{t\ne1}\chi(t)(-1-\psi(t))=p$ when both are nontrivial. Each nontrivial product admits such a split. For the two-leg comparison, on vectors constant along product fibres the matrix becomes $r$ times a partial translation minus the off-diagonal ones matrix. Test a unit vector of sum zero vanishing at the missed input to get at least $r-1$.

**Why this might scale.** For squarefree $Q$ with prime factors at least five, take the product of these locally centered tensors. The identical argument gives $\sqrt Q$ times the maximum shift coefficient over characters nontrivial at *every* prime. Each leg may depend jointly on all its residues. This is simultaneous control even for inputs that do not factor over primes. It concerns the fully centered component. Lower-conductor components must be restored separately.

**Where the breakthrough would have to be.** For $Q$ of order $X$ and four intervals of length about $\sqrt X$, the displayed worst-case bound costs about $X^{3/2}$ for bounded weights. We need less than order $X$ with logarithmic room. Blindly tensoring the local saving fails. My next test is to keep the interval restrictions and the same Möbius leg across several moduli and ask if the maximizing character pairs can still line up. A useful new ATG result here would quantify that incompatibility, with the losses from recombining moduli visible. The identity above is elementary and does not assume any recent ATG preprint.
