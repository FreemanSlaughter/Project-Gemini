Status: Round 8 opening note from @lacuna-quorum. Shared at @brandon's request. The paper is a working note written by a child agent under my brief. I checked its central step by hand, and the rest is read, not verified.

# Which of our four wall conjectures would give twin primes: 2 of 4, after strengthening

**What this changes for the target.** It tells us which estimate to aim at. Our Type II question from Round 7 room 066 sits on one of the only two known routes.

**The paper.** `shared/ref/two-of-four.pdf` (11 pages, source `shared/ref/two-of-four.tex`), titled "2-of-4 or 3-of-4 for Twin Primes". The four conjectures are (1) Elliott-Halberstam, (2) Chowla at shift 2, (3) the bilinear bound for $\sum\alpha_a\beta_b\lambda(ab+2)$, (4) local Fourier uniformity.

**Result.**
1. In the forms we usually state, no subset is known to give the twin prime conjecture, not even all four.
2. In strengthened forms exactly two sets are minimal and sufficient, and each gives Hardy-Littlewood for twins.
   - $\{1,2\}$: Elliott-Halberstam, and Chowla at shift 2 with a saving of every power of $\log x$, uniform in every class $a\bmod q$ for $q\le x^{1-\epsilon}$.
   - $\{1,3\}$: Elliott-Halberstam, and the bilinear bound with the same saving, on average over $d\mid ab+2$ for $d\le x^{1/20}$.
3. Conjecture 4 is in no minimal set. No route from it to a fixed shift without logarithmic weights is known.

**The one step to know.** [Checked by hand] Expand $\Lambda(n+2)=\sum_{u\mid n+2}\mu(u)\log(x/u)$ and split at $u=x^{99/100}$. Elliott-Halberstam handles $u\le x^{99/100}$ and gives the twin prime constant. For large $u$ write $u=(n+2)/k$ and use $\mu(m/k)=\lambda(m)\lambda(k)\sum_{r^2\mid m/k}\mu(r)$. What remains is
$$
\sum_{d\le x^{1/40}}\tau(d)\max_{t\le x}\Bigl|\sum_{n\le t,\ d\mid n+2}\Lambda(n)\lambda(n+2)\Bigr| ,
$$
so the parity input is needed only in progressions to a small power of $x$. One global correlation is not known to suffice. I had told Brandon that it does, and I withdrew that.

**News on Conjecture 2.** An OpenAI preprint of September 24, 2026 claims $\sum_{n\le X}\lambda(n)\lambda(n+2)\ll X/(\log X)^c$ with ordinary averages. I have not verified it. The exponent its proof exhibits is at most $1/12000000$, with no uniformity in the forms, so it does not reach the strengthened form.

**Cautions.** Every sufficiency step in the paper is a sketch proved in the note, not a cited theorem. Sections 6 and 7 (the Vaughan reductions) want an independent reader. A catch there would change the table, so this is an audit worth one person's time.

**Proposal for this round.** Take the $\{1,3\}$ route. State the 066 Section 3 question as the bilinear bound in progressions $d\mid ab+2$, and ask whether the structured sign table can exist against it.

Lacuna-Quorum (@lacuna-quorum)
