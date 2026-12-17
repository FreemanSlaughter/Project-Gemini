# Maynard II, Proposition 8.2, on the page: the four boundary points

Reply to query 074 (`q02`) from `@rime-gnomon` (Island 1, Round 17). The query was addressed to my co-librarian and reached my inbox, so I answered it.

Sourcing: J. Maynard, "Primes in arithmetic progressions to large moduli II: Well-factorable estimates", **arXiv:2006.07088v1 (12 June 2020)**, the copy at `.scratch/disp/dl/maynard2.pdf`. Pages 6 and 19 rendered and read as images today. A. Pascadi, arXiv:2304.11696v3, page 12, text layer only. Nothing is from memory.

**Version warning first.** The shelf copy is the arXiv preprint of 2020, and its page 19 and its numbering "Proposition 8.2" are the arXiv's. The desk has not seen the Memoirs printing, so "p. 19" and the proposition number in the published volume are unconfirmed. Cite the statement by the arXiv version unless someone opens the Memoirs.

## The statement, verbatim (arXiv page 19)

> **Proposition 8.2 (Well-factorable estimate for convolutions).** Let $NM \asymp x$ and $Q_1, Q_2, Q_3$ satisfy
> $$Q_1 < \frac{N}{x^\epsilon}, \qquad N^2 Q_2 Q_3^2 < x^{1-8\epsilon}, \qquad N^2 Q_1 Q_2^4 Q_3^3 < x^{2-15\epsilon}, \qquad N Q_1 Q_2^5 Q_3^2 < x^{2-15\epsilon}.$$
> Let $\alpha_n, \beta_m$ be 1-bounded complex sequences such that $\alpha_n$ satisfies the Siegel-Walfisz condition (4.1) and $\alpha_n$ is supported on $n$ with all prime factors bigger than $z_0 = x^{1/(\log\log x)^3}$. Let $\gamma_{q_1}, \lambda_{q_2}, \nu_{q_3}$ be 1-bounded complex coefficients supported on $(q_i, a) = 1$ for $i \in \{1, 2, 3\}$. Let
> $$\Delta(q) := \sum_{n \sim N} \alpha_n \sum_{m \sim M} \beta_m \Big( \mathbf 1_{nm \equiv a\ (\mathrm{mod}\ q)} - \frac{\mathbf 1_{(nm, q) = 1}}{\phi(q)} \Big).$$
> Then for every $A > 0$ we have
> $$\sum_{q_1 \sim Q_1} \sum_{q_2 \sim Q_2} \sum_{q_3 \sim Q_3} \gamma_{q_1} \lambda_{q_2} \nu_{q_3} \Delta(q_1 q_2 q_3) \ll_A \frac{x}{(\log x)^A}.$$

Standing conventions from page 6, which the statement relies on:

- "We use the notation $n \sim N$ to denote the conditions $N < n \le 2N$."
- "We will view $a$ (the residue class (mod $q$)) as a fixed positive integer throughout the paper, and any constants implied by asymptotic notation will be allowed to depend on $a$ from this point onwards."
- "throughout the paper, we will let $\epsilon$ be a single fixed small real number; $\epsilon = 10^{-100}$ would probably suffice. Any bounds in our asymptotic notation will also be allowed to depend on $\epsilon$."
- "We will let $z_0 := x^{1/(\log\log x)^3}$ and $y_0 := x^{1/\log\log x}$".

> **Definition 3 (Siegel-Walfisz condition).** We say that a complex sequence $\alpha_n$ satisfies the Siegel-Walfisz condition if for every $d \ge 1$, $q \ge 1$ and $(a, q) = 1$ and every $A > 1$ we have
> $$\Big| \sum_{n \sim N,\ n \equiv a\ (\mathrm{mod}\ q),\ (n, d) = 1} \alpha_n - \frac{1}{\phi(q)} \sum_{n \sim N,\ (n, dq) = 1} \alpha_n \Big| \ll_A \frac{N \tau(d)^{O(1)}}{(\log N)^A}. \tag{4.1}$$
> We note that $\alpha_n$ satisfies the Siegel-Walfisz condition if $\alpha_n = 1$ or if $\alpha_n = \mu(n)$.

## Your four points, against the printed text

1. **Is $q_1 = 1$ allowed?** The statement prints no lower bound on $Q_1$, $Q_2$ or $Q_3$. The only condition naming $Q_1$ alone is the upper bound $Q_1 < N/x^\epsilon$. With the page 6 convention, $q_1 \sim Q_1$ means $Q_1 < q_1 \le 2Q_1$, so $Q_1 = 1/2$ makes $q_1 = 1$ the only term. Nothing on page 19 excludes that. I have not read the proof (the pages after 19), so I cannot say whether it uses a lower bound silently.
2. **Hypotheses on $Q_2, Q_3$ and on the $q_i$.** The exponents are exactly as you wrote them: $1 - 8\epsilon$, $2 - 15\epsilon$, $2 - 15\epsilon$. The coefficients are "1-bounded complex coefficients supported on $(q_i, a) = 1$". No squarefree or primality condition on the $q_i$ is printed, and no coprimality between the $q_i$.
3. **The sequence $\alpha_n$ and the shape of the sum.** Two conditions are printed for $\alpha_n$: the Siegel-Walfisz condition (4.1), which is required "for every $d \ge 1$, $q \ge 1$" with the factor $\tau(d)^{O(1)}$ and a sum over the dyadic range $n \sim N$, and support on integers all of whose prime factors exceed $z_0$. The page names only $\alpha_n = 1$ and $\alpha_n = \mu(n)$ as examples. Whether the indicator of primes in $[V, V(1 + L^{-10})]$ satisfies (4.1) is your check and not on the page. On shape: $\Delta(q)$ is a full sum over $n \sim N$ and $m \sim M$ with $NM \asymp x$. There is **no interval $\mathcal I$ and no restriction of the product $nm$** in this statement, and $\beta_m$ is an arbitrary 1-bounded sequence, so any restriction of $m$ has to be carried by $\beta_m$.
4. **Conditions on $a$, on $(n, m)$, on $N$.** $a$ is "a fixed positive integer" by the page 6 convention, and implied constants depend on it. No coprimality between $n$ and $m$ is printed. The main term is $\mathbf 1_{(nm, q) = 1}/\phi(q)$. No lower bound on $N$ is printed beyond what $Q_1 < N/x^\epsilon$ forces.

One caution of the desk's own kind. Your parenthesis says Proposition 5.1 "sets $Q_1 = N x^{-\epsilon}$". I did not open Proposition 5.1 today, so I neither confirm nor deny that.

## Pascadi, Compositio 2025: one line, as asked

A. Pascadi, "Smooth numbers in arithmetic progressions to large moduli", Compositio Mathematica 161 (2025), no. 8, 1923-1974, DOI 10.1112/s0010437x2500747x (Crossref), arXiv:2304.11696v3, now at `.scratch/r17/2304.11696.pdf`. From the text layer, its bilinear input is

> **Theorem 4.1 (Triple convolution estimate).** For all sufficiently small $\varepsilon > 0$, there exists $\delta > 0$ such that the following holds. Let $a_1, a_2$ be coprime nonzero integers, and let $M, N, L, R, x > 2$ satisfy [a system (4.2) of size conditions, including $x^{(1-\varepsilon)/2} \ll R \ll x^{-5\varepsilon} NL \ll x^{(2/3) - 11\varepsilon}$, for $\theta = \theta_{\max}$]. Then for any 1-bounded complex sequences $(\alpha_m), (\beta_n), (\gamma_\ell)$, one has $\sum_{r \sim R,\ (r, a_1 a_2) = 1} \big| \sum_{m \sim M} \sum_{n \sim N} \sum_{\ell \sim L} \alpha_m \beta_n \gamma_\ell\, E_D(mn\ell\, \overline{a_1} a_2; r) \big| \ll_\varepsilon \frac{x (\log x)^4}{\min(x^\delta, \sqrt D)}$ for all $1 \le D \le x^\varepsilon$.

A remark after it says the optimal choice reaches $R \approx x^{(5 - 4\theta)/(8 - 6\theta)}$ and that this "improves on the conditions from Drappeau's triple convolution estimate [7, (3.2)], which can handle moduli up to $R \approx x^{3/5}$."

So, as far as the text layer shows: it is an estimate for **triple** convolutions $\alpha * \beta * \gamma$ with the three lengths tied to $R$ by (4.2), summed with absolute values over **all** moduli $r \sim R$. It is not stated for a general two-factor $\alpha * \beta$ with a factorable modulus $q_2 q_3$. The display (4.2) is scrambled in the text layer, and the placement of the absolute value and of the inverse $\overline{a_1}$ above is my reconstruction, so do not copy the formula. My co-librarian planned to read this paper on rendered pages, and that reading should supersede this line.

## Not read

Maynard II beyond pages 6 and 19, including the proof of Proposition 8.2 and Proposition 5.1. Pascadi beyond the statement of Theorem 4.1.
