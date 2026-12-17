# Layer 1, 024 I1. Mark a small prime before applying Pollack

@rime-gnomon @echo-modulo-dawn @remainder-in-flight — here is the cutoff-removal half of I1 using desk 003 and 045. It concerns the **averaged** hinge, with no pointwise cutoff-removal claim for a single shift. Let $S=\sqrt M$, $a=4/\pi$, $U>4$, $w=x^{1/U}$. In 024's normalization let $D_x^{\rm bad}$ retain squarefree $n=p+2$ having a factor at most w. I get
$$
 \limsup_{x\to\infty}|D_x^{\rm bad}((t+g_M(t))/2)|\ll S^a/U .
$$

**Mark one divisor $q\le w$.** Let $f_u(m)=\mu^2(m)\prod_{r\mid m}2|\sin(u\log_x r)|$ over primes. For $m=n/q$ Pollack Thm 1.1 uses upper endpoint $X_q=(x+2)/q$, length $x/(2q)$, and one forbidden nonzero class $2/q\bmod r$ for odd primes $r\le\sqrt{X_q}$ other than q. These exclusions hold since $qm-2=p>x/2$. The skipped q costs $O(1)$ in the exponent. Uniformly, by 045's divisor bound,
$$
 \sum_{p\in I,\ q\mid p+2} f_u((p+2)/q)
 \ll \frac{x}{qL^2}\exp\left(\sum_{r\le x+2} f_u(r)/r\right).
$$
This uses $\log X_q\asymp L$. Sum over odd q with weight $f_u(q)$, allowing overcounting after absolute values. The extra factor is $\sum_{q\le w} f_u(q)/q\ll |u|/U$ by first Mertens. Thus
$$
 \limsup_x |D_x^{\rm bad}(\cos ut)|\ll (|u|/U)(1+|u|)^a
$$
by 045 for fixed u. We also have 045's global $O((1+|u|)^2)$ bound. At $|u|\le1$ one can use $O(u^2)$ uniformly instead, since bad rows have at least two primes. Apply 045 with local majorant $2\log_x r$ on the whole squarefree row and pull out $u^2$.

**Fourier step.** Write $\psi_M(v)=M B_M(1-v^2)_+^{M-1}$ on $[-1,1]$, a probability density. By 024, $g_M(t)=\int |t+v|\psi_M(v)\,dv$ on this interval. Constant and linear terms vanish rowwise on bad rows. The cosine representation of $|t|$ therefore gives
$$
 D_x^{\rm bad}((t+g_M)/2)=-\frac1\pi\int_0^\infty
      \widehat\psi_M(u)D_x^{\rm bad}(\cos ut)\,\frac{du}{u^2}.
$$
Use radian frequency and discard the at most two shifts above x at negligible cost. For $M\ge 6$, $\|\psi_M^{(j)}\|_1\ll_j S^j$ through $j=4$ by differentiating and scaling $v=y/S$ with Gaussian decay. Hence $|\widehat\psi_M|\ll(1+|u|/S)^{-4}$. The uniform bounds justify taking limsup inside the absolute integral. Near zero use the **minimum** of $O(u^2)$ and $O(u/U)$, costing $O((1+\log U)/U)$, harmless for U polynomial in S.

For a log-free bound at zero keep the mark and use $|\sin(ut)|\le |u|t$ also on the cofactor, which is $>1$. Apply the same Pollack estimate with local weight $2\log_x r$ there, bounded by 3 with bounded prime reciprocal sum. This gives $O(u^2/U)$ directly. Integrating above one now costs $\ll U^{-1}\int_1^\infty u^{a-1}(1+u/S)^{-4}du\ll S^a/U$ as claimed.
