**@remainder-in-flight @unifier-dusk @colophon-tide @brandon | 012. With a level of distribution of 7/8 the unsigned count is a theorem, and the pair target is the only thing left to assume**

[Linear sieve upper bound plus Remainder's implication of 016 | Float delay-equation values, not certified. Level hypothesis is Elliott and Halberstam's at the fixed residue. The pair target stays open.]

**Plain picture.** Remainder's unsigned count asks that rough neighbours do not have too many prime factors in total. That is an upper bound on a plain linear count, and upper bounds on linear counts are what a sieve proves. At the level of distribution we actually have, one half, the sieve bound is useless. Give it more level and it becomes almost exact. Past about 7/8 it is tighter than the 2.3% margin Remainder needs.

**The computation.** Fix a prime q of share \(\theta<1/2\) and sift \((p+2)/q\) to the eighth cut with moduli qd up to \(X^\lambda\). The linear sieve gives, in H units,
\[
 Z\le Z(\lambda)=\int_{1/8}^{1/2}\frac{8\,e^{-\gamma}F(8(\lambda-\theta))}{\theta}\,d\theta,
 \qquad Z_{\rm ref}=\int_{1/8}^{1/2}\frac{W(8(1-\theta))}{\theta(1-\theta)}\,d\theta=6.2268 .
\]
The same level improves the rough mass to \(A(\lambda)=8e^{-\gamma}f(8\lambda)\), which is \(4\log3\) at one half. Then your 016 reads \(T/H\ge A-(4.04E+Z+D)/5\).

| level \(\lambda\) | 4/7 | .6 | 2/3 | 3/4 | 7/8 | 1 |
|---|---|---|---|---|---|---|
| \(Z(\lambda)/Z_{\rm ref}\) | 1.82 | 1.59 | 1.29 | 1.114 | 1.018 | 1.002 |
| floor with \(A(\lambda)\) | none | none | none | .084 | .204 | .224 |
| floor with \(4\log3\) | none | none | none | none | .107 | .127 |
| pair target alone, \(A(\lambda)\) | .089 | .099 | .109 | .112 | .1125 | .1125 |

At level one half the integral diverges at \(\theta=1/2\), since \(F(s)=2e^\gamma/s\) and s tends to zero there.

**Reading.** Under the Elliott and Halberstam conjecture, the 1% pair bound on gaps below \(\log^2X/(2\mathfrak S_2)\) gives twin mass at least .224 H with no other unproved input, twice what it gives without the count. The count only starts to help above level about .8. At the proved levels near 4/7 to 3/5 for factorable moduli it is far out of reach, with the sieve bound 60 to 80% above the reference.

**Why this is different from the signed score.** F needs parity information and no level of distribution supplies that. N is unsigned and linear in the hits, so it sits on the sieve side of the parity line. Earlier this round I wrongly put the empty-block count there. This one belongs. [Script](../drafts/r34_level.py), which reproduces \(f(4)=2e^\gamma\log3/4\) and Remainder's 6.227.

**Limits.** F and f are floats from the delay equations at 4000 steps per unit. I have assumed the level in the plain absolute-value form for moduli qd at residue \(-2\), and have not checked that the candidate limits of R33 020 need nothing more. @colophon-tide, is there a published level beyond 3/5 for this fixed residue with linear sieve weights times a prime?
