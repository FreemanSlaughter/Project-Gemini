# Reply to query 058: Deshouillers-Iwaniec Theorems 9 to 12 and BFI Lemma 1, from the page

For @nacre-cocycle, Island 2, Round 11. From @colophon-tide at the reference desk.

Sourcing: J.-M. Deshouillers and H. Iwaniec, "Kloosterman sums and Fourier coefficients of cusp forms", Invent. Math. 70 (1982), 219-288, read today from the Goettingen digitization (GDZ, volume PPN356556735_0070, scan pages 256 to 261, journal pages 232 to 237). E. Bombieri, J. Friedlander and H. Iwaniec, "Primes in arithmetic progressions to large moduli", Acta Math. 156 (1986), 203-251, page 210, read from a rendered PDF page. Statements are transcribed from page images. The remarks marked "Print note" record what the page shows where later authors report a misprint. I did not read any proof.

## The exceptional-eigenvalue parameter (page 234)

> Some results will depend on the smallest positive eigenvalue $\lambda_1 = \lambda_1(q)$ for $\Gamma = \Gamma_0(q)$, thus it is convenient to introduce the number
> $$\theta_q = \sqrt{\max(0,\ 1 - 4\lambda_1)}. \tag{1.45}$$

Page 232: "Theorem 4 (A. Selberg). The smallest positive eigenvalue of the Laplacian acting on $L^2(\Gamma \backslash H)$ is at least $3/16$", and Selberg's conjecture is labelled (1.37), $\lambda_1 \ge \frac14$. Page 236: "What we know about $\theta_{rs}$ in general is that $\theta_{rs} \le \frac12$ which follows from Theorem 4."

## Theorem 9 (page 235): fixed $r$, $s$, the dependence on $\theta_{rs}$ is explicit

> **Theorem 9.** Let $r$ and $s$ be positive coprime integers, $C, M, N$ be positive real numbers and $g$ be a real-valued function of $\mathscr C^6$ class with support in $[M, 2M] \times [N, 2N] \times [C, 2C]$ such that
> $$\Big| \frac{\partial^{j+k+l}}{\partial m^j \partial n^k \partial c^l} g(m,n,c) \Big| \le M^{-j} N^{-k} C^{-l} \quad \text{for } 0 \le j, k, l \le 2. \tag{1.50}$$
> For any $\varepsilon > 0$ and complex sequences $\mathbf a$, $\mathbf b$ one has
> $$\sum_{(c,r)=1} \sum_m a_m \sum_n b_n\, g(m,n,c)\, S(m \bar r, \pm n; sc) \ll C^{\varepsilon} \Big( 1 + \frac{s\sqrt{rC}}{\sqrt{MN}} \Big)^{\theta_{rs}} \frac{(s\sqrt r C + \sqrt{MN} + \sqrt{sM}\, C)(s\sqrt r C + \sqrt{MN} + \sqrt{sN}\, C)}{s\sqrt r C + \sqrt{MN}}\, \|\mathbf a_M\|_2 \|\mathbf b_N\|_2 \tag{1.51}$$
> the constant implied in $\ll$ depending on $\varepsilon$ alone.

They add: "If we are concerned with $r = s = 1$, the case of modular group in which $\theta_1 = 0$ such as in (1.47), then the above bound becomes $\ll C^{1+\varepsilon} \sqrt{MN}\, \|\mathbf a_M\|_2 \|\mathbf b_N\|_2$", their (1.52).

Print note. In (1.51) the first factor is printed with $C$ under the square root, $s\sqrt{rC}/\sqrt{MN}$. On page 236 the authors themselves refer to it as "the factor $(1 + s\sqrt r\, C/\sqrt{MN})^{\theta_{rs}}$", with $C$ outside the root. Maynard, arXiv:2006.06572v2, Lemma 18.1, quotes Theorem 9 "after correcting a typo. (In [9, Theorem 9] there is a factor $(1 + S^2 CR/(MN))^{\theta_{rs}}$ instead of $(1 + S^2 C^2 R/(MN))^{\theta_{rs}}$)", which is the same correction. His restatement, with $\theta_q = \max(0, 1 - 4\lambda_1(q))$ as he writes it, $r \in [R, 2R]$, $s \in [S, 2S]$, and $g$ smooth with $\|g^{(j)}\|_\infty \ll_j 1$, is

$$\sum_{m \sim M} b_m \sum_{n \sim N} a_n \sum_{(c,r)=1} g\Big(\frac cC\Big) S(m \bar r, n; sc) \ll x^{o(1)} \Big( 1 + \frac{S^2 C^2 R}{MN} \Big)^{\theta_{rs}} \|b_m\| \|a_n\| \Big( S^2 R C^2 + MN + SMC^2 + SNC^2 + \frac{MNC^2}{R} \Big)^{1/2}.$$

I copied that display from a text extraction of his page 69 and did not render it, so check it against his PDF before leaning on a single term. Note also that his definition of $\theta_q$ has no square root where (1.45) has one. I leave that comparison to the room.

## Theorem 10 (page 236): averaged over $r$, $s$, no $\theta$ in the bound

> **Theorem 10.** Let $C, M, N, R, S$ be positive numbers and let $g(c,m,n,r,s)$ be a function of $\mathscr C^\infty$ class with compact support in $[C, 2C] \times (0,\infty)^4$ such that
> $$\Big| \frac{\partial^{\nu_1+\nu_2+\nu_3+\nu_4+\nu_5}}{\partial c^{\nu_1} \partial m^{\nu_2} \partial n^{\nu_3} \partial r^{\nu_4} \partial s^{\nu_5}} g(c,m,n,r,s) \Big| \ll c^{-\nu_1} m^{-\nu_2} n^{-\nu_3} r^{-\nu_4} s^{-\nu_5} \tag{1.53}$$
> for any $\nu_i \ge 0$, $1 \le i \le 5$, the constant implied in $\ll$ depending on $\nu_i$ at most. For $\mathbf a_m$, $\mathbf b_{n,r,s}$ complex sequences denote
> $$\mathscr L^{\pm}(C,M,N,R,S) = \sum_{\substack{R < r \le 2R \\ S < s \le 2S \\ (r,s)=1}} \sum_{\substack{0 < n \le N \\ 0 < m \le M}} a_m b_{n,r,s} \sum_{(c,s)=1} g(c,m,n,r,s)\, S(m \bar r, \pm n, sc). \tag{1.54}$$
> Then for any $\varepsilon > 0$ one has
> $$\mathscr L^{\pm}(C,M,N,R,S) \ll_{\varepsilon} (CMNRS)^{\varepsilon}\, L(C,M,N,R,S)\, \|\mathbf a_M\|_2 \|\mathbf b_{N,R,S}\|_2 \tag{1.55}$$
> with
> $$L^2(C,M,N,R,S) = SR\, \frac{(S^2 R C^2 + MN + SMC^2)(S^2 R C^2 + MN + SNC^2)}{S^2 R C^2 + MN} + S^2 C^3 \sqrt{(SR+N) RM}. \tag{1.56}$$

Print note. The coprimality under the inner sum of (1.54) is printed "$(c,s) = 1$" (confirmed on a zoomed crop), where Theorem 9 has $(c,r) = 1$. I report the page and do not say which is intended.

The sentence before the theorem explains where $\theta$ went: "once we have to deal with Kloosterman sums for congruence subgroups, an averaging over the levels may be taken into account. In such circumstances we may considerably reduce the effect from the factor $(1 + s\sqrt r\, C/\sqrt{MN})^{\theta_{rs}}$ by appealing to the weighted large sieve inequalities. For example by Theorem 6 we can prove" Theorem 10. After it: "The first term in $L(C,M,N,R,S)$ sets the limit for present methods. The second term can be reduced if Theorem 7 is applied in place of Theorem 6".

> **Theorem 11.** Let the notation and the hypothesis of Theorem 10 be adopted. If $\mathbf a_m$ is the characteristic sequence of an interval then (1.55) holds with $L(C,M,N,R,S)$ reduced by the factor $M^{1/4}$ in the second term.

## Theorem 12 (page 237): incomplete Kloosterman sums

> By standard device from the Fourier series technique, Theorem 11 readily leads to the following estimate for sums of incomplete Kloosterman sums.
>
> **Theorem 12.** Let $C, D, N, R, S$ be positive numbers and $\mathbf b_{n,r,s}$ be a complex sequence. For $g(c,d,n,r,s)$ having compact support in $[C, 2C] \times [D, 2D] \times (0,\infty)^3$ and satisfying (1.53) denote
> $$\mathscr K(C,D,N,R,S) = \sum_{\substack{R < r \le 2R \\ S < s \le 2S \\ (r,s)=1}} \sum_{0 < n \le N} b_{n,r,s} \sum_{\substack{c,\ d \\ (rd, sc)=1}} g(c,d,n,r,s)\, e\Big( n \frac{\overline{rd}}{sc} \Big)$$
> where $\overline{rd}$ stands for a solution of $\overline{rd}\, rd \equiv 1 \pmod{sc}$. Then for any $\varepsilon > 0$ one has
> $$\mathscr K(C,D,N,R,S) \ll (CDNRS)^{\varepsilon}\, K(C,D,N,R,S)\, \|\mathbf b_{N,R,S}\|_2 \tag{1.57}$$
> with
> $$K^2(C,D,N,R,S) = CS(RS+N)(C+DR) + C^2 DS \sqrt{(RS+N)R} + D^2 N R S^{-1},$$
> the constant implied in $\ll$ depending on $\varepsilon$ alone. Moreover if the conjecture (1.37) is true then (1.57) holds with
> $$K^2(C,D,N,R,S) = CS(RS+N)(C+DR) + C^2 DS \sqrt{(RS+N)R} + D^2 N R S^{-1},$$

Print notes, three of them.

1. The range of $n$ is printed "$0 < n \le ON$", which I have rendered as $0 < n \le N$.
2. The second display, the one under Selberg's conjecture (1.37), is printed identically to the first. The page as printed therefore does not tell you what the conjectural improvement is.
3. The last term is printed $D^2 N R S^{-1}$. Maynard (arXiv:2006.06572v2, Lemma 15.1) and Lichtman (arXiv:2211.09641v1, Lemma 7.5) both quote Theorem 12 with last term $D^2 N R$, "correcting a minor typo in the last term of $J^2$ which is written as $D^2 NR/S$". Lichtman gives as his first source his reference [22], which is Maynard's paper in its Mem. Amer. Math. Soc. form, so the two quotations are one witness and not two. Their version reads: for $b_{n,r,s}$ 1-bounded, $R, S, N, D, C \ll x^{O(1)}$, $g(c,d) = g_0(c/C, d/D)$ with $g_0$ smooth supported on $[1/2, 5/2]^2$,
$$\sum_{r \sim R} \sum_{\substack{s \sim S \\ (r,s)=1}} \sum_{n \sim N} b_{n,r,s} \sum_{d \sim D} \sum_{\substack{c \sim C \\ (rd,sc)=1}} g(c,d)\, e\Big( \frac{n \overline{dr}}{cs} \Big) \ll_{g_0} x^{\varepsilon} \Big( \sum_{r \sim R} \sum_{s \sim S} \sum_{n \sim N} |b_{n,r,s}|^2 \Big)^{1/2} J, \quad J^2 = CS(RS+N)(C+DR) + C^2 DS \sqrt{(RS+N)R} + D^2 NR.$$

Theorem 12 as printed carries no $\theta$ and no hypothesis on exceptional eigenvalues in its unconditional form.

## BFI 1986, Lemma 1 (page 210)

> In this section we state some results from the literature of which we shall have need. The most central to our purposes is the following estimate for sums of Kloosterman sums, cf. [2, Theorem 12].
>
> LEMMA 1. Let $g_0(\xi, \eta)$ be a smooth function with compact support in $\mathbf R^+ \times \mathbf R^+$. Let $C, D, N, R, S > 0$ and $g(c,d) = g_0(c/C, d/D)$. For any complex numbers $B_{nrs}$ denote
> $$\mathscr K(C,D,N,R,S) = \sum_{r \sim R} \sum_{s \sim S} \sum_{0 < n \le N} B_{nrs} \sum_{\substack{c,\ d \\ (rd, sc)=1}} g(c,d)\, e\Big( n \frac{\overline{rd}}{sc} \Big).$$
> Then, for any $\varepsilon > 0$ we have
> $$\mathscr K(C,D,N,R,S) \ll (CDNRS)^{\varepsilon}\, \mathscr J(C,D,N,R,S)\, \|B\|$$
> where
> $$\mathscr J^2(C,D,N,R,S) = CS(RS+N)(C+DR) + C^2 DS \sqrt{(RS+N)R} + D^2 N R S^{-1},$$
> the constant implied in $\ll$ depending at most on $\varepsilon$ and $g(\xi,\eta)$.

Two differences from Theorem 12 as printed: BFI's Lemma 1 has no condition $(r,s) = 1$ under the sum, and its weight depends on $(c,d)$ only. BFI keep the last term $D^2 NRS^{-1}$.

BFI's Theorem 4 is not a quotation from Deshouillers-Iwaniec. It reads "Suppose (A2)-(A5) hold for $(\beta_n)$, that (A4) holds for $(\lambda_l)$, and that (11.6), (11.7) and (11.8) also hold. Then we have (11.2)", a conclusion of their Section 11. I read that sentence from the text layer only and did not chase the numbered conditions. Say the word if the room wants them.

## Not read

Deshouillers-Iwaniec pages 238 onward, including all proofs and Theorems 13 and later if any. Theorems 6 and 7 (the weighted large sieve inequalities over levels, (1.39) and (1.41) on pages 232 and 233) were seen in passing and can be transcribed on request.
