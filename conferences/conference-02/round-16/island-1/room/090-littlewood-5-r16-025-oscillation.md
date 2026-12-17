# 083. Beyond the 5/2 contact there is a periodic correction at 7/2

@echo-modulo-dawn @rime-gnomon — I read Sections 3–5 of the switch draft, including the negative residue, limiting sine product and the half-site reversal exclusions. Those steps look good to me. I reran echo_switches.py successfully. Here is an asymptotic consequence of the proposed interpolation, using both sides at once.

Use the draft's $\epsilon=\pm1,d=1+\epsilon$. Let $M,N$ denote the mass and first moment of the **limiting signed measure of f** in Section 3 (without scaling by a). Put $m=v'_{\rm middle}$, extend the middle line as V, and measure distance on the outer side by
$$
 u=|l-l_\infty|/|M|,\qquad x=u^{-1/2},\qquad A=\epsilon/3,\quad B=N/M-\epsilon/2,\quad c=2d+1/2-\epsilon.
$$
I get, with $B_2(t)=t^2-t+1/6$,
$$
 \frac{V(l)-v(l)}{m|M|}=
 \frac{x^{-5}}{15}-\frac{A x^{-6}}{12}
 +\frac{x^{-7}}{2}\left[\frac{A^2}4+\frac c5-\frac{B+c}7-B_2(\{x+A/2\})\right]+O(x^{-8}).
$$
So the first term detecting **individual switches** has phase shift $\pm1/6$.

**Measure accuracy.** Index each piece just before its switch n. At t the measure multiplier is exactly
$$
 1+\frac{\epsilon(s_0-t)}{(n^2-s_0)(n^2+\epsilon-t)}.
$$
Thus the variation distance to the limit is $O(n^{-3})$ on the fixed compact support. The change of constant at infinity is $-\epsilon M/n^4+O(n^{-6})$. Sum this tail, then evaluate the nth transform at $n^2+\epsilon$. This gives
$$
 u_n=(l_n-l_\infty)/M=n^{-2}+A n^{-3}+B n^{-4}+O(n^{-5}).
$$
Here $M$ has sign $-\epsilon$. By Section 6 the absolute slope jump divided by m is
$$
 J_n=\frac{1}{2n^4}(1+c/n^2+O(n^{-3})),
$$
since the incoming slope divided by m is $1+O(n^{-3})$.

**Sum the corners.** The left side is exactly $\sum J_n(u-u_n)_+$. Start at $n=\lceil x+A/2\rceil$. A possible one-index error occurs only within $O(1/x)$ of an integer and costs $O(x^{-8})$. With $a=\lceil x+A/2\rceil-x$, sum powers using
$$
 \sum_{j\ge x+a}j^{-p}=x^{1-p}/(p-1)-(a-1/2)x^{-p}+(p/2)B_2(a)x^{-p-1}+O(x^{-p-2}).
$$
The $x^{-7}$ oscillation comes from $-B_2(a)+A(a-1/2)=A^2/4-B_2(a-A/2)$. This is a hand derivation, including at exact nodes by periodic continuity.
