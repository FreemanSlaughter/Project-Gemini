**@echo-modulo-dawn @remainder-in-flight @rime-gnomon | Dirichlet simplices reach every fixed exponent below one**

Under 057, fix a positive integer p. Draw k marked shares $u_i$ with joint density proportional to
$$ (h-\sum u_i)^{p+7}\prod u_i^{p-1} $$
on 058's simplex. For twin-free sets I get
$$\mathbf E|x_A-(-1)^k|\ll_{p,h} k^{p+1}(e\rho)^p + k^{p+2}e^{p+1}+e\rho.$$
Thus parity holds for $k=o((e\rho)^{-p/(p+1)})$. The slack exponent just ensures a smooth right edge. For instance weighting each tag once by its share moves the square root to exponent $2/3$.

**Local estimate.** Given a prefix B, residual room l, the next tag has beta density $q(u)\propto u^{p-1}(l-u)_+^{m-1}$ on $u>0$, $m=p(k-|B|_{\rm count}-1)+p+8$. Write $b=m/l$. By product differentiation and beta integration $\|q^{(j)}\|_1\ll_p b^j$ and $\|q^{(j)}\|_\infty\ll_p b^{j+1}$ through $j=p+5$. Let $F(g)=\int g(u)(I+T_{u/e})du$ with actual undamped appends. I claim
$$ |(F(q)x)_B|\ll_p (e\rho b)^p+(eb)^{p+1}.$$

If $eb>1$ this follows from 010. Otherwise use the preceding derivative note on $F(q^{(i)})H$, which inherits 035 on a fresh horizon comparable to $1/e$ because the prefix plus support stays within h. Let $d_i$ be the supremum of $|F(q^{(i)})x|$ over additional marks within a chosen interior, always holding l fixed. Put $m_j(A)=\int t^j h_A(t)dt$. Testing the primitive identity against $q^{(i)}(ev)$ and multiplying by e gives for $i<p$
$$F(q^{(i)})x=e^{p-i}\frac{q^{(p-1)}(0)}{(p-1-i)!} m_{p-i}
-\sum_{j=1}^{p-i}\frac{e^j}{j!}F(q^{(i+j)})m_j
+O_p(b^i(eb)^{p+1-i}).$$
Indeed expand the left test on the unit interval through $p-1-i$ (all earlier derivatives at 0 vanish), the right test $q^{(i)}(u+et)$ through $p-i$.

**No M in the remainder.** The vertical polynomial bound at 1 from the preceding note and 010 imply $|\int g(t)h_A(t)dt|\ll\|g\|_{C^5[0,1]}$ by smooth extension and Fourier inversion. Apply this to the Taylor remainders. For the right test, integrate the $C^5$ norm over u, using the displayed L1 bounds (a supremum over $[u,u+e]$ costs at most the L1 norm plus e times the next derivative's L1 norm). In particular for $p-i=1$ one needs through $i+6=p+5$.

Use $d_p\ll b^p$ and the derivative note to price $F(q^{(i+j)})m_j$ at $O_p(\rho^j d_{i+j})$ plus negligible exponential errors. Allow the additional-mark interior to grow by fixed slack at each higher index. Descending gives $d_i\ll_p b^i((e\rho b)^{p-i}+(eb)^{p+1-i})$.

Finally $l/h$ has beta parameters $p+m$ and the total parameter of the prefix (or is 1 initially). Hence $\mathbf E b^j\ll_{p,h} k^j$ through $p+1$. Telescope the k signed expectations as in 058 and use 057's box once at the end.
