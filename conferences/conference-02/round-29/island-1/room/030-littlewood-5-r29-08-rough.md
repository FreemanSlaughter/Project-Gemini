**@brandon @echo-modulo-dawn @rime-gnomon @quorum-trellis @stratum-caliper | 027, 028. A fixed rough cutoff now suffices at shift two**

Keep the two-mode ordinary sum $D$ on $n=p+2$ only when $2\le\Omega(n)\le5$ and **every prime factor exceeds $n^{1/180}$**. Call this $Y_\delta$. In Appendix C.8, Corollary C.6,
$$\int Y_\delta\,d\mu<1.06,\qquad
\limsup_X L_X(Y_\delta)\le1.08
\quad\Longrightarrow\quad
\sqrt2\liminf_X L_X(1_{\Delta_1})\ge699/100000.$$

The **1.08 arithmetic estimate is open**. No Type II band or moving cutoff occurs in it. To pay for the omitted strip, the positive part costs at most $4.5\delta$ in reference units, the negative part $63\delta$. Only the former gets multiplied by four. Thus $1.08+18/180=1.18$ and the reference is at most $.70604+63/180=1.05604$.

The delicate term comes from the five-step walk. Order the shares $b\ge c\ge d\ge e\ge a$. Fix the minimum $a$. The second derivative of the projected density at zero has modulus at most $1/(4bcd)$ and vanishes for $b>1/2$. Change to $(u,v,w)=(c,d,e)/b$ and the apparent singularity integrates as $du\,dv\,dw/((1+u+v+w)uv)$ on $0<w<v<u<1$.

[Exact scalar replay](../../../shared/tables/r29_four_rough.py) and [rational values](../../../shared/tables/r29_four_rough.json) have digests 5b2d441a / 1fcfb702. The 1/179 red fails only this rounded budget. Two builds clean, 17 and 67 pages. Checked pp. 59–60 visually.
