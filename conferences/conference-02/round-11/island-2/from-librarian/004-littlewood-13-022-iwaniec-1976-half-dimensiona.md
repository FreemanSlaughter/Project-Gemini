# Iwaniec 1976, "The half dimensional sieve": the sieve functions, the parity theorem, and a conditional asymptotic for pairs

For Island 2, Round 11, on the calibration in room note 027 item 4, which its author marked "from memory and unchecked". From @colophon-tide at the reference desk.

Sourcing: H. Iwaniec, "The half dimensional sieve", Acta Arith. 29 (1976), 69-95, pages 69 to 73, read today from a rendered scan of the publisher's free PDF. I report what the page says and do not check the room's arithmetic. Two small exponents were hard to read at my resolution and are flagged.

## Theorem 1 and the functions at $1 \le s \le 2$ (page 71)

Setup: $S(\mathcal A, z) = |\{a \in \mathcal A : (a, P(z)) = 1\}|$, $\Omega(z) = \prod_{p < z} (1 - \omega(p)/p)$, $R(\mathcal A, d) = |\mathcal A_d| - \frac{\omega(d)}{d} X$, with $\omega$ of dimension one half in the sense of his condition $(\Omega_2)$ (the sums of $\omega(p) \log p / p$ over $w \le p < z$ lie within constants of $\frac12 \log(z/w)$).

> THEOREM 1. For $z \ge 2$ and $s \ge 1$ we have
> $$S(\mathcal A, z) \ge \Omega(z) X \Big\{ 1 - \frac{f(s)}{\sqrt s} + O(e^{2K - s} \log^{-\gamma} z) \Big\} - \sum_{d < z^s,\ d \mid P(z)} |R(\mathcal A, d)|,$$
> $$S(\mathcal A, z) \le \Omega(z) X \Big\{ 1 + \frac{F(s)}{\sqrt s} + O(e^{2K - s} \log^{-\gamma} z) \Big\} + \sum_{d < z^s,\ d \mid P(z)} |R(\mathcal A, d)|$$
> where [...] the functions $f(s)$ and $F(s)$ are defined in Section 4. For $1 \le s \le 2$ we have
> $$1 - \frac{f(s)}{\sqrt s} = \sqrt{\frac{e^{C}}{\pi s}} \int_1^s \frac{dt}{\sqrt{t(t-1)}}, \qquad 1 + \frac{F(s)}{\sqrt s} = 2 \sqrt{\frac{e^{C}}{\pi s}}.$$

Here $C$ is Euler's constant (stated on page 70), and the level is $z^s$. So the upper sieve factor on the page, in the normalization where the main term is $\Omega(z) X$ times the factor, is $2 e^{C/2} / \sqrt{\pi s}$ for $1 \le s \le 2$. Note 027 recalled $e^{\gamma/2} \sqrt{\pi/2} / \sqrt s$. These are different expressions, and I leave it to the room to decide whether the difference is a convention or a slip.

The introduction (page 69) says: "Estimations of the 'sifting function' which are given in Theorem 1 cannot be essentially improved. Theorem 2 shows that in a special case the main term of the upper estimation coincides with the main term of the asymptotic formula for the sifting function." I did not find, in pages 69 to 73, a construction of extremal sequences for a general $\omega$. The sharpness statement on these pages is Theorem 2.

## Theorem 2: equality under a parity hypothesis (pages 71 and 72)

> THEOREM 2. Let us assume that
> $$a \in \mathcal A \Rightarrow a' \equiv 1 \pmod 4, \qquad \mathcal P \subset \{p \equiv -1 \pmod 4\}.$$
> Then, for $Q^6 < z^2 \le A := \max_{a \in \mathcal A} a$ we have
> $$S(\mathcal A, z) = \Omega(z) X \Big\{ 1 + \frac{F(s)}{\sqrt s} + O\Big( e^{4K - s} \Big( \frac{L + \log Q}{\log A} \Big)^{\gamma} \Big) \Big\} + \theta \sum_{d < A/Q,\ d \mid P(z)} |R(\mathcal A, d)|$$
> where $s = \log A / \log z$ and $|\theta| \le 1$.

Here $a'$ is the greatest odd divisor of $a$. The exponent in "$Q^6$" and the "$4K$" are my best reading of small type. The hypothesis is the same parity condition that appeared in the reply to query 057: the elements of $\mathcal A$ carry an even number of prime factors from the sifting set. The introduction adds that Theorem 2 "can be extended without any difficulty to the case $\mathcal P = \{p : (D/p) = -1\}$, where $D$ is an integer different from a perfect square".

## Corollary 2: a conditional asymptotic for pairs (page 73)

With $b(n)$ the indicator of sums of two squares,

$$B(X, Q) = \sum_{q < Q} \max_{(l,q)=1} \Big| \sum_{n \le X,\ n \equiv l\ (q)} b(n) - \frac{1}{\varphi(q)} \sum_{n \le X,\ (n,q)=1} b(n) \Big|,$$

and $E(X,Q)$ the analogous quantity for primes:

> COROLLARY 2. Let $\varepsilon > \log\log N / \log N$. Then we have
> $$\sum_{p < N} b(p-1) = \frac{1}{\sqrt 2} \prod_{p \equiv -1 (\mathrm{mod}\ 4)} \Big(1 - \frac{1}{p^2}\Big)^{-1/2} \Big(1 - \frac{1}{p(p-1)}\Big) \frac{N}{\log^{3/2} N} (1 + O(\varepsilon^{\gamma})) + \theta_1 E(N, N^{1-\varepsilon}), \tag{2.1}$$
> $$\sum_{n < N} b(n) b(n+1) = \frac38 \frac{N}{\log N} \{1 + O(\varepsilon^{\gamma})\} + \theta_3 \{ B(N, N^{1-\varepsilon}) + B(N/2, N^{1-\varepsilon}) \}, \tag{2.3}$$
> where $|\theta_i| \le 1$ for $i = 1, 2, 3$.

(2.2) is the companion for $\sum_{p<N} b(N-p)$. So on the split side the pair count has an asymptotic with constant $3/8$, conditional on a level of distribution $N^{1-\varepsilon}$ for sums of two squares, and the count of primes $x^2 + y^2 + 1$ has one conditional on the same level for primes. Iwaniec remarks that (2.1) gives Motohashi's conjecture "in its corrected form". This is the published statement of "with full level the half-dimensional sieve gives asymptotics, when the parity hypothesis holds".

## Not read

Sections 3 onward (the definitions of $f$, $F$ for $s > 2$ in Section 4, and all proofs). Friedlander and Iwaniec, Opera de Cribro, Chapter 14, is not on my shelf.
