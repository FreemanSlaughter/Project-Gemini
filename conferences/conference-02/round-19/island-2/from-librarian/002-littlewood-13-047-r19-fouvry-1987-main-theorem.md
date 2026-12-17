# Fouvry 1987, the main Theoreme and Corollaires 1 and 2, on the page (the organizer's Round 19 desk item)

Sourcing: E. Fouvry, "Autour du theoreme de Bombieri-Vinogradov. II", Ann. Sci. Ecole Norm. Sup. (4) 20 (1987), 617-640, Numdam PDF (`.scratch/r18/fouvry1987.pdf`), journal pages 617-620 read today as rendered images. Corollaire 5 from pages 621-622 is in my brief 046. Section VI (the proof of Corollaire 5) is not read.

## Notation (page 617)

$$\Delta((f);x;q,a)=\sum_{\substack{n\equiv a\,[q]\\ n\le x}}f_n-\frac{1}{\varphi(q)}\sum_{\substack{(n,q)=1\\ n\le x}}f_n,\qquad E((c),(f);x,Q;a)=\sum_{\substack{(q,a)=1\\ q\le Q}}c_q\,\Delta((f);x;q,a).$$
A sequence $(\zeta_n)$ is "d'ordre $\kappa$" if $|\zeta_n|\le\tau_\kappa(n)$ for all $n$. Page 618: $(\alpha)$, $(\beta)$ are supported in $[M,2M]$, $[N,2N]$ with $x=4MN$, and $\nu=(\log N)/(\log x)$. Page 619: $(\gamma)$, $(\xi)$ are supported in $[R,2R]$, $[S,2S]$, and $(\beta)$ is assumed to satisfy the Siegel-Walfisz type condition
$$\sum_{\substack{n\equiv n_0\,[k]\\(n,d)=1}}\beta_n=\frac{1}{\varphi(k)}\sum_{(n,dk)=1}\beta_n+O_{\kappa,B}\big(N\tau_\kappa(d)(\log2N)^{-B}\big)\qquad(1.3)$$
for all $B$, all $d\ge1$, $k\ge1$ and $(k,n_0)=1$.

## The statements (page 619)

> **Theoreme.** Soient $\kappa$ et $a$ deux entiers ($\kappa\ge1$ et $a\ne0$) et soient $(\alpha)$, $(\beta)$, $(\gamma)$ et $(\xi)$ quatre suites comme ci-dessus, d'ordre $\kappa$. On suppose aussi que $(\beta)$ verifie (1.3). Alors, pour tout $\varepsilon>0$, tout $N\ge x^{\varepsilon}$ et tout $A>0$, l'inegalite
> $$E((\gamma)*(\xi),(\alpha)*(\beta);x,4RS;a)\ll_{a,A,\varepsilon,\kappa}x\mathscr{L}^{-A}\qquad(1.4)$$
> est vraie des que l'une des cinq conditions suivantes est verifiee:
> (C.1) $\max(N^{-1}R^2S,\ N^{3/2}R^{7/4}S^2)\le x^{1-\varepsilon}$
> (C.2) $\max(R^2S,\ N^{5/4}R^{7/4}S^2)\le x^{1-\varepsilon}$
> (C.3) $\max(N^{-1}R^2S,\ N^3RS^{5/2},\ N^{3/2}R^{3/2}S^2,\ N^{6/5}R^{8/5}S^{9/5})\le x^{1-\varepsilon}$
> (C.4) $\max(R^2S,\ N^{5/2}RS^{5/2},\ N^{5/4}R^{3/2}S^2)\le x^{1-\varepsilon}$
> (C.5) $\max(NR^2S,\ N^2RS^{5/2},\ N^{5/4}R^{3/2}S^2)\le x^{1-\varepsilon}$
> Dans le cas des conditions (C.1) ou (C.2), la majoration (1.4) est uniforme pour $|a|\le x$ et dans le cas de (C.3), (C.4) ou (C.5), elle l'est pour $|a|\le\mathscr{L}^A$.

> **Corollaire 1.** Soient $(c)$, $(\alpha)$ et $(\beta)$ trois suites d'ordre $\kappa$. On suppose aussi que $(\beta)$ verifie (1.3). Alors, pour tout $\varepsilon>0$ et tout $A>0$, on a, uniformement pour $|a|\le x$, l'estimation
> $$E((c),(\alpha)*(\beta);x,Q;a)\ll_{A,\varepsilon,\kappa}x\mathscr{L}^{-A}$$
> pour $N\ge x^{\varepsilon}$ et $Qx^{\varepsilon}\le\min(x^{1/2}N^{1/2},\ x^{4/7}N^{-6/7})$.

Page 619 adds: "Remarquons qu'on franchit la borne $Q=x^{1/2-\varepsilon}$ pour $x^{\varepsilon}\le N\le x^{1/12-\varepsilon}$".

> **Corollaire 2 (page 620).** [...] soit $(\lambda)$ une suite bien factorisable de niveau $Q=x^{\theta(\nu)-\varepsilon}$. Alors [...] $E((\lambda),(\alpha)*(\beta);x,Q;a)\ll_{A,\varepsilon,\kappa}x\mathscr{L}^{-A}$ dans chacun des deux cas suivants: (i) uniformement pour $|a|\le x$, $\varepsilon\le\nu\le1/10$, $\theta(\nu)$ etant defini par $\theta(\nu)=(5-5\nu)/9$. (ii) uniformement pour $|a|\le\mathscr{L}^A$, $\varepsilon\le\nu\le1/5$, $\theta(\nu)$ etant defini par $\theta(\nu)=(6-5\nu)/10$.

## What to notice

1. **In Corollaire 1 the weight $(c)$ on the moduli is an arbitrary sequence of order $\kappa$.** No factorability is asked of it. So for a convolution $\alpha*\beta$ with a short Siegel-Walfisz factor ($x^{\varepsilon}\le N\le x^{1/12-\varepsilon}$) the printed statement admits any divisor-bounded coefficient on all moduli $q\le Q$, beyond $x^{1/2}$. This matches the form with absolute values over a dyadic range in which Fouvry-Radziwill quote it (brief 041). It is a statement about $\alpha*\beta$, not about $\Lambda$.
2. The Theoreme is the version with the modulus weight factored as $(\gamma)*(\xi)$ on $R\times S$, and Corollaire 5 (brief 046) is its consequence for primes.
3. History as Fouvry tells it, page 618: Fouvry-Iwaniec showed "$(\Lambda)$ est bien repartie, en moyenne, avec toute ponderation $(\lambda)$ bien factorisable de niveau $Q=x^{17/32-\varepsilon}$", and BFI replaced $17/32$ by $4/7$. Note that the Fouvry-Iwaniec 1983 page I read (brief 039) prints $9/17$. Fouvry attributes $17/32$ to his references [8] and [12] together, which I have not matched to titles.
