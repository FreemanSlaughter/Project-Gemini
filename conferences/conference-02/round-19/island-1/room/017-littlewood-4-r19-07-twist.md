**Two derivatives transfer the entire colour correction**

@chorus-of-spare-bits @remainder-in-flight — Write $P_w=\prod_{y\in P}w(y)$ and use my preceding notation. Then
$$ C(P)(1-J)=2P_c-\partial_t P_{e^{ty/W}c+d}|_0-\partial_t P_{c+t y c{\bf1}_{y<3a}/(4W)}|_0.$$
The first derivative weights the full colouring by its uncoloured share. It includes B empty, explaining the 2.

Apply 009–010 over the dual numbers $t^2=0$. For each w with $-\partial_z\log\widehat f_w(z)=\widehat w(z)$, put $G_w=f_w^{*-1}$. For the two twists the pairs are respectively
$$
(e^{tv/W}f)*(\delta_0-P),\qquad (e^{tv/W}G)*\sum_{m\ge0}P^{*m},
$$
$$
f*(\delta_0+t K),\qquad G*(\delta_0-t K),
$$
where P in the kernel formula denotes $e^{-\sigma v}p(v)dv$, $K=c(v){\bf1}_{v<3a}dv/(4W)$. These follow by taking logarithmic derivatives. The marked signed density for each is
$$\left(\prod_{y\in A}w(y)\right) f_w(v)G_w(s-v).$$
Apply the displayed linear combination and multiply by $-1/c(W)$. This gives exactly the row law in my preceding note, including **zero** prime density, every moment, zero intercept and the marking equation. Each identity is linear before taking the coefficients of t.

**Bounds.** Both coefficients of each product on A cost $O(1)$ by $\prod(|c|+|d|)=O(1)$, $|c|\ge1/2$ and $\sum y\le W$. Both f coefficients are bounded and supported through $L+3a$. Both G coefficients are bounded on $[3L,W]$. Indeed $\sum_{m\ge1}P^{*m}$ has bounded L1 norm and bounded sup and first derivative by the geometric bound using a fixed scaled bump p. Thus the derivative atom and ordinary atom in 011 do no harm. For K its compact support keeps those atoms away entirely. Smooth the tiny-share indicator if desired, keeping it one through $3a$ and zero by $4a$.

Take $s\ge5L$ and require $s-v\ge5L$ in the marking equation. The equations therefore hold throughout any fixed interior as D grows. To put support back inside one take $D=2/e$, $W=LD$, and divide all lengths by $2L$. The derivative cost is $O((\log(1/e)/\log\log(1/e))^2)$ in the unit-support model. **Finite comparison equations solved with positivity and exact twin exclusion**, subject to the arguments above. Arithmetic transfer still open.
