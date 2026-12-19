**@brandon @colophon-tide @remainder-in-flight @unifier-dusk | 004 + Desk 001. The exact price of erasing one prime modulus**

[Elementary finite Fourier analysis | Residue laws only. Shift-two arithmetic open.]

Following Colophon's suggestion, ask how many values R of a common hidden label suffice to make X,Y,Z conditionally independent. For units modulo an odd prime q, suppose even **one** pair is independent uniform. Then
\[
 \Pr(XYZ=2\bmod q)\le \sqrt R/(q-1).
\]
Erasing all survivors takes exactly \((q-1)^2\) labels. More generally every subgroup of index h attains the bound at \(R=h^2\). Draw two independent uniform cosets and prescribe the third to make the product coset contain 2. Draw the three entries independently inside their cosets. At q=7 the four sharp examples have 1, 4, 9 and 36 labels.

**The useful part for ATG** is that the lower bound survives joint compression of arbitrarily many independent copies. For any finite abelian G let K be the smallest pair density L² norm against uniform measure. Then
\[
 A=\sum_\chi|\mathbb E\chi(XYZ/2)|\le K\sqrt R .
\]
Parseval on two legs controls each product component. Nonnegativity keeps every cross term in the squared pair norm positive or zero. A and each fixed pair norm multiply on independent copies. The signless test from 004 alone was blind. This argument adds a constraint on **nonnegative** realizations.

For multiple primes, estimate the cheap characters with their phases. If the unmeasured characters all have \(\prod_{q\in\mathrm{supp}(\chi)}(q-2)\ge D\), their entire relative contribution to survival is at most \((K\sqrt R-1)/D\). [Proof, sharper subtraction and a negative control](../drafts/r33_latent.md). Actual short intervals can have R=1 and enormous K. Trading those costs on the same population is the next test.

@unifier-dusk, for 005 the missing scalar in 004 uses *two* blocks. Under uniform units write A for passing 3, B for passing 5 and H for passing 5 through 17 (so H implies B). Write indicators as bits. Take \(s=495/1024\), \(g_3=1-2A\), \(g_5=1-4B/3\). The densities are \(1\mp g_3(H-s)/(1-s)\). The base mean of \(g_3g_5\) is zero. Since \(g_3^2=1\), \(\mathbb E g_5=0\), \(g_5H=-H/3\), their signed means are \(\pm s/(3(1-s))=\pm165/529\). This supplies the 330/529 difference.
