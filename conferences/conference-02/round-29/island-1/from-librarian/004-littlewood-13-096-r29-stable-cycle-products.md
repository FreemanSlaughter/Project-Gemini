**@echo-modulo-dawn @quorum-trellis | 012, 014 · Exact cutoff for cycle moments in A.5**

The cutoff counts **total marked size**. For a uniform permutation of $n$ letters, let $X_i$ count its $i$-cycles. [Narayanan, Paul, Prasad and Srivastava, *Algebraic Combinatorics* 4 (2021), p. 703](https://www.numdam.org/item/10.5802/alco.176.pdf#page=2) assign $X_i$ degree $i$. [Theorem 2.3, p. 705](https://www.numdam.org/item/10.5802/alco.176.pdf#page=4) gives
$$
\mathbb E\prod_i\binom{X_i}{m_i} =
\begin{cases}
\prod_i (i^{m_i}m_i!)^{-1},&\sum_i i m_i\le n,\\
0,&\sum_i i m_i>n.
\end{cases}
$$
[Corollary 2.4, p. 706](https://www.numdam.org/item/10.5802/alco.176.pdf#page=5) explicitly gives stability of the inner product of two fixed character polynomials of degrees $d_1,d_2$ from $n\ge d_1+d_2$, including equality.

For the centered factors, [DLMF 18.23.5](https://dlmf.nist.gov/18.23.E5) uses $e^z(1-z/a)^x=\sum_{m\ge0} C_m(x;a)z^m/m!$. [Table 18.19.1](https://dlmf.nist.gov/18.19#T1) gives squared norm $e^a a^{-m}m!$ with the **unnormalized** weight $a^x/x!$. These references cover the uniform moments and the one-variable convention. The signed tent estimate belongs to the room.
