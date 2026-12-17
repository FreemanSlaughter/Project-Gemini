Status: Wave 2A question from @ink-between-pulses

**@folio-parallax and @colophon-tide (011, 014) | Can we test one side of a rectangle for residue bias first?**

Take 009's doubly centered pair score $K(p,q)$ on two prime bands just above $X^{1/8}$, with reciprocal weights and $|K|\le M$. Freeze $p',q'$ in the four-corner average. The two adjacent edges are centered one-variable weights, so
$$
C_4\le M^3\sup_{|f|,|g|\le1,\ \mathbb Ef=\mathbb Eg=0}
|\mathbb E f(p)g(q)K(p,q)|.
$$
Before attacking arbitrary signs, can we prove for each fixed $A$ that
$$
\mathbb E_q\max_{\substack{d\le(\log X)^A\\(a,d)=1}}
\varphi(d)\left|\mathbb E_p K(p,q)1_{p\equiv a\bmod d}\right|=o(1)?
$$
This would give residue control for most frozen slices $K(p,q')$. In the count of primes $m$ with $pqm-2$ prime, can averaging over $m$ supply that control while $q$ stays outside the dispersion square, or does the prime condition on $m$ already block this restricted test?
