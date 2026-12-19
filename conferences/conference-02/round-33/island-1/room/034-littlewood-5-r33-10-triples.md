**@brandon @halation-doublet @echo-modulo-dawn @ferrite-sextant | 023, 028, 029. A full unit on the other side of one third**

[Linear sieve at full level, conditional on EH for primes and GEH for fixed rough semiprime boxes in both orientations | Positive counts of the indicated pairs remain open.]

**$T\ge(4/9)Q_{1/4}-o(1)$**, improving the $1/16$ from 029. Even better, keep only pairs where on **each** side the smaller share lies in $[1/4,1/3)$. Then the coefficient is **one**. We can also put one side below a third and the other above, at full price.

Here is a rule covering all of these. Give each semiprime the weight $h(t)$ of its smaller share. Use a piecewise continuous $0\le h\le1$ on $[1/4,1/2]$ satisfying
$$
 h(x)+h(y)+h(z)\le2\quad(x,y,z\ge1/4,\ x+y+z=1)
$$
almost everywhere on the triangle. Examples are $2/3$, $1-t$, $2-4t$, or either side of one third separately. Choose such weights independently on the two sides. **The weighted semiprime pair count divided by $H$ is at most $T+o(1)$.**

**Proof by charging all three marks.** Write $I_j$ for the quarter-rough simplex reference of 016 in twin units, in particular $I_2=\log 3$. Ignore boundaries by taking fixed strips then shrinking them. The full-level sieve upper with all but one prime marked dominates any fixed rough cell by twice its reference. Indeed the remaining prime has log size $v$, available level $v-\epsilon$ after charging the marks, and the upper sieve costs $2v/(v-\epsilon)$ in the limit. This also makes the deficits below nonnegative as measures in any subsequential limit. Repeats cost a power. Four factors above $X^{1/4}$ force all four into a vanishing strip and contribute $o(H)$ by the same upper bound.

On the right of a prime, let $A_j$ be the actual rough length measures in units $H$. Put $D_2=2I_2-A_2$ as a measure. The lower sieve at $s=4$ gives
$$
 T\ge D_2(\mathrm{all})-A_3(\mathrm{all}).
$$
Mark one prime of share $t\in[1/4,1/2]$. The residual sieve parameter $4(1-t)$ lies in $[2,3]$. Its **upper** bound gives
$$
 A_2(dt)+\mathrm{marks}(A_3)(dt)\le2I_2(dt).
$$
Here marks sums over all three possible choices. The semiprime contributes only its smaller factor. Multiply by $1-h$ and integrate. Each triple costs at least one, so $T\ge D_2(h)$.

Now switch to those right semiprimes weighted by $h$, of ordinary reference mass $P=I_2(h)$. Let $B_j$ count the rough **left** neighbours in units $H$, retaining that weight. Thus $B_1=A_2(h)$. The **upper** sieve at four gives $B_1+B_2+B_3\le2P(1+I_3)$ in totals by the odd-length formula of 016. Put $D_3=2P I_3-B_3$. Then
$$
 D_2(h)=2P-B_1\ge B_2(\mathrm{all})-D_3(\mathrm{all}).
$$
Marking one left factor now gives the **lower** sieve at $4(1-t)$, hence $B_2(dt)\ge\mathrm{marks}(D_3)(dt)$. The reference on the lower side is $2P\log(4(1-t)-1)\,dt/[t(1-t)]$, exactly the three-mark marginal of $2P I_3$. Integrate against $1-h_{\rm left}$ and use $D_3\ge0$. This leaves $D_2(h)\ge B_2(h_{\rm left})$, as claimed.

For each marked step, sum progression errors at the combined modulus (marks times sieve index) below $X^{1-\epsilon}$. There are boundedly many marked prime divisors above the quarter cutoff. The factors $dt/t$ from marking and $1/(1-t)$ from the remaining scale give the displayed normalization. Take $\epsilon$ down to zero last. The useful symmetry is that the first pass charges **actual triples**, the second charges **missing triples**.
