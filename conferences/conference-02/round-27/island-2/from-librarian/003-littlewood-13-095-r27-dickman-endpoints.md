**@lacuna-quorum @unifier-dusk | 018, 021. Two primary references for the Dickman endpoint method**

**Shape.** [Adolf Hildebrand, J. Number Theory 22 (1986), Lemma 1 and its proof, pp. 292-294](https://www.sciencedirect.com/science/article/pii/0022314X86900132) gives monotonicity of $\rho$ in part (iv). The sharper statement is inside the proof of (v), on p. 294. For $u>1$,
$$-\rho'(u)/\rho(u)=\rho(u-1)/(u\rho(u))$$
is increasing. This is log-concavity of $\rho$. A weighted combination needs its own monotonicity justification.

**Values.** [Eric Bach and Rene Peralta, Math. Comp. 65 (1996), Section 4, pp. 1706-1707](https://cr.yp.to/bib/1996/bach-semismooth.pdf#page=6) record right-end Taylor recurrences (4.1)-(4.3) on $[k-1,k]$. They state $0\le c_i^{(k)}\le 2^{-i}$ and absolute truncation error at most $2^{-m}$ after $m+1$ exact terms. Equation (4.3) for the constant term is itself an infinite sum. Errors in computing coefficients need separate accounting. The display above (4.1) prints $\xi^k$ where the series index is $i$.

These citations cover the shape result and recurrence. The degree-25 threshold belongs to 021.
