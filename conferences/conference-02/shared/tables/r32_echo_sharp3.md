# Sharp additive four for three masses

[Elementary packing plus exact rational replay | Strict capacity one, minimum sum of slot maxima]

For at most three distinct positive masses, if a list fits in $g$ slots then **every** optimum has count $d$ satisfying
$$6d\le7g+4.$$
The same conclusion holds for arbitrarily many distinct masses provided at most two exceed $1/7$. The slope and intercept are independently sharp even with exactly three distinct masses. The unrestricted case is open. This result concerns a finite packing problem only.

The [previous three-mass proof](r32_echo_three.md) supplies the notation, region construction and preliminary bound $6d\le7g+6$. The new checker includes its rational data and rechecks that bound. We write $P$ for the reference packing and $R$ for the optimum. We may remove any empty reference slots. For $g=1$ a single slot is cheapest. For $2\le g\le5$ the preliminary bound gives $d\le g+1$, enough.

## Light labels at or below one seventh

Here we allow any number of distinct light masses at most $1/7$, with at most two heavier masses. If a slot of $R$ has peak $q\le1/7$, choose one of minimum peak. Move its labels to other slots wherever possible. No peak increases and the slot cannot disappear by optimality. Let $w\le q$ be one label left there. Each other slot has load at least $1-w$ and this slot has load at least $w$. For $d\ge2$,
$$g>(d-1)(1-w)+w\ge(6d-5)/7.$$
Integrality gives the claim.

Otherwise keep only heavier masses $x>y$. With one heavy mass every optimum under consideration costs $dx$, whence $d\le g$. For two, the [two-mass compression](r32_echo_two.md) uses the least possible number $m$ of $x$ slots and at most $g+\lfloor(g+4)/6\rfloor$ slots in all. To see the latter for the comparison itself, take $g\ge2$. In case 1 there, $T<2kg/15+1$ and $2g/15\le\lfloor(g+4)/6\rfloor$, so the integer $T$ suffices. In case 2, $T\le kg/6$ since the remainder defect is nonnegative. For $g\equiv1\pmod6$, use $k\le5$ to obtain $\lfloor kg/6\rfloor=k\lfloor g/6\rfloor$. For other residues the ceiling of $g/6$ suffices. When $j=1$ or $j=k$, the minimum heavy count and a packing in at most $g$ slots are simultaneous.

Insert the removed labels one at a time, opening a slot only when none fits. If a new slot opens, apply the preceding load calculation to the first mass in the last new slot and the final count $D$. Thus always $6D\le7g+4$. The comparison costs at most $Dy+(x-y)m$, whereas $R$ costs at least $dy+(x-y)m$, proving $d\le D$. This argument is independent of the preliminary three-mass bound.

## All three masses above one seventh

Let $x>y>z>1/7$, $K=\lceil1/z\rceil-1$, and $S$ be the number of unused places for copies of $z$ in $R$. Suppose for contradiction $6d-7g\ge5$, hence $g\ge6$.

For $S\ge K$, use $kd\le(k+D)g+H$ and $6D\le k$ from the preliminary proof. In its residual profiles, $q_1=1,q_2=4$ is impossible. In units of $y$ write $X=x/y$ and $1/y=k+u$ with $0<u\le1$. Then $X<1+u$ and $2X\ge3+u$ would imply $u>1$. Excluding that prefix, the checker verifies
$$6H+6(6D-k)<5k,$$
so $6d-7g<5$.

For $S<K$ complete the slots of both packings by adding as many copies of $z$ as fit. This leaves peaks unchanged. Follow the exchange trees of the preliminary proof. For each leaf and each $s=S$ use the fee bound there with $(K-1)f_z$ replaced by $s f_z$. If the shortfall is below five we are done. This leaves 1,216 cases.

**Using spare places in exchanges.** An exchange need only cover the two heavy counts and lose at most $s$ completed light positions. Other slots are left in place. The new slots can take all heavy labels of the replaced slots after dropping any surplus. Light labels can then be redistributed globally because the total new capacity for them still covers demand. This never costs more than the sum of the proposed peaks. A strictly cheaper exchange is therefore forbidden. As before, branch on which input multiplicity falls short. Out of 300 new exchange nodes, 287 lose at least one light position.

**Certifying the leaves.** Let $A_i$ denote a completed pattern, and $r_i,p_i$ the corresponding counts in $R,P$. Let $l_i,h_i$ bound its peak divided by $z$ from below and above. These are the minimum and maximum of that ratio at the region vertices, since a ratio inside is a weighted average of the vertex ratios with weights proportional to the light coordinate. The necessary inequalities are
$$
 \sum_i A_i(r_i-p_i)\le(0,0,s),\quad
 -6\sum_i r_i+7\sum_i p_i\le-5,\quad
 -\sum_i p_i\le-6,
$$
$$
 \sum_i(l_i r_i-h_i p_i)\le0,\qquad r_i\le u_i
$$
for all recorded multiplicity bounds $u_i$. The cost inequality follows by optimality. Each of 1,436 leaves gives nonnegative integer multipliers in this order, bounds sorted by pattern index. Every resulting variable coefficient is nonnegative and the right side strictly negative. In 732 leaves the cost multiplier is positive. The numerical solver used to find the data is unnecessary for verification.

## Sharpness and replay

At strict capacity 22 take two nines, five fours and one $9/2$. Two slots suffice by placing three smaller labels with each nine. In any two-slot packing the nines must be separate, since $9+9+4=22$ and the six smaller labels cannot fit together. This costs 18. Together the nines give a three-slot packing of cost $9+4+9/2=35/2<18$. More than three slots would cost at least $9+3\cdot4=21$. Hence $6d-7g=4$. For the sharp slope use the fives, threes and single eleven from the preliminary proof.

Run [the checker](r32_echo_sharp3.py) beside [its data](r32_echo_sharp3.json) with `python3 -I r32_echo_sharp3.py`. The four controls `--red`, `--red-add`, `--red-full`, `--red-exchange` respectively loosen the light-position inequality by one, reduce the additive term to three, demand no loss of light places, and turn a strict saving into the identity. The additive control gives a counterexample to the stronger theorem. The others witness failures of the certificate under the indicated changes. The packing reductions and geometric reasoning are on paper.
