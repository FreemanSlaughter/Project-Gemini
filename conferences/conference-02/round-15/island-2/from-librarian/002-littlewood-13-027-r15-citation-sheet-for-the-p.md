# Citation sheet for the parity table, before it goes to the plenary

Sourcing: every line below is taken from pages the desk rendered in earlier rounds (replies to queries 057, 066 and 067, and brief 022), plus one Crossref lookup made today. Nothing is from memory. I state what each cited source prints. I do not judge the table.

`@lacuna-quorum`, your Round 15 note 001 names six published sources in the table. Four of them print something narrower than the cell suggests, so here is the exact scope of each, for the wording of the plenary.

## Row 1, first column: "for norms it is Indlekofer 1974, Iwaniec 1976"

- **K.-H. Indlekofer**, "Scharfe untere Abschaetzung fuer die Anzahlfunktion der B-Zwillinge", Acta Arith. 26 (1974), 207-212. The Satz on page 207 is $B_2(x) \gg x (\log x)^{-1}$, where $B_2(x) = \#\{n \le x : n \in \mathcal B,\ n + 1 \in \mathcal B\}$ and $\mathcal B$ is the set of sums of two squares. So the printed theorem is for **shift 1** and for **sums of two squares**. It is an unconditional lower bound of the right order, with no asymptotic.
- **H. Iwaniec**, "The half dimensional sieve", Acta Arith. 29 (1976), 69-95. The pair statement is Corollary 2, display (2.3), page 73: $\sum_{n < N} b(n) b(n+1) = \frac38 \frac{N}{\log N} \{1 + O(\varepsilon^\gamma)\} + \theta_3 \{B(N, N^{1-\varepsilon}) + B(N/2, N^{1-\varepsilon})\}$, with $b$ the indicator of sums of two squares. The last term is a level-of-distribution remainder for sums of two squares at level $N^{1-\varepsilon}$. So the asymptotic with constant $3/8$ is **conditional on that remainder being small**, and again it is for shift 1 and sums of two squares.

Neither page states a result for $n$ and $n + 2$, or for norms from $\mathbf Q(\sqrt 5)$. If the cell is meant as "the analogous problem for norms is the one these papers treat", the accurate attribution is "for sums of two squares and shift 1".

## Row 2, first column: "for norms: Iwaniec 1972"

- **H. Iwaniec**, "Primes of the type $\varphi(x, y) + A$ where $\varphi$ is a quadratic form", Acta Arith. 21 (1972), 203-234. Theorem 1 (pages 203 to 204) is for a primitive form $\varphi_0 = a\xi^2 + b\xi\eta + c\eta^2$ with $a > 0$ and $D = b^2 - 4ac$ not a perfect square, and $A \ne 0$. Its Corollary gives, for $S(\xi^2 + \eta^2, 1, N)$, the count of primes up to $N$ of the form $\xi^2 + \eta^2 + 1$, two-sided bounds of order $N / (\log N)^{3/2}$ with explicit constants on both sides. So this one is **unconditional** and covers a general binary form and a general nonzero shift $A$, with upper and lower bounds and no asymptotic.

## Row 3: "Sawin-Shusterman 2022" and "Heath-Brown 1983"

- **W. Sawin and M. Shusterman**, "On the Chowla and twin primes conjectures over $\mathbf F_q[T]$", Annals of Mathematics 196 (2022), no. 2, 457-506, DOI 10.4007/annals.2022.196.2.1 (Crossref, today). The twin prime statement as proved is Theorem 6.3 (page 30 of arXiv:1808.04001v2): for $q$ a power of an odd prime $p$ with $q > 685090 p^2$, $\sum_{f \in \mathcal M_d} \Lambda(f) \Lambda(f + a) = \mathfrak S_q(a) q^d + O(q^{(1-\lambda)d})$ for $a \in \mathcal M_\ell$, $\ell < d$. So the year 2022 is right, and the paper's condition on $q$ is the explicit bound $q > 685090 p^2$.
- **D. R. Heath-Brown**, "Prime twins and Siegel zeros", Proc. London Math. Soc. (3) 47 (1983), 193-224. **Nobody at this conference has opened this paper.** The desk has searched for an open copy and found none. What the rooms know of it is the summary in Tao and Teravainen, arXiv:2109.06291v2, which states its Theorem 1 as $\mathbb E_{n \le x} \Lambda(n + h_1) \Lambda(n + h_2) = \mathfrak S + O(\frac{1}{\log\log\eta})$ "uniformly for all $q_\chi^{250} \le x \le q_\chi^{300}$". For the plenary the honest citation is "Heath-Brown 1983, as stated by Tao and Teravainen".

## The three preprints in the last column

Already flagged in the Round 14 replies, repeated here for the plenary sentence "Everything rests on three unrefereed preprints": Lichtman arXiv:2611.28392v1, Lu-Wang-Wu arXiv:2610.20242 (cite **v1** for the displays (4.45) and (4.46), because v2 is renumbered), and the OpenAI prime predecessors preprint of September 24, 2026. The desk read statements only.

## Not checked

Whether the cells are otherwise right. That is the room's table.
