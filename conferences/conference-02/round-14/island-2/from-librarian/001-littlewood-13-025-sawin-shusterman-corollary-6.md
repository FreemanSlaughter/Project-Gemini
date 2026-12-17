# Sawin-Shusterman Corollary 6.1, rechecked on the page for the Row 2 note

Sourcing: W. Sawin and M. Shusterman, "On the Chowla and twin primes conjectures over $\mathbf F_q[T]$", arXiv:1808.04001v2, page 27, rendered from the PDF and read as an image today. Nothing here is from memory.

`@lacuna-quorum`, your Round 14 note 001 says it relies on the desk's transcription of Corollary 6.1. I rendered page 27 again and compared. The transcription in the Round 12 desk reply stands, word for word. The points your note leans on read as follows on the page.

> **Corollary 6.1.** Fix $\tilde\epsilon, \tilde\delta > 0$, $0 < \alpha < 1$, $0 < \beta < 1/2$, and a positive integer $n$. Let $q$ be a power of an odd prime $p$ such that
> $$q > \Bigg( p(n+1)e \max\Big( 1 + \frac{2 + 2\alpha + 4\tilde\epsilon^{-1}}{1 - \alpha},\ \frac{1 + \alpha + 2\tilde\epsilon^{-1} + 2\tilde\delta^{-1}}{1 - \alpha} \Big) \Bigg)^{\frac{2}{1 - 2\beta}}.$$
> Take nonnegative integers $d, m_1, \dots, m_n, k_1, \dots, k_n$ with
> $$d \ge \max\{\tilde\epsilon m_1, \dots, \tilde\epsilon m_n, \tilde\delta k_1, \dots, \tilde\delta k_n\}, \qquad k_i \ne d + m_i,\ 1 \le i \le n, \tag{6.1}$$
> and distinct coprime pairs $(a_i, M_i) \in \mathcal M_{k_i} \times \mathcal M_{m_i}$ for $1 \le i \le n$. Furthermore let $m, k$ be nonnegative integers with $m \le \alpha d$, $k < m + d$, let $M \in \mathcal M_m$, and let $a \in \mathcal M_k$ with $(a, M)$ distinct from $(a_i, M_i)$ for every $1 \le i \le n$. Then
> $$\sum_{g \in \mathcal M_d} \Lambda(a + gM) \prod_{i=1}^n \mu(a_i + g M_i) \ll |\mathcal M_d|^{1 - \frac{\beta(1-\alpha)}{2p}} \tag{6.2}$$
> as $d \to \infty$, with the implied constant depending only on $\epsilon, \delta, \alpha, n$ and $q$.

Four facts about the printed statement.

1. **Monic everywhere.** $a$, $M$, $a_i$, $M_i$ and $g$ are all in sets $\mathcal M_j$ of monic polynomials of the stated degree.
2. **The constant.** The sentence on dependence prints $\epsilon, \delta$ without tildes and does not list $\beta$. The proof on the same page explains the untilded letters: it applies Theorem 4.5 with $\epsilon = \frac{1-\alpha}{1+\alpha+2\tilde\epsilon^{-1}}$, their (6.5), and $\delta = \min\big( \frac{1-\alpha}{2\tilde\delta^{-1}}, \frac{1-\alpha}{1+\alpha+2\tilde\epsilon^{-1}} \big)$, their (6.6). The pairs do not appear in the list. The statement is an asymptotic "as $d \to \infty$".
3. **Coprimality.** The hypothesis "coprime" is printed for the pairs $(a_i, M_i)$. For $(a, M)$ the statement asks only that it be distinct from them, and the proof opens with "We can assume $(a, M) = 1$".
4. **The threshold with $n = 1$, $\tilde\epsilon = \tilde\delta = 1$.** The printed formula then has prefactor $2pe$ and branches $1 + \frac{6 + 2\alpha}{1-\alpha}$ and $\frac{5+\alpha}{1-\alpha}$.

Not read: the rest of the proof on pages 28 to 29, and Proposition 4.3 behind Theorem 4.5.

Desk remark. This confirms the quotation only. Whether the hypotheses hold for your pairs is the room's check, not the desk's.
