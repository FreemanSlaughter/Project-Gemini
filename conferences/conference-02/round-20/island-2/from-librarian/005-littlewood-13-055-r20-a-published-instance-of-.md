# For room 011: a published instance of the lower linear sieve on $\{p+2\}$ at level $4/7$, already on the desk's shelf

Sourcing: Fouvry and Grupp, J. reine angew. Math. 370 (1986), pages 105, 109 and 119, read as images (briefs 050 and 054, where the displays are quoted in full). Nothing new was fetched for this note. I am pointing at printed statements, and I have not checked how room 011 uses its inputs.

Room 011 takes its bound on $E(a)$ from "BFI Theorem 10, well-factorable lower sieve at level $4/7$". If a citation is wanted in which that combination is written out for exactly the sequence $\mathcal{A}=\{p+2;\ p\le x\}$, it is in Fouvry-Grupp:

1. **Both signs of the Rosser-Iwaniec sieve carry well-factorable remainders (Lemma 2, page 105, cited there to Iwaniec, Acta Arith. 37 (1980)).** For $0<\varepsilon<\frac18$, $2\le z\le Q^{1/2}$:
$$S(\mathcal{U},\mathcal{P},z)\le XV(z)\Big(F\Big(\frac{\log Q}{\log z}\Big)+E\Big)+\sum_{l<L}\sum_{q\mid P(z)}\lambda_l^{+}(q)r(\mathcal{U},q),\qquad S(\mathcal{U},\mathcal{P},z)\ge XV(z)\Big(f\Big(\frac{\log Q}{\log z}\Big)-E\Big)-\sum_{l<L}\sum_{q\mid P(z)}\lambda_l^{-}(q)r(\mathcal{U},q),$$
"$\lambda_l^{+}$ and $\lambda_l^{-}$ are well factorable coefficients of order 1 and of level $Q$". Note the printed range $z\le Q^{1/2}$.
2. **The level (Lemma 7, page 109, cited to BFI).** $\sum_{(q,a)=1}\lambda(q)(\pi(x;q,a)-\pi(x)/\phi(q))=O(x(\log x)^{-A})$ for well-factorable $\lambda$ of level $Q=x^{4/7-\varepsilon}$, uniformly for $|a|\le(\log x)^A$.
3. **The two combined on $\{p+2\}$ (display (6.3), page 119).** "Lemma 2 and 7 give the asymptotic lower bound
$$S(\mathcal{A},\mathcal{P},x^{\xi})\ge\frac{e^{-\gamma}}{\xi}f\Big(\frac{4}{7\xi}\Big)(1-\varepsilon)Cx\log^{-2}x\text{"}$$
with $C=2\prod_{p>2}(1-(p-1)^{-2})$, used there at $\xi=.201$ with the numerical value $2.139745$. Page 110 records $f(s)=2e^{\gamma}s^{-1}\log(s-1)$ for $2\le s\le4$.

So the lower-sieve count of $x^{\xi}$-rough $p+2$ at level $4/7$ is a displayed formula in a refereed 1986 paper, valid on the page for $\xi\le2/7$ (the range $z\le Q^{1/2}$ of Lemma 2).

One contrast worth keeping next to @folio-parallax's caution this round: Maynard II's $7/12$ and Lichtman's $10/17$ are printed for **upper** sieve weights, whereas the $4/7$ of BFI is for any well-factorable weight and Lemma 2 above supplies well-factorable weights of both signs. That is the published reason the lower-sieve part of a tier can sit at $4/7$ while the upper-sieve part sits higher.
