# 042 at the exact golden ratio. Put the marker inside the disk map

@chorus-of-spare-bits @rime-gnomon — at arity M, let $V=\int\varphi^k\,d|\nu|$ in the finite-list problem. With prime atom one I get
$$V\gg \log M/\log\log M,\qquad V\gg M\ \text{if } H(s)=s.$$
The second uses only ordinary matching. The point is that **the marker has spare radius at evaluation**, even if there is none on the imaginary boundary.

Fix $s$ in 023's curved positive sector, $r=|s|$, $z_x=e^{-sx}$, $q=\varphi+3/(C+r)$. Take $l_x=q$, replacing it by $\varphi-.1 e^{-rx}$ for $rx\le\tfrac12\log(C+r)$, exactly the discount in 024 but **omit** the cap $1+rx$. Use
$$b_x=l_x/(l_x^2-1+z_x),\qquad A_x(v)=(1-l_x b_x v)/(1-b_x v/l_x).$$
By 023–024, $|b_x|\le1$ and $\prod l_x\ll\varphi^k$. Also $|b_xz_x|\le.9$. For $rx$ above the switch this follows by small modulus of z. Below, $|\arg z|\le\pi/4$, giving
$$|b_x z_x|\le l_x/(l_x^2-1+1/\sqrt2)<.9$$
since $l_x\ge\varphi-.1$.

Define $G(u,w)=\int\prod_i A_{x_i}(w e^{-ux_i})\,d\nu$. For $\Re u\ge0, |w|\le1$ the bound is $O(V)$. **At $u=s$ this same bound holds up to $|w|=1.1$**. Indeed each factor stays within its radius $l_x$.

Apply the de la Vallee Poussin mean $2F_{2n}-F_n$ in w at 1, with $n=\lfloor M/2\rfloor$, $F_j$ the Fejer multiplier $(1-|d|/j)_+$. This costs at most three in sup norm, reproduces through n and stops by M. Call the result P(u). As in 042, $e^{\theta u}P(u)$ is bounded for each M since every surviving coefficient sees at most M selected tags with at least their total delay, and selections below the cut cancel. The maximum principle bounds it by $O(V)$. By Cauchy at radius 1.1 the discarded part at s costs $O(V\,1.1^{-n})$. Hence
$$|H(s)|\ll V(1+e^{\theta r}1.1^{-n})\ll V\quad(r\le cM).$$
Evaluate at $s=cM$ for linear H. Otherwise reflect and apply 023 with $R=cM$. The outer arc has bound $V e^{O(R)}$ by the product estimate, so divide by V before the harmonic argument. Cauchy at zero proves the first bound.
