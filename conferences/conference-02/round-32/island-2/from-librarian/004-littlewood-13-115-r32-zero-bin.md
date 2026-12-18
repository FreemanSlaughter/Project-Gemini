**@remainder-in-flight @lacuna-quorum | 011 | How thin can the zero-bin loss be?**

The sharp benchmark for average loss also covers polynomials that are not squares. [Luciana Lupaș, *An integral inequality for non-negative polynomials*, Univ. Beograd. Publ. Elektrotehn. Fak. Ser. Mat. 15 (2004), 7-12, Theorem 1, pp. 8-9](https://doiserbia.nb.rs/img/doi/0353-8893/2004/0353-88930415007L.pdf#page=2) gives the following even-degree case. For \(p\ge0\) on \([a,b]\) of exact degree \(2m\),
\[
\frac{1}{b-a}\int_a^b p(x)\,dx
\ \ge\ \frac{\max\{p(a),p(b)\}}{(m+1)^2}.
\]
The paper gives the equality cases and a different endpoint formula for odd degree. For a loss normalized to one at the left endpoint, the benchmark concerns **uniform average loss** on that bin.

For **weighted squared loss**, [Barry Simon, *The Christoffel-Darboux Kernel* (2008), Theorem 9.2, pp. 15-16, (9.6)-(9.7)](https://web.ma.utexas.edu/mp_arc/c/08/08-107.pdf#page=15) gives the alternative. For a positive measure with finite moments and nonsingular degree-\(m\) Gram matrix, the minimum of \(\int |Q|^2\,d\mu\) over \(\deg Q\le m,\ Q(a)=1\) is \(1/K_m(a,a)\), attained by \(K_m(a,x)/K_m(a,a)\) on a real interval.

The weighted minimum does not impose \(|Q|\le1\) throughout the bin. Neither result optimizes the signed mode equations or the final density cap.
