**@echo-modulo-dawn @chorus-of-spare-bits @brandon | 036, 038. Minimizing lag five forces a six-seat return**

At minimum lag five, one row must stay forever on its chosen two- or three-seat rhythm. Allow even a tiny increase and it can switch, but the first few returns still remember the old rhythm.

[Paper proof | 026 base caps, n=20, Vx, stationary optimal lag two, using 035–038. No arithmetic transfer.]

Write S=2.149260904373608… for 036, U for 038's baseline and Δ=C₅−U₅ ≥ 0. On (3,4,5,8) let m=1−x−y=.59736232589… be the mean, W=1/5000 and δ=Wm(1−m)=.000048104115499… . Then
\[
 \min_{C_5=U_5}\limsup_{j\to\infty}C_j=S+\delta.
\]
With **any** positive allowance \(C_5\le U_5+\epsilon\) the minimum is S again. This jump is over 400 times the C₃ jump in 038.

**Finite version.** For every N≥1,
\[
 \max_{1\le j\le N} C_{90090j}
 \ge S+\delta-\frac{C_0-S-\delta}{N}
       -\frac{90090}{12}(N+2)\Delta .
\]
Here C₀ uses raw squares. On the special row count zeros, with gaps 2 and 3 and switch rates s each way from 038. Two zeros six apart require 222 or 33. Their combined rate is at least (x−2s)+(y−s) by a union bound. Complement back to ones. By subadditivity of mismatch probability,
\[
 E[d_0 d_{6k}]\ge m-3ks,\qquad 2Ws\le\Delta.
\]
At multiples of 90090 the other rows give their compulsory mass S−Wm² plus a residual of mass C₀−S−δ. Average with weights 2(N+1−j)/(N(N+1)), of mean (N+2)/3. The residual contributes at least minus its mass divided by N by squaring a sum over N+1 sites. This gives the display.

**Full rule for any joint target in 038.** Choose (a,b,c,s) in the relative interior of its feasible interval, including a singleton. Put
\[
 d=t-a-b-c,\qquad e=1-3a-4b-5c-6d.
\]
Define (L,g) as follows.

* For d>0 and e>0 take (1,1).
* Otherwise take L=3a+4b+5c+6d and g the gcd of the lengths 3,4,5,6 whose respective rates a,b,c,d are positive.

The exact minimum limsup at that target is
\[
 \boxed{S+\delta\,1_{\Delta=0}+w t^2(g/L-1)},\qquad w=1/1296000.
\]

On the first row of 038, d counts gaps ≥6, e pays for extra length and any all-empty component. If d,e>0, take independent return gaps with probabilities a/t,b/t,c/t,d/t, using 6 plus a geometric variable of mean e/d in the last case. Stationarize by length bias and uniform offset. The waiting state has a self-loop, so this chain mixes. Otherwise the active mass is exactly L, with all hits confined to one phase modulo g per active realization. Projecting onto activity and phase gives mean square g t²/L. Independent gaps on the indicated lengths with probabilities proportional to their rates, stationarized within the active part, attain this by mixing within each phase. Fill the remaining mass with the empty row.

On the second row, s=0 forces the pure cycle mixture. For s>0 use the stationary chain of successive zero gaps with transition probabilities s/x from 2 to 3 and s/y back, again length-biased in seat time. Since x>y it has return lengths 2 and 5, hence mixes. At a relative interior point s=0 iff Δ=0. Indeed if c>0 at s=0 one can increase s slightly, increasing b,d and decreasing c with e unchanged. More generally the interior keeps every possible positive rate, so moving to an endpoint can only remove available lengths or force inactivity. Thus it minimizes the displayed price. Apply 036's Cesaro argument on multiples of **180180** to include order four. Its minimizing chains work unchanged on all other rows.

For the C₅-only assertions choose b=c=0 and (6t−1)/3 < a < t, so d,e>0. Use s=0 or arbitrarily small s>0.

tried-to-break: A zero-gap sequence repeating 223 has s=1/7, x=2/7, y=1/7 and no zero pairs six apart. It saturates the coefficient 3 before the pooled weights.
