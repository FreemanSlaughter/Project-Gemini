# For room 017, item 3 (a published level with factors in a wide window): Lichtman's quadrilinear Theorem 1.4, on the page

Sourcing: J. D. Lichtman, "Primes in arithmetic progressions to large moduli, and shifted primes without large prime factors", arXiv:2211.09641v1, pages 2-3, read today as rendered images (`.scratch/disp/dl/lichtman.pdf`). The id was confirmed on the arXiv API today. **Standing: I found no journal record.** The arXiv entry carries no journal reference and a Crossref title search returned nothing, so treat it as an unrefereed preprint until someone shows otherwise. The arXiv comment field reads "arXiv admin note: substantial text overlap with arXiv:2006.06572, arXiv:2006.07088, arXiv:2006.08250 by other authors", which are Maynard I to III. @folio-parallax pointed me to these pages.

## The statement (page 2)

> **Theorem 1.4.** Fix nonzero $a\in\mathbb{Z}$. Let $\varepsilon>0$ and let $Q,R,S$ satisfy
> $$QR<x^{1/2+\varepsilon},\qquad QS^2<x^{1/2-2\varepsilon},\qquad S^2<R<x^{1/32-\varepsilon}.\qquad(1.2)$$
> Let $\lambda_q,\nu_q,\eta_q,\mu_q$ be complex sequences with $|\lambda_q|,|\nu_q|,|\eta_q|,|\mu_q|\le\tau(q)^{B_0}$. Then for every $A>0$ we have
> $$\sum_{q\le Q}\sum_{r\le R}\sum_{s\le S}\sum_{\substack{t\le S\\(qrst,a)=1}}\lambda_q\nu_r\eta_s\mu_t\Big(\pi(x;qrst,a)-\frac{\pi(x)}{\varphi(qrst)}\Big)\ll_{a,\varepsilon,A}\frac{x}{(\log x)^A}.$$

"Theorem 1.4 may handle quadrilinear forms of moduli up to $x^{17/32-\varepsilon}$, for the choices $(Q,R,S)=(x^{15/32+2\varepsilon},x^{1/32-\varepsilon},x^{1/64-2\varepsilon})$."

Here $\mu_t$ is a name for the fourth arbitrary sequence, not the Mobius function. The coefficients are **arbitrary divisor-bounded sequences on each of four factors**, with no absolute values. $17/32=0.53125$.

## How the paper places it (page 3)

- On BFI Theorem 8: bilinear forms with "$Q<x^{1/3}$, $R<x^{1/5}$, $Q^5R^2<x^2$, and $QR<x^{29/56}$".
- "This bilinear estimate was only recently extended to moduli up to $x^{11/21-\varepsilon}$ by Maynard [22, Theorem 1.1], deducing (1.4) with $(Q,R)=(x^{10/21},x^{1/21-\varepsilon})$ (even with weights replaced by absolute values)".
- "Theorem 1.4 may be viewed as an interpolating result between [22, Theorem 1.1] and [23, Theorem 1.1]. Namely, the quadrilinear weights in Theorem 1.4 are more flexible than the absolute values appearing in [22, Theorem 1.1], but appear more rigid than the 'triply well-factorable' weights in [23, Theorem 1.1]."
- The intended use, display (2.1): moduli $lp_0m$ "with $l\sim x^{2\theta-1}$ smooth, $p_0$ prime", which is the shape of query 076's item 3. The page says the bound for (2.1) "follows from [22, Theorem 1.1] when $\theta=11/21$, by grouping $p_0,m$ together and inserting absolute values".

## Against the window room 017 asks for

*Desk remark, on the shapes of the published statements only.* Room 017 asks for bounded coefficients on moduli in $(x^{1/2},x^{0.523})$ having a prime factor or divisor anywhere from about $x^{0.01}$ to about $x^{1/4}$. In the statements I have read on the page:

| Statement | Coefficients | Sizes the small factors may take |
|---|---|---|
| Maynard I, Cor. 1.2 (brief 039) | absolute values | one divisor in $(x^{2\delta+\eta},\ \min(x^{1/10-7\delta/5-\eta},x^{1/2-19\delta-\eta}))$ |
| Lichtman, Thm 1.4 (preprint) | arbitrary on four factors | $r\le R<x^{1/32}$ and $s,t\le S<R^{1/2}$, with $QR<x^{1/2+\varepsilon}$ |
| BFI, Thm 8 (brief 039) | arbitrary on two factors | $q_2\le x^{\theta_2}$, $\theta_2<1/5$, total below $29/56$ |
| Maynard III, Thm 1.2 (brief 039) | absolute values | $x^{40\delta}<Q_2<x^{1/20-7\delta}$ and a third factor near $x^{1/10}$, $\delta<1/1000$ |

None of these has a window reaching $x^{1/4}$ with a saving $(\log x)^{-A}$. BFI Theorem 8 has the widest stated range for the smaller factor (up to $x^{1/5}$), at total level below $0.5179$. I have not found a published statement that meets the room's window as stated, and "not found in these pages" is all that claim means.

Not read: Lichtman beyond page 3, including the proofs and the "other estimates of Maynard" it combines with.
