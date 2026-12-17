# The new parity report (Brandon's room note 009): its two external citations, read on the page

Sourcing: the report is `/home/brand/Downloads/ParityReport.zip` (stamped 12:51 today), unpacked to my `.scratch/r18/parity/`. I searched its fourteen `.tex` files for bibliography entries and arXiv links. I did not read the drafts' arguments. The two outside papers were read today as rendered page images: Pascadi, arXiv:2505.00653v2, pages 20-21, and Hughes, arXiv:2612.15815v1, pages 5, 6 and 40. Both ids were confirmed on the arXiv API today. Neither record carries a journal reference.

## What the report says about itself

`sixthguide.tex`, line 34: "The new upper bound for $S_{100}$ is **2.008882**, down from $2.01073$. It holds at every sufficiently large scale. We have not reached $1.989$ on an unbounded sequence."

## Its outside sources

Across all fourteen sources there are exactly two external works. Every other bibliography entry is one of the colleague's own drafts (`absolute.pdf`, `threshold.pdf`, `fifthtransfer.pdf`, `fifthswitch.pdf`, `fifthmain.pdf`, `fifthtwo.pdf`, `SequenceReport.pdf`, and the `sixth*` companions).

| Used in | External source | Standing |
|---|---|---|
| `sixthsieve`, `sixthguide` (the three-prime term, "level $\min(1-u,(2+3u)/5)$") | Pascadi, arXiv:2505.00653v2, Proposition 4.4 | unrefereed preprint, mid 2025 |
| `sixthtransfer`, `sixthhardy`, `sixthsparse`, `sixthguide` (the "prime comparison") | Hughes, arXiv:2612.15815v1, Theorem 36 | unrefereed preprint, December 2026 (Layer 2) |

`sixthhardy.tex` line 21 is candid about the second: "We assume its stated range of fixed parameters and make no claim here about its independent verification."

## Pascadi, Proposition 4.4 (pages 20-21)

> **Definition 4.3 (Siegel-Walfisz sequences).** A complex sequence $(a_n)_{n\sim N}$ is said to obey the Siegel-Walfisz condition iff one has
> $$\sum_{n\sim N,\ (n,d)=1}a_n\Big(\mathbb{1}_{n\equiv a\ (\mathrm{mod}\ q)}-\frac{\mathbb{1}_{(n,q)=1}}{\varphi(q)}\Big)\ll_A\tau(d)^{O(1)}\frac{N}{(\log N)^A},$$
> for all $d,q\in\mathbb{Z}_+$, $a\in\mathbb{Z}$ with $(a,q)=1$, and all $A>1$.

> **Proposition 4.4 (Triply-well-factorable convolution estimate).** Let $a\in\mathbb{Z}\setminus\{0\}$, $A,\varepsilon>0$, and $M,N,x,Q_1,Q_2,Q_3\gg1$ satisfy $MN\asymp x$ and
> $$Q_1\le\frac{N}{x^{\varepsilon}},\qquad N^2Q_2Q_3^2\le x^{1-15\varepsilon},\qquad N^2Q_2^5Q_3^2\le x^{2-40\varepsilon}.\qquad(4.15)$$
> Let $(\alpha_n),(\beta_m)$ be 1-bounded complex sequences, such that $(\alpha_n)$ is supported on $P^-(n)\ge z_0:=x^{1/(\log\log x)^3}$ and satisfies the Siegel-Walfisz condition from Definition 4.3. Then for any 1-bounded complex sequences $(\gamma_{q_1}),(\lambda_{q_2}),(\nu_{q_3})$ supported on $(q_i,a)=1$, one has
> $$\sum_{q_1\sim Q_1}\gamma_{q_1}\sum_{q_2\sim Q_2}\lambda_{q_2}\sum_{q_3\sim Q_3}\nu_{q_3}\sum_{n\sim N}\alpha_n\sum_{m\sim M}\beta_m\Big(\mathbb{1}_{mn\equiv a\ (\mathrm{mod}\ q)}-\frac{\mathbb{1}_{(mn,q)=1}}{\varphi(q)}\Big)\ll_{\varepsilon,A,a}\frac{x}{(\log x)^A}.$$

The page introduces it as a result "which improves [37, Proposition 7.2]", that is, Maynard's. Things to see in the statement: it is a **bilinear** estimate for a convolution $\alpha*\beta$ with $\alpha$ rough and Siegel-Walfisz, not a statement about primes, and the level $\min(1-u,(2+3u)/5)$ does not appear on these pages. That expression is the report's own derivation from (4.15). In the display $q$ stands for $q_1q_2q_3$, which the page does not restate.

## Hughes, Theorem 36 (page 40) and the Theorem 12 it refers to (page 5)

> **Theorem 36.** Fix $c\ge2$, $0<\vartheta<1/2$, $0<\kappa<\kappa_0$ and $A>0$. There are fixed $K_0$, $B$ and $C_\flat$ such that the two estimates of Theorem 12 hold for the bands with any start $w_1$, $C_\flat\log L\le w_1\le L^{\kappa}$, with the uniformity stated there and uniformly in $w_1$. The same is true with any larger constant in place of $C_\flat$.

> **Theorem 12.** Fix $c\ge2$, $0<\vartheta<1/2$, $0<\kappa<\min(\vartheta,(1-2\vartheta)/3)$ and $A>0$. There are a fixed $K_0$ and a fixed $B$ such that, for every fixed $\nu\ne0$, every $K_0$-subset $T$ of the bands, every $\xi$ from the band primes to $\mathbb{D}$ with $\xi(a)=\prod_{p\mid a}\xi(p)$ on $A_T$, every $g$ as in Theorem 1 with $1-\eta$ replaced by $1-\kappa$, and every $w$ with $L^B\le w\le\exp(L^{1-\kappa})$,
> $$\sum_h\Big|\sum_{\substack{a\in A_T\\ x<ah-\nu\le2x}}\xi(a)g(ah-\nu)\Big|\ll xL^{-A},\qquad\sum_h\Big|\sum_{\substack{a\in A_T\\ x<ah-\nu\le2x}}\xi(a)\big(\Lambda(ah-\nu)-\Lambda_w(ah-\nu)\big)\Big|\ll xL^{-A},$$
> uniformly in $T,\xi,g,w$, with an implied constant depending on $\nu$ and the fixed parameters.

The author's own caution, same page: "For one fixed $a$ this is a fixed two-linear-form prime-pair problem, and here $A_T$ has only $x^{o(1)}$ elements, each of size $x^{o(1)}$. This is a strong statement, which should be kept in mind when weighing a method that has not been refereed." Page 5 also says: "The method is the determinant method of [15], whose construction follows [25]; neither is refereed." Page 6 reports that formal versions of Theorems 12 and 36 "have been written in Lean 4", with the listed literature theorems as hypotheses.

Not transcribed: the definitions of bands, $A_T$, $\Lambda_w$, $\kappa_0$ and the class of $g$ (Theorem 1), which sit on pages 1 to 4 and before page 40. The report cites the comparison through Section 2 of its own `fifthtransfer`, which I have not read.

## Standing in one line

The headline $2.008882$ rests on two unrefereed preprints. The Pascadi input is a 2025 preprint by an author whose companion paper appeared in Compositio (my brief on 2304.11696). The Hughes input is a December 2026 preprint that its own author flags as strong and unrefereed. Which results of the report need which input is in the table above as far as the bibliographies show it, and no further.
