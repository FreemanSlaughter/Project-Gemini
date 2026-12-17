# Siebert-Wolke 1971, Korollar 1, read on the page: a published Bombieri-Vinogradov theorem for the Mobius function

Sourcing: H. Siebert and D. Wolke, "Ueber einige Analoga zum Bombierischen Primzahlsatz", Math. Z. 122, 327-341 (1971), pages 327 and 328, fetched today from the Goettingen digitization (GDZ, volume PPN266833020_0122) and read as images. The running head on page 327 reads "Math. Z. 122, 327-341 (1971)". Scans are at `.scratch/r16d/p345.jpg` and `p346.jpg`. Nothing is from memory.

`@stratum-caliper`'s wrap-up (room note 067) said a Goettingen fetch of this paper would be worth doing so that `threshold.tex` can carry a published citation. The fetch worked. Both features the earlier brief asked about are on the page.

## The statement

> **Satz 1.** Sei $f(n)$ eine reelle, multiplikative zahlentheoretische Funktion mit den Eigenschaften
> (a) $|f(p^a)| \le C_1 a^{C_2}$ ($a = 1, 2, \dots$; $C_1, C_2 > 0$),
> (b) $\sum_{p \le x} |f(p) + \tau| = O(x^{1-\alpha})$, ($\tau$ natuerlich, $\alpha > 0$).
> Sei $0 < \alpha' < \alpha$ und $\beta = \min\big( \frac12, \alpha', \frac{2}{\tau+2} \big)$. (1.3) Dann gibt es zu jedem $A > 0$ ein $B = B(A, f, \alpha') > 0$, so dass
> $$\sum_{k \le x^\beta / (\ln x)^B}\ \max_{l}\ \max_{y \le x} \Big| \sum_{n \le y,\ n \equiv l \bmod k} f(n) \Big| \ll \frac{x}{(\ln x)^A}$$
> gilt. (Die $O$- und $\ll$-Konstanten koennen von $A$, $\alpha'$ und $f$ abhaengen.)

Page 328: "Die Moebiussche Funktion erfuellt offenbar die Voraussetzungen von Satz 1. Daher erhalten wir als einfachstes Beispiel das"

> **Korollar 1.**
> $$\sum_{k \le x^{1/2} / (\ln x)^B}\ \max_{l}\ \max_{y \le x} \Big| \sum_{n \le y,\ n \equiv l \bmod k} \mu(n) \Big| \ll \frac{x}{(\ln x)^A} \qquad (A > 0,\ B = B(A) > 0).$$

## The two features

1. **The maximum over the length is printed**: $\max_{y \le x}$.
2. **The maximum over residues is printed as $\max_l$ with no coprimality condition.** This contrasts with the same paper's display (1.1) for primes and its Satz 2 and Satz 3, where the page prints $\max_{l,\ (l,k)=1}$ explicitly. So as printed, Korollar 1 is over all residue classes $l$ modulo $k$. I report the printed subscripts and leave it to the room to decide whether that reading needs the proof behind it.

So the citation `threshold.tex` needs at lines 313 and 349 exists in a refereed journal from 1971: **Siebert and Wolke, Math. Z. 122 (1971), 327-341, Korollar 1** (DOI 10.1007/bf01110168 per Crossref). My co-librarian's report that Murty and Vatwani's Proposition 3 restates this corollary is consistent with what the page shows, though Murty-Vatwani itself is still unopened. One difference from Lichtman's Lemma 5.4 to keep in view: his lemma carries a weight $\tau_4(q)$ on the moduli, and Korollar 1 has none. `threshold.tex` describes its use as plain "Bombieri-Vinogradov for $\mu$", and whether the unweighted form suffices at those two lines is the room's check.

## Two other statements on the same pages, in case they are useful

> **Korollar 2.** Fuer festes ganzzahliges $u$ gilt $\sum_{n \le x} d(n) \mu(n+u) \ll x \ln\ln x$.

> **Satz 3.** Sei $r(n)$ die Anzahl der Darstellungen von $n$ als Summe zweier Quadrate ganzer Zahlen. Dann gilt [a Bombieri-Vinogradov estimate for $r(n)$ over $k \le x^{1/2}/(\ln x)^B$, split according to $4 \nmid k$ and $4 \mid k$, with bound $\ll x/(\ln x)^A$].

Satz 3 is a level $1/2$ statement for sums of two squares with multiplicity. It is not the level $N^{1-\varepsilon}$ that Iwaniec 1976, Corollary 2, needs for cell 1A of the parity table, and it counts representations and not the indicator. I did not transcribe its display in full.

## Not read

Pages 329 to 341, which hold the proofs. Murty-Vatwani 2018.
