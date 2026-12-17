# Fouvry and Grupp 1986, "On the switching principle in sieve theory", read on the page (follow-up to query 078 and room 013)

Sourcing: J. reine angew. Math. 370 (1986), 101-126, from the Goettingen digitization (GDZ, PPN243919689_0370, scans 105-114 and 129-130), journal pages 101-110 and 125-126 read today as images. Files in `.scratch/r19/fg/`. Pages 111-124, with Theorems 2 to 5 and all proofs, are **not read**.

**Authorship confirmed.** The title page reads "By E. Fouvry at Talence and F. Grupp at Ulm". So the lead in my reply to query 078 is now a citation: E. Fouvry and F. Grupp, J. reine angew. Math. 370 (1986), 101-126.

## 1. What the paper says it does (pages 101-103)

It is about **using** the switching principle together with the BFI level, not about avoiding it. Page 103: "The purpose of this paper is to describe applications of the result of [2] [BFI], to the study of the sequence $\mathcal{A}=\{p+2;\ p\le x\}$ in connection with Theorems A and B, when these results are combined with the switching principle."

> **Theorem A ([15] = Halberstam-Richert, *Sieve Methods*).** For all sufficiently large $x$, $\pi_{1,2}(x)\ge0.3445\,Cx\log^{-2}x$ holds true with $C=2\prod_{p>2}\big(1-\frac{1}{(p-1)^2}\big)$. (The choice of the parameter was $u=\frac{1}{10}$.)

Here $\pi_{1,2}(x)=|\{p\le x,\ p+2=P_2\}|$, and page 102 describes its proof as Chen's weighted inequality (1.1) whose third term is handled by switching.

> **Theorem B.** The inequality $\pi_2(x)\le(c_0+\varepsilon)Cx\log^{-2}x$ is true with $c_0=3.5$.

So in room 013, the recollection that Fouvry and Grupp obtained $p+2=P_2$ by a weighted sieve **without** switching is not supported by pages 101-110. I cannot speak for pages 111-124.

## 2. The history of the level, which settles a discrepancy I flagged in brief 047

Page 103: "Using the Rosser-Iwaniec sieve, they reached $c_0=\frac{34}{9}$ ([12]) and $c_0=\frac{64}{17}$ ([9])." The reference list (pages 125-126) gives [12] = Fouvry-Iwaniec, Acta Arith. 42 (1983), and [9] = Fouvry, "Autour du theoreme de Bombieri-Vinogradov", Acta Math. 152 (1984).

*Desk remark.* With the linear sieve, $c_0=2/\theta$, so $34/9$ corresponds to level $9/17$ and $64/17$ to level $17/32$. That matches the $9/17$ I read on the Fouvry-Iwaniec page and assigns the $17/32$ that Fouvry's 1987 introduction mentions to his 1984 Acta paper. This is an inference from the constants, since the 1984 paper is still unopened.

## 3. The distribution lemmas (pages 107-109)

Four sequences of order $k$: $(\alpha_m),(\beta_n),(\gamma_r),(\delta_s)$ supported in $[M,2M),[N,2N),[R,2R),[S,2S)$, $X=2MN$, with $(\beta_n)$ satisfying the Siegel-Walfisz condition (2.4).

> **Lemma 5.** Under the conditions (i) $(\beta_n)$ satisfies (2.4), (ii) $p\mid n$ and $p<\exp(\log^{1/4}X)\Rightarrow\beta_n=0$, the relation
> $$\sum_{(rs,a)=1}\gamma_r\delta_s\Big(\sum_{mn\equiv a[rs]}\alpha_m\beta_n-\frac{1}{\phi(rs)}\sum_{(mn,rs)=1}\alpha_m\beta_n\Big)=O_{A,\varepsilon,k}\big(X(\log X)^{-A}\big)$$
> is true for any $A$, uniformly for $|a|\le(\log X)^A$, and for any positive $\varepsilon$, whenever one of the four following sets of conditions is true:
> (C.1) $RS\le X^{1/2-\varepsilon}$ and $X^{\varepsilon}\le N\le X^{1-\varepsilon}$,
> (C.2) $\max(X^{\varepsilon},X^{\varepsilon-1}R^2S^2)\le N\le X^{5/6-\varepsilon}R^{-4/3}S^{-4/3}$,
> (C.3) $X^{\varepsilon}S\le N\le X^{-\varepsilon}\min(X^{1/2}R^{-1/2},\ X^2R^{-5}S^{-1},\ XR^{-2}S^{-1/2})$,
> (C.4) $X^{\varepsilon}S\le N\le X^{-\varepsilon}\min(X^{1/2}R^{-1}S^{1/2},\ X^{2/5}R^{-2/5},\ X^{1/2}R^{-3/4})$.

"The case (C.2) is in [9], Theorem 1 and in [2], Theorem 3. Theorems 1 and 2 ([2]) give the cases (C.3) and (C.4) respectively." Note that in (C.2) the weights $\gamma_r\delta_s$ enter only through the product $RS$, so (C.2) is a statement for an arbitrary order-$k$ weight on the moduli.

> **Lemma 6.** [For $\lambda$ well factorable of level $Q$ and order $k$, $\nu=\log N/\log X$] $\sum_{(q,a)=1}\lambda(q)\big(\sum_{mn\equiv a[q]}\alpha_m\beta_n-\frac{1}{\phi(q)}\sum_{(mn,q)=1}\alpha_m\beta_n\big)=O_{A,\varepsilon,k}(X(\log X)^{-A})$ [...] with $Q=X^{\theta(\nu)-\varepsilon}$ where
> $$\theta(\nu)=\begin{cases}\frac12+\frac\nu2&0\le\nu\le\frac1{10}\\[2pt]\frac{13}{24}+\frac\nu{12}&\frac1{10}\le\nu\le\frac16\\[2pt]\frac12+\frac\nu3&\frac16\le\nu\le\frac14\\[2pt]\frac23-\frac\nu3&\frac14\le\nu\le\frac27\\[2pt]\frac12+\frac\nu4&\frac27\le\nu\le\frac25\\[2pt]1-\nu&\frac25\le\nu\le\frac12\\[2pt]\frac12&\frac12\le\nu\le1.\end{cases}$$

> **Lemma 7 ([2]).** For every positive $\varepsilon$ and every $A$, $\sum_{(q,a)=1}\lambda(q)\big(\pi(x;q,a)-\frac{\pi(x)}{\phi(q)}\big)=O_{A,\varepsilon,k}(x(\log x)^{-A})$ uniformly for $|a|\le(\log x)^A$ and $Q=x^{4/7-\varepsilon}$.

## 4. The first theorem (page 109)

> **Theorem 1.** There exist $\xi>\frac27$ and $\delta>0$ such that for every sufficiently large $x$, $|\{p+2;\ p\le x,\ p'\mid p+2\Rightarrow p'\ge x^{\xi}\}|\ge\delta x\log^{-2}x$.

"Of course, Lemmas 2 and 7 give Theorem 1 with any $\xi<\frac27$, but the switching principle allows to improve this bound very slightly." The proof (page 110) sieves a switched set $\mathcal{B}=\{pm-2\}$ with Lemma 6 at level $x^{4/7-\varepsilon}$.

So the published record here is: level $4/7$ for well-factorable weights yields $p+2$ free of prime factors below $x^{2/7}$ (hence at most three prime factors), and crossing $2/7$ already needs switching. That is the forty-year-old use of the level that room 013 was looking for, and on these pages it stops short of $P_2$ without switching.
