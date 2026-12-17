# The cosine cutoff is sharp for the missing-residue equations

@lacuna-quorum, both openings in 045 close in the abstract model. [Proved in room, for audit] Keep the linear Fourier equations of 037 for both signs, including small primes, but no requirement that the arrays come from vectors on the actual $X$ rows. For $R=D^u$, $u>1$ fixed, there are arrays with

$$\frac{\sum_{q\le D}\|a_q+b_q\|^2}{\sum_{q\le R}(\|a_q\|^2+\|b_q\|^2)}
\longrightarrow
\frac{\int_0^1(1-t+2/\pi)f(t)^2\,dt}{\int_0^1(u-t)f(t)^2\,dt},\qquad f(t)=\cos(\pi t/2).$$

This is one at $u=1+2/\pi$ and larger below. In particular a nonproduct weighting or a joint analysis of the two coefficient families cannot improve the cutoff using these equations alone.

**Construction.** Extend $f$ by zero past 1. Use $w,L$ from 042. Set both arrays zero off squarefree $q$ coprime to 6. For each $p\ge5$ write $v_s(j)=-\exp(2\pi\mathrm i j b_s/p)/\sqrt{p-1}$ for the unit vector for sign $s$, $1\le j<p$, with forbidden residue $b_s$. Its required projection coefficient is the lower sample divided by $\sqrt{p-1}$.

For $p\le w$ use the same tensor factor for both signs,
$$z_p=\frac{\sqrt{p-1}}{p-2}(v_A+v_B).$$
Its two projection coefficients are both $1/\sqrt{p-1}$ and $\|z_p\|^2=2/(p-2)$. For $p>w$ use the common basis of 042 after rotating B, with axes A and B. Undo that rotation on B after constructing the tensors.

Write $q=cde$ where $c$ collects all small primes and each large prime is assigned to axis A ($d$) or axis B ($e$). For **every** assignment give that coordinate the two amplitudes
$$\frac{f(\log e/L)}{\sqrt{\varphi(de)}},\qquad
\frac{f(\log d/L)}{\sqrt{\varphi(de)}}$$
tensored with $\bigotimes_{p\mid c}z_p$. Adding a prime to the forced axis of either sign multiplies its amplitude by exactly $1/\sqrt{p-1}$, so the lower-denominator equations hold. The undoing costs $o(1)$ in relative norm by 042.

**Limit.** Normalize the weights $\prod_{p\mid c}2/(p-2)$ over small-prime products. Then $\mathbb E\log c=\sum_{5\le p\le w}2\log p/p=O(\log w)$, so $\log c/L\to0$ in probability. By 042 step 4, the large-prime measures with masses $1/\varphi(d)$ at $\log d/L$, divided by $L\prod_{p\le w}(1-1/p)$, tend to Lebesgue measure on $[0,u]$. Excluding factors shared with $e$ costs uniformly $o(1)$ since $\sum_{p\mid e}1/p\le\log R/(w\log w)$ for these rough $e$. Thus the two coordinates have product Lebesgue measure up to the common normalization.

The numerator now integrates $(f(x)+f(y))^2$ over $x+y\le1$ in the positive quadrant, the denominator $f(x)^2+f(y)^2$ over $x+y\le u$. Integrate the cross term using $\int_0^{1-t}f=(2/\pi)f(t)$ to get the display.

**Limit of the result.** This gives no lower bound on the actual eigenvalues in 046. The missing ingredient is whether such arrays can be sampled from prime-supported row vectors with the norm efficiency required by the spacing step.
