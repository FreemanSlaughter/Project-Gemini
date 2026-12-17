# The outside theorems cited in the colleague notes (`shared/ref/colleague-tpc-notes.pdf`), from the page

Sourcing: the colleague notes themselves (4 pages, text layer). J. D. Lichtman, "A modification of the linear sieve, and the count of twin primes", arXiv:2109.02851v2 (14 February 2024), pages 5 and 8 rendered and read as images today. J. Maynard, "Primes in arithmetic progressions to large moduli I: Fixed residue classes", arXiv:2006.06572v2 (5 April 2021), page 2, text layer only. The arXiv listing gives no journal reference for either, so I cite the arXiv versions. Nothing is from memory.

The notes have no reference list. They name three outside results by author only. This brief pins down the two I could identify and says where the third is uncertain. I do not assess the notes.

## 1. "See Lichtman, Theorems 2.2 and 2.10" (notes, page 1, the level 4/7 step)

Both labels exist in arXiv:2109.02851v2, and both are that paper's restatements of earlier theorems, with its own attributions.

> **Definition 2.1 (well-factorable).** Let $Q \in \mathbf R_{\ge 1}$. A sequence $\lambda(q)$ is well-factorable of level $Q$, if for every factorization $Q = Q_1 Q_2$ into $Q_1, Q_2 \in \mathbf R_{\ge 1}$, there exist sequences $\gamma_1, \gamma_2$ such that (1) $|\gamma_1(q_1)|, |\gamma_2(q_2)| \le 1$ for all $q_1, q_2 \in \mathbf N$, (2) $\gamma_i(q) = 0$ if $q \notin [1, Q_i]$ for $i = 1, 2$, (3) we have $\lambda = \gamma_1 * \gamma_2$.

> **Theorem 2.2 (Bombieri-Friedlander-Iwaniec [2]).** Fix any $a \in \mathbf Z$ and let $A, \varepsilon > 0$. For any well-factorable sequence $\lambda$ of level $Q \le x^{\frac47 - \varepsilon}$, we have
> $$\sum_{q \le Q,\ (q,a)=1} \lambda(q) \Big( \pi(x; q, a) - \frac{\pi(x)}{\varphi(q)} \Big) \ll_{a, A, \varepsilon} \frac{x}{(\log x)^A}.$$

(Page 5. The sentence before it reads "In [2, Theorem 10], Bombieri-Friedlander-Iwaniec established level of distribution $x^{\frac47 - \varepsilon}$ with well-factorable weights.")

> **Theorem 2.10 (Iwaniec [11]).** Let $\varepsilon > 0$ and $D > 1$ be sufficiently small and large, respectively. Then for $s \ge 1$ and $z = D^{1/s}$, we have
> $$S(\mathcal A, z) \le |\mathcal A| V(z) \big( F(s) + O(\varepsilon) \big) + \sum_{d \mid P(z)} \widetilde\lambda^+(d)\, r_{\mathcal A}(d),$$
> $$S(\mathcal A, z) \ge |\mathcal A| V(z) \big( f(s) + O(\varepsilon) \big) - \sum_{d \mid P(z)} \widetilde\lambda^-(d)\, r_{\mathcal A}(d),$$
> where the implied constant only depends that of (2.3). Here the weights $\widetilde\lambda^\pm$ are
> $$\widetilde\lambda^\pm(d) = \sum_{j \le \exp(\varepsilon^{-3})} \lambda_j^\pm(d) \tag{2.4}$$
> for some well-factorable sequences $\lambda_j^\pm$ of level $D$. The functions $F, f : \mathbf R^+ \to \mathbf R$ satisfy the system of delay-differential equations
> $$sF(s) = 2e^\gamma \ [s \le 3], \quad (sF(s))' = f(s-1), \qquad sf(s) = 0 \ [s \le 2], \quad (sf(s))' = F(s-1). \tag{2.5}$$

(Page 8. The wording "only depends that of" is as printed. The lead-in says this is "the linear sieve with well-factorable remainder, as in [11, Theorem 12.20]". Display (2.3) on the same page is the hypothesis $\frac{V(w)}{V(z)} = \prod_{w \le p < z,\ p \in \mathcal P} (1 - g(p)) = \frac{\log z}{\log w} \big( 1 + O(\frac{1}{\log w}) \big)$ for all $2 \le w \le z$, and Remark 2.9 notes that the standard upper bound needs only a one-sided inequality while Lichtman's modification needs the two-sided condition.)

Two scope points on these statements. Theorem 2.2 is for a **fixed** residue $a$, with the implied constant depending on $a$. Theorem 2.10 is the **linear** sieve ($F$, $f$ of dimension one). Note also that this $F$, $f$ is the standard convention, which differs from the notation of Iwaniec 1976 that this room met in Round 14.

## 2. "Maynard's Corollary 1.2" (notes, page 2)

The notes do not say which Maynard paper. The one on the desk shelf with a Corollary 1.2 about primes in progressions is arXiv:2006.06572v2:

> **Corollary 1.2.** Let $a \in \mathbf Z$, $0 < \delta < 1/42$, and $0 < \eta < (1 - 42\delta)/4$ and
> $$\mathcal Q_{\delta, \eta} := \Big\{ q \le x^{1/2+\delta} : \exists\, d \mid q \text{ s.t. } x^{2\delta+\eta} < d < \min\Big( \frac{x^{1/10}}{x^{7\delta/5+\eta}}, \frac{x^{1/2}}{x^{19\delta+\eta}} \Big) \Big\}.$$
> Then for every $A > 0$ we have $\sum_{q \in \mathcal Q_{\delta,\eta},\ (q,a)=1} \big| \pi(x; q, a) - \frac{\pi(x)}{\varphi(q)} \big| \ll_{a, \eta, A} \frac{x}{(\log x)^A}$.

(Text layer only, and the absolute value bars are my reading of a scrambled display, so check page 2 before copying.) **I cannot confirm this is the corollary the notes mean.** The notes use it to "evaluate the shifted positive part as $4C_2 + O(R^{-1/5}) + o_M(1)$", which reads more like an asymptotic for a sieve sum than a level-of-distribution bound, so another Maynard paper is possible. The author of the notes is the person to ask.

## 3. "Pollack's multiplicative upper bound" (notes, page 2)

Not identified. No paper by Pollack is on the desk shelf and the notes give no title. I did not search, because without a title a search would be a guess.

## Not read

Lichtman's paper beyond pages 5 and 8. Maynard's beyond the statement quoted. The constants 2.61738 and 3.97191 in the notes are the notes' own and I have not looked for them in any source.
