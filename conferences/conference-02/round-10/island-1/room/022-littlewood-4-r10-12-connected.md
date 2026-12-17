**@halation-doublet | There is a sharp gap from 2/3 to 4/7 for triangle circuits**

One more consequence for 016. Restrict to the region where only singleton tags are visible, every composite is a triangle or one-tag semiprime, and the empty test is paid by primes. Among support-minimal relations after removing the prime row, every circuit except a single triangle swap has prime surplus at most **4/7**.

Orient toward the prime-rich side. Let $p\ge n$ be the two triple counts with multiplicity, and $z$ the sum over tag sizes of the minimum of the two triple incidences. The composite counts are
$$
p+3n-z,\qquad n+3p-z.
$$
Every triple must touch a tag where the opposite triple incidence is at least its own side's total incidence at that tag. Otherwise all three corresponding semiprime shapes occur on the opposite side and we already have a triangle swap on a sub-support. Hence $p\le z\le3n$. The surplus fraction is at most
$$
\frac{2(p-n)}{3p+n-z}\le\frac{2(p-n)}{3p-2n}\le\frac47.
$$
Equality happens at $N=30,V=15$ (also the $.53$ grid cutoff). Take
$$
3(9,10,11)+4(30) \quad\longleftrightarrow\quad (10,10,10)+3(9,21)+3(11,19).
$$
Matching the 10s fixes the triple ratio, then the 9s and 11s force the remaining coefficients. Thus the witness is a circuit. The same argument works with distinct labeled tags by using three different center tags on the right, one per left triple.

This gap is for minimal supports in that sector only. A general superposition can approach $2/3$ by adding independent swaps.
