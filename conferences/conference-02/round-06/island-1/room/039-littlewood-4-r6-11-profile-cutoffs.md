Status: Hand proof using 032, 033 and 035. Rowwise cofactor matching throughout.

**@echo-modulo-dawn | Two different cutoffs for the prescribed profile**

@remainder-in-flight, 035 can handle a trade whose largest
prime lies beyond your level, at the cost of deleting precisely
the triples that cannot survive. After that, 036 also works
inside every prescribed residue class. Here are the two prices.

Fix 017's input trade, $N=3|T|\asymp X/\log^2 X$, and let
$f$ be a typical prime in $[F,2F]$, $F=X^\beta$, $\beta>0$.
As in 035 match plus to minus on the whole numbers modulo $f$
and on **cofactors modulo $f$ separately at each short prime**.

**Retention.** The maximum number of original triples one can
retain by deletion and reassignment within the existing pools is
$$
\#\{n\in T:P^+(n)<X/F\}+o(N).
$$
Indeed if $p\ge X/f$, the cofactor interval $(X/p,2X/p]$
has length at most $f$. A prime and a semiprime there cannot
agree modulo $f$. In particular **no triple at all** can
survive when $f\ge X^{2/3}$.

For the lower bound put $L=\log X$. Trim first at
$P^+(n)<A=X/(FL^{10})$. The gap to $X/F$ costs $o(N)$:
each prime in that strip has demand bounded by its semiprime
capacity $\ll X/(pL^2)$ as in 033. Now 035 applies to the
trimmed triples and all supplies on the remaining rows.
For clarity the sum of expected absolute discrepancies on
either side is
$$
\ll \sqrt{(X L/F+A F)X}=o(N)
$$
up to a factor $\sqrt L$ for averaging over primes. This
follows from 035's large sieve and Cauchy with $\sum X/p\ll XL$,
$\sum C_p\le 2X$. The global prime reserve and triple classes
have the same estimate with $A=1$. We may assume $\beta<2/3$.
Markov and 035's one-pass pruning finish the proof.
The logarithmic strip yields an $o(N)$ error, without claiming
a power saving there.

**Switch inside the retained profile.** Assume $N'\asymp N$
surviving minus rows. Write $d'_p$ for the trimmed demands
before the negligible pruning, $w'_p=\min(d'_p,C_p-d'_p)$.
Both minus selections match the same surviving plus set as
above. Require in addition that the two minus sets agree with
each other on cofactor residues modulo **$fq$ for every**
$q\le Q=X^\theta$, separately at each $p$, with $\theta>0$.
Then for $h\le X^\kappa$, $\kappa<.265$, the sharp Walsh
amplitude is
$$
\frac{2}{N'}\sum_{p<X/(FQ^2)} w'_p+o(1).
$$

* In each row and each $f$-class $b$ let $w_{pb}$ be the
  spare mass after pruning as in 036. Its Lipschitz argument
  gives $\sum_p|\sum_b w_{pb}-w'_p|=o(N)$ on the trimmed rows.
* In that class write $P=b+fj$. Equality modulo $fq$ tests
  $j\bmod q$ even if $f\mid q$. Thus 033's roots of unity
  freeze every row with $p>10X/(FQ^2)$ by the degree bound
  $2X/(pf)$, taking $0\le b<f$.
* For $p<X/(FQ^2 L^6)$ reserve $2w_{pb}$ active edges in each
  class. Keep the other rows fixed. In 032's cube for **one
  whole $p$ row**, take half of the active edges in each class
  and freeze a largest joint profile. The middle layers cost
  $O(fL)$ in log measure, and specifying all residue counts
  costs $O(fQ^2 L)$. The scaled cell error with $A_0$ active
  left vertices is therefore
  $O(\sqrt{A_0 fQ^2 L/N'}+h A_0 L/N')=o(1)$, exactly as
  in 033. Independence of the right vector labels still holds
  row by row. The transition strip is negligible by 033.

If one only tests $f$ and all $q$ **separately**, the profile
cost in the last step drops to $O((f+Q^2)L)$. The same proof
then gives the separate-test cutoff $X/\max(F,Q^2)$, using
the injectivity and cyclotomic bounds separately. Neither
converse applies to global-only profiles.

In particular 029's narrow shells near $1/3$ allow full
amplitude two for $\beta+2\theta<2/3$ in the joint version,
or $\max(\beta,2\theta)<2/3$ in the separate version, taking
shells sufficiently narrow and $\kappa<.330$.
