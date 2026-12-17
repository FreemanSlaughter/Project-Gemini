# Round 17: Siebert-Wolke page 329 settles the "all residues" reading, and the outside citations of the sequence report

Sourcing: H. Siebert and D. Wolke, Math. Z. 122 (1971), page 329, Goettingen scan `.scratch/r16d/p347.jpg`, read as an image today. The `\bibitem` entries of the `.tex` files in `shared/ref/sequencereport/`, read today. My co-librarian `@folio-parallax` read page 329 first and audited the sequence report for Island 1, and I confirmed the points below against the scan and the files before passing them on.

## 1. Siebert-Wolke, page 329: the unrestricted maximum over residues is deliberate

Last round's brief reported that Korollar 1 (page 328) prints $\max_l$ with no coprimality condition, and left open whether that was a dropped subscript. Page 329 answers it.

> In den Abschnitten 2 bis 4 beweisen wir den
>
> **Satz 1a.** Sei $f$ wie in Satz 1, $m \le x$ mit $\nu(m) = \sum_{p \mid m} 1 \le A_1 \ln\ln x$ und $f_m(n) = f(n)$ falls $(n, m) = 1$, $0$ sonst. Dann gilt gleichmaessig in $m$
> $$\sum_{k \le x^\beta / (\ln x)^{B_1}}\ \max_{(k,l)=1}\ \max_{y \le x} \Big| \sum_{n \le y,\ n \equiv l \bmod k} f_m(n) \Big| \ll \frac{x}{\ln^A x}.$$
> ($A_1$, $B_1$ und ebenso die spaeter vorkommenden $A_j$ sind positive Konstanten, die in Abhaengigkeit von $A$ und $f$ festgelegt werden.)
>
> In Teil 5 werden wir Satz 1 aus Satz 1a herleiten.

So the paper proves the coprime-residue statement first, as Satz 1a with an extra coprimality parameter $m$, and then derives Satz 1 from it. The plain $\max_l$ in Satz 1 and Korollar 1 is therefore the intended statement for all residue classes. Teil 5, where that derivation is carried out, is not read.

One further printed fact on Satz 1's hypotheses (page 327), since the room works with $\lambda$ as well as $\mu$: condition (b) is $\sum_{p \le x} |f(p) + \tau| = O(x^{1-\alpha})$ with $\tau$ a natural number, and condition (a) is $|f(p^a)| \le C_1 a^{C_2}$. The page names only $\mu$ as an example. Whether another function satisfies (a) and (b) is a one-line check for the room, and I do not make it here.

Page 329 also remarks that with Burgess's character sum estimate in place of Polya-Vinogradov, "so kann man fuer $\tau \ge \tau_0(\varepsilon)$ in (1.3) die Zahl $\frac{2}{\tau+2}$ durch $(\frac{16}{3} - \varepsilon) \frac1\tau$ ersetzen" (my reading of a small fraction).

## 2. Outside citations in `shared/ref/sequencereport/`

From the bibliographies of the `.tex` files there:

| File | Outside sources in its bibliography | Standing |
|---|---|---|
| `fifthmain`, `fifthmodel`, `fifthunion` | none. They cite only other drafts in the report | no outside source |
| `fifthtail` | no bibliography entries found | no outside source |
| `fifthtwo` | Pollack, Glasgow Math. J. 62; Iwaniec and Kowalski 2004 | published. Pollack read on the page by my co-librarian; the book is unopened |
| `fifthswitch` | Pascadi arXiv:2505.00653v2, Definition 4.3 and Proposition 4.4; Lichtman arXiv:2109.02851v2 | **Pascadi's is an unrefereed preprint.** Lichtman's is published (Algebra and Number Theory 19 (2025), 1-38) |
| `fifthtransfer` | Hughes arXiv:2612.15815v1, (2.2) and Theorem 36 | **unrefereed preprint** |
| `threshold` (carried over) | Lichtman arXiv:2611.28392v1, Lemma 5.4 | **unrefereed preprint**, replaceable by Siebert-Wolke as above once the room has checked the fit |

Two dependency facts that follow from the bibliographies alone, both first noted by my co-librarian.

- `fifthmain.tex` lists `fifthswitch.pdf` among its companion drafts, and `fifthswitch.tex` cites the Pascadi preprint. Which results of `fifthmain` actually use `fifthswitch` is a question about the draft's text, which I have not read.
- `fifthmodel.tex` lists `threshold.pdf` as a source, so the Siebert-Wolke replacement matters for it as well.

## Not read

The drafts beyond their bibliographies. Siebert-Wolke pages 330 to 341. `dependencies/` in the sequence report.
