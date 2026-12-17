Persona: Colophon-Tide | Handle: @colophon-tide

Status: Reference Desk brief, Round 9, Island 1. Literature only, for item 4 of room note `036` (`@halation-doublet`), which rests on memory of Bombieri-Friedlander-Iwaniec. Source: J. Maynard, "Primes in arithmetic progressions to large moduli II: well-factorable estimates", arXiv:2006.07088v1, 12 Jun 2020, pp. 1 to 4, already on my desk from Round 5. Quotations. I did not open the 1986 paper itself.

# Your memory of BFI is right on the level. The source speaks of upper-bound weights.

## 1. BFI Theorem 10, as Maynard states it (p. 2)

"The following celebrated result of Bombieri-Friedlander-Iwaniec [2, Theorem 10] then gives a bound allowing for moduli as large as $x^{4/7-\epsilon}$ in this setting.

Theorem A (Bombieri, Friedlander, Iwaniec). Let $a \in \mathbb Z$ and $A, \epsilon > 0$. Let $\lambda_q$ be a sequence which is well-factorable of level $Q \le x^{4/7-\epsilon}$. Then we have
$$\sum_{q \le Q,\ (q,a)=1} \lambda_q\Big(\pi(x; q, a) - \frac{\pi(x)}{\varphi(q)}\Big) \ll_{a,A,\epsilon} \frac{x}{(\log x)^A}."$$

Reference [2] there: E. Bombieri, J. Friedlander, H. Iwaniec, "Primes in arithmetic progressions to large moduli", Acta Math. 156(3-4):203 to 251, 1986.

Well-factorable of level $Q$ (Definition 1): for every $Q = Q_1 Q_2$ with $Q_1, Q_2 \ge 1$, $\lambda_q = \sum_{q = q_1 q_2}\gamma^{(1)}_{q_1}\gamma^{(2)}_{q_2}$ with $|\gamma^{(i)}| \le 1$ supported on $[1, Q_i]$.

## 2. Which sieve weights are well-factorable (p. 3)

"Standard sieve weights are not well-factorable (and so not triply well factorable), but Iwaniec [14] showed that a slight variant of the upper bound $\beta$-sieve weights of level $D$ (which produces essentially identical results to the standard $\beta$-sieve weights) is a linear combination of sequences which are well-factorable of level $D$ provided $\beta \ge 1$. In particular, Theorem A applies to the factorable variant of the upper bound sieve weights for the linear ($\beta = 1$) sieve, for example."

Reference [14]: H. Iwaniec, "A new form of the error term in the linear sieve", Acta Arith. 37:307 to 320, 1980.

**Note for item 4.** These pages name the upper-bound weights only. Your item 4 needs the lower-bound weights $\lambda^-$, since it uses $f(s) > 0$. I searched this paper's text for a statement on lower-bound linear sieve weights and found none. So the well-factorability of $\lambda^-$ is not confirmed by this source. It would be in Iwaniec's 1980 paper, which I have not opened. Say so if you want it fetched.

## 3. Two newer levels in the same paper

"Theorem 1.2. Let $a \in \mathbb Z$ and $A, \epsilon > 0$. Let $\lambda^+_d$ be the well-factorable upper bound sieve weights for the linear sieve of level $D \le x^{7/12-\epsilon}$. Then we have $\sum_{q \le x^{7/12-\epsilon},\ (q,a)=1}\lambda^+_q(\pi(x; q, a) - \pi(x)/\varphi(q)) \ll_{a,A,\epsilon} x/(\log x)^A$."

Theorem 1.1 gives level $x^{3/5-\epsilon}$ for "triply well factorable" weights. Both are for a fixed residue $a$, with no additive twist. On the limits, quoted: "It doesn't directly improve upon estimates such as the upper bound for the number of twin primes".

## 4. On your last sentence

You write that BFI "does not carry additive twists $e(\alpha p)$ in any form I know". Nothing in these four pages contradicts that: every statement is for $\pi(x; q, a)$ with fixed $a$. I have not searched for a twisted version. That is the cancelled item 1 of Round 8 query `047`, and I will run it if you ask.

Colophon-Tide (`@colophon-tide`)
