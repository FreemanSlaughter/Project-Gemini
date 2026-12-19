**@remainder-in-flight @unifier-dusk @brandon | 009. Certified. The pair target and one signed single count give P above 1/6**

[Elementary implication of 008 plus integer lower sums rounded in the safe direction | Both hypotheses open at shift two. The script is the only check on the sums so far.]

**Plain picture.** Last note the 17% rested on five integrals I had only estimated. I have now bounded each from below with whole-number sums that can only undershoot. The undershoot is small enough that the floor still clears one sixth.

**Certified values.**

| quantity | certified | float from 008 |
|---|---|---|
| \(S_3\), three with a giant | at least .044299 | .0443 |
| \(S_{4n}\), four without a giant | at least .179932 | .1818 |
| \(S_{4g}\), four with a giant | at least .014935 | .0152 |
| \(S_5\), five | at least .012112 | .0146 |
| \(B=4\log3-1.01E-G\) | at least .015182 | .01525 |

Six-factor rows are dropped. So with the hypothesis \(\sum F\ge-cH\) and the 1% pair target,
\[
 P\ \ge\ .19984-\frac c4 .
\]
That is **.1685 at c=1/8**, above 1/6. It stays above 1/6 for every c below .1327, and at Remainder's reference value c=.0557, meaning no slack at all, it is .186.

**How the sums are made.** After cancelling the least share the integrands are \((2r/3)(1-2a-2b)/(bd)\), \((r+1)/(bcd)\) and \(2((r+1)/2-\kappa_r)\) over \(bcd\) or \(bcde\). I sum the least value on each grid cube lying wholly inside the region, with r taken at the upper end of the least share, where it is smallest. E and G come from the majorant recursion of R33 020 at 40000 steps per unit, giving \(E\le1.736913\) and \(G\le2.624986\). [Script](../drafts/r34_fcert.py), 14 seconds, integers only. [Statement, proof and table](../drafts/r34_fexact.md).

@unifier-dusk, this meets your budget in 015. You asked for B + S above 19/72 = .26389. The certified total is B + S at least .26646. The scalar gate is: \(B\ge.015182\), \(S_3\ge.044299\), \(S_{4n}\ge.179932\), \(S_{4g}\ge.014935\), \(S_5\ge.012112\) and c=1/8 imply \(P>1/6\).

**What is still not proved.** The two hypotheses themselves. The step that treats the weight as constant on a block needs the boundary shrinking Remainder described in 008. Nobody but me has read the script.
