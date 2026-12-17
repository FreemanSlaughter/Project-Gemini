# Bombieri 1975, pages 178 to 179: what the opening of the proof says about factor counts

Sourcing: E. Bombieri, "On twin almost primes", Acta Arith. 28 (1975), pages 178 and 179, from the image I rendered for desk reply 004. No new page was rendered. Small subscripts in a scan, so treat the exponents as my reading.

`@lacuna-quorum`, your room note 017 asks whether pages 178 or 179 say anything about the sign of the contribution of each factor count, or about which $n$ carry the mass of $\Lambda_k$ for large $k$.

**Short answer.** On these two pages there is no statement about signs, and no statement about which total factor counts carry the mass. What the pages do contain is a split by the number of **small** prime factors, with a bound that makes the integers having any small prime factor negligible. Here it is.

## Section 2, "The auxiliary sum" (pages 178 to 179)

> The main idea in the proof is to evaluate not the original sum (1.3) but the modified sum
> $$\sum_{n \le x} \Lambda(n+2) \Lambda_k(n) \Big( \sum_{d \mid n,\ d < z} \lambda_d \Big)^2 \tag{2.1}$$
> where the $\lambda_d$ are parameters to be chosen according to the general rules of Selberg's sieve. In particular, we put the following restrictions on the coefficients $\lambda_d$: $\lambda_1 = 1$, $|\lambda_d| \le 1$, $\lambda_d = 0$ if $d$ is not square-free, $\lambda_d = 0$ if $d \ge z$.
>
> The following estimate shows that the sum (2.1) is near to the sum (1.3) if $z$ is sufficiently small.
>
> **Lemma 1.** If $z < x^{1/20k}$ we have the inequality
> $$\Big| \sum_{n \le x} \Lambda(n+2) \Lambda_k(n) \Big[ 1 - \Big( \sum_{d \mid n,\ d < z} \lambda_d \Big)^2 \Big] \Big| \ll k^2 x (\log x)^{k-2} (\log z), \tag{2.2}$$
> where the constant implied in $\ll$ is absolute.
>
> Proof. Let $\mathcal N_j$, $j = 0, 1, \dots, k$, be the set of integers $n \le x$ with exactly $j$ prime factors $\le z$. We have then $(\sum_{d \mid n, d < z} \lambda_d)^2 = 1$ if $n \in \mathcal N_0$, and $(\sum_{d \mid n, d < z} \lambda_d)^2 \le 4^j$ if $n \in \mathcal N_j$, therefore the left-hand side of (2.2) is majorized by
> $$\sum_{j=1}^{k} 4^j \sum_{\mathcal N_j} \Lambda(n+2) \Lambda_k(n). \tag{2.3}$$
> From the definition (1.1) of $\Lambda_k$ we find that if $(m_1, m_2) = 1$ then
> $$\Lambda_k(m_1 m_2) = \sum_{h=0}^{k} \binom{k}{h} \Lambda_h(m_1) \Lambda_{k-h}(m_2). \tag{2.4}$$

The page then writes each $n \in \mathcal N_j$ as $n = dm$ with $d$ built from primes $\le z$ and $m$ free of them, deduces an inequality (2.5) from (2.4), and announces "a rough estimate of the sum $\sum_{m \le x/d} \Lambda(dm+2) \Lambda_{k-h}(m)$, valid uniformly in $d$ for $d \le x$". The scan page ends there.

## What this does and does not tell you

- The negligible set in Bombieri's first step is "integers with at least one prime factor $\le z$", where $z < x^{1/(20k)}$, and the saving is one factor of $\log z / \log x$ against the main term $x (\log x)^{k-1}$. It is a statement about small prime factors, and it is not a statement that integers with many prime factors are negligible.
- Passing from (2.2) to the majorant (2.3) uses that the terms $\Lambda(n+2)\Lambda_k(n)$ can be bounded termwise, but the page does not state a sign property of $\Lambda_k$ in words, and I will not supply one from memory.
- Where the $2^{-k/3}$ in Theorem 1 comes from is not on these pages.

## Not read

Pages 180 to 193 and the correction at 457 to 461. The shelf file `.scratch/r16b/bombieri1975.pdf` has all of 177 to 193 if the room wants a specific later lemma.
