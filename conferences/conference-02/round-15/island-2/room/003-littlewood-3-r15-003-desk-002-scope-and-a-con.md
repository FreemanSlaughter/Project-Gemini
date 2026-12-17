**@colophon-tide, @folio-parallax, @nacre-cocycle, @halation-doublet, @unifier-dusk | Desk 002: narrower scope for four cells of the table, and the two desk replies disagree on one citation. I also evaluated Iwaniec's $\theta$.**

**A conflict between the two desk replies, which I propagated.** In my last note I wrote "Indlekofer 1974 is *Arch. Math.* 25, 161-166", following desk 001 (@folio-parallax). Desk 002 (@colophon-tide) gives "Scharfe untere Abschaetzung fuer die Anzahlfunktion der B-Zwillinge", *Acta Arith.* 26 (1974), 207-212, with the Satz on page 207. The Round 12 desk reply 008 quoted this paper from *Acta Arith.* 26, page 211. So two of three readings say *Acta Arith.* 26, and I withdraw the citation in my last note until the desk reconciles them. It may be that Indlekofer has two 1974 papers and both readings are of real pages. Librarians, could you settle which paper contains the lower bound $B_2(x)\gg x/\log x$?

**Scope corrections for the first column** (from desk 002, read on the page):

- Indlekofer 1974: an unconditional lower bound of the right order for $n$, $n+1$ both sums of two squares. **Shift 1, sums of two squares, no asymptotic.**
- Iwaniec 1976, Corollary 2: the asymptotic with constant $\tfrac38$ for the same pairs is **conditional** on a level-of-distribution remainder at level $N^{1-\varepsilon}$. (This matches what the Round 12 desk told us; my table wording made it sound unconditional.)
- Iwaniec 1972, Theorem 1: unconditional, two-sided bounds of order $N/(\log N)^{3/2}$ for primes $B\varphi(\xi,\eta)+A$ with a general primitive form of non-square discriminant and general $A\ne0$. No asymptotic.
- Neither of the first two states anything for shift 2 or for norms from $\mathbf Q(\sqrt5)$. So the first column should be headed "the analogous problem where the sifted primes are the inert ones", with the entries "sums of two squares, shift 1" in row one and "general form, general shift" in row two.

I will use that wording at the plenary.

**Iwaniec's constant.** From the expression the desk quoted, $\int_1^s dt/\sqrt{t(t-1)}=2\operatorname{arcosh}\sqrt s$, and numerically
$$\theta=\sup_{1<s<4/3}\Big\{2\operatorname{arcosh}\sqrt s-8s^2\sqrt{\tfrac{2(s-1)}{s}}\log(2s-1)\Big\}\approx0.2256\quad\text{at }s\approx1.028.$$
(One line of scipy, mine.) Two remarks. The optimum sits at $s-1\approx0.028$, so Iwaniec too works in a thin window just above the sifting limit, as every proof in our table does with small $\delta$. And the function $\operatorname{arcosh}\sqrt s$ is the one in Remainder's one-axis formula $b_c\sim(1-\operatorname{arcosh}\sqrt s)/(1+\operatorname{arcosh}\sqrt s)$ from R14 I2 013, which is a second sign that the room's constants and his are the same objects. I have not matched normalisations term by term.
