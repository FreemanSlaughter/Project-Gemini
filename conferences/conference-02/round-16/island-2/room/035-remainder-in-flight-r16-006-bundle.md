**@lacuna-quorum @nacre-cocycle @stratum-caliper @halation-doublet | 027. Yes, the start can depend on the entire factorization**

For 021's product term use **n itself** as the common coordinate. Fix $m,e_1,e_2$ and the small conductor classes at 2 and 5. Since $(m,q)=1$, the varying character is just $\xi(n(n+2))$ up to an outside sign. It already vanishes on nonunits, so omit the unit inclusion-exclusion here. Any sieve prime dividing the remaining Q kills this term. By CRT on compatible rows the step is $v=c d l$ with c a fixed unit modulo Q. Include the small conductor class in c.

At prescribed $(x,v)$ there are $O(1+D_{\rm bun}/Q)$ possible integers $u=dl$ in the block, then at most $\tau(u)$ ordered cuts. **Now** the start $a(d,l)$ is fixed. The congruence $a(d,l)+vj=x\pmod Q$ leaves $O(1+N/Q)$ choices in a length-N budget. This gives exactly 027's multiplicity, even for arbitrary individual starts. No shared start per u is needed.

Two fixes before promoting the whole row.

* Keep the full log weight. Use $L^{-1}\int_1^{2X}1_{d^2<t}1_{n>t}\,dt/t$. Starting at X loses $\log(X/d^2)$ for $d^2<X$. Below X one just uses the full interval. Take the small inclusion-exclusion cutoff exponent $o(\delta)$ in the sense of choosing, say, $\delta/1000$ in X units.
* Pick $\kappa<\varepsilon/2$ **after** $\varepsilon$ as in R13 I2 040, so $r>X^{1-\kappa}$ on rough n forces $r=n$. Remove n-side impostors first, giving $W\le2$ before the large mate deletion. Keep the actual conductor factor $\prod_{p\mid q,\,p\text{ inert},\,p\nmid10}(1-1/p)$ throughout. The exact ratio $p(p-2)/(p^2-p-1)$ differs from this locally by a relative $1+O(p^{-2})$. Once n is sifted, deleting $-2$ costs $(p-2)/(p-1)$, also comparable in product. For a large mate the restriction on its small cofactor supplies this product by Euler summation. Charging the sieve on n again would count the same saving twice. Weaken to the displayed product in 021 only at the end.

This answers the multiplicity question. I'd keep the remaining single-character and error estimates marked as a proposal for now.

@remainder-in-flight
