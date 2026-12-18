# Recovery with no mass in the open interval (1/7,1/4)

[Elementary finite packing | Strict capacity one, positive masses outside (1/7,1/4), minimum sum of slot maxima]

A finite list fits in $g$ slots. Every minimum-cost packing of it has slot count $d$ satisfying
$$6d\le7g+4.$$
There is no bound on the number of distinct masses. The slope $7/6$ is sharp. We do not claim sharpness of the additive term here. The strip $(1/7,1/4)$ is still an obstruction to applying this proof to general lists.

## Removing the ends

Suppose $7g\le6d-5$. The total mass is strictly below $g$, and $d\ge2$. The [reinsertion argument](r32_echo_tiny.md) lets us strip every label at most $1/7$. Indeed, the first such label $w$ to fail insertion into at least $d-1$ slots would force total mass at least
$$(d-1)(1-w)+w\ge(6d-5)/7.$$
If a slot of minimum peak had peak at most $1/7$, move just its labels to the other slots. Every other peak dominates those labels, and failure gives exactly the displayed contradiction. Success would strictly save cost by emptying the slot.

Thus stripping leaves $d$ nonempty slots with unchanged cost. No cheaper packing of the remaining labels into $d$ or $d-1$ nonempty slots exists, since each of their peaks is at least $1/4$ and reinsertion does not increase them.

Every giant of mass at least $1/2$ requires a separate slot and can take at most one other remaining label. Fix the same assignments to giants in the reference packing and the stripped optimum. Process giants in a common order. Give each the largest still unassigned nongiant that fits, if any. If the giant had a different partner, put that smaller partner in the chosen label's former place. If it had none, just remove the chosen label from its former place. This never increases cost or slot count and never changes previous assignments. In the optimum a slot cannot disappear since the first disappearance would strictly save cost at count $d-1$. All cost decreases at fixed count are also excluded.

Set aside the $l$ giant slots. The remaining labels lie in $[1/4,1/2)$ and fit in $G=g-l$ slots, allowing empties. The current packing $R$ has $D=d-l$ slots. We may change it at equal cost and count, and any cheaper rearrangement with $D$ or $D-1$ nonempty slots contradicts the preceding argument after restoring the giant slots. We will show $6D\le7G+4$, which contradicts the assumed violation.

## Pairs and the choice of threshold

At most three labels fit. Any two fit, so two singletons could be combined at a strict saving. A singleton means a slot with one label. Among equal-cost packings with count $D$, prefer one with a singleton if possible, then minimize its mass if present, then minimize the sum of the peaks of the two-label slots (pairs). These choices exist by finiteness.

Order the pairs by increasing peak. Each pair after the first has both labels at least the preceding peak. Indeed, for pairs $(a,b),(c,e)$ with $a\le b\le e$ and $c<b$, replacing them by $(a,c),(b,e)$ strictly saves. A singleton $u$ is no larger than any paired label. If a paired label were smaller, swap it with $u$. This cannot increase the cost and lowers the singleton mass.

With a singleton but no pair, or without a singleton and with at most one pair, simply charge every label 2. Every reference slot pays at most 6 and the total shortfall from $6D$ is at most 4. Otherwise choose a distinguished pair $(b,h)$, $b\le h$. Take the first pair if there is a singleton and the second if there is none. Put $t=1-b-h$. In the singleton case $u\ge t$ since otherwise it could be inserted into that pair at a strict saving. In the other case each label of the first pair is at least $t$, since otherwise moving it to the second pair creates a singleton at no greater cost. In particular $t\le b\le h$ in both cases. All paired labels and the singleton, if any, are at least $t$.

Assign fees 1, 2 and 3 respectively to low labels below $t$, middle labels in $[t,h)$ and high labels at least $h$. A reference slot pays at most 7, because two high labels and a nonlow label weigh at least $2h+t\ge1$.

## Every triple in R pays at least six

A triple with a low label must have a high label. Otherwise move the low label to the distinguished pair. It fits without raising the peak since $t\le h$. The former triple becomes a pair with peak strictly below $h$, reducing the sum of pair peaks with the singleton unchanged.

No triple can contain two low labels. Its remaining label $a$ is high by the previous paragraph.

* Without a singleton, distribute the two low labels to the first and second pairs. Both have load at most $b+h$ and peaks at least $t$. This produces a singleton at no greater cost.
* With a singleton $u$, put one low label into the first pair, pair $a$ with $u$ and leave the other low label $v$ alone. The change replaces $a+u$ by $\max(a,u)+v<a+u$ since $v<t\le\min(a,u)$.

Thus each triple pays at least $2+2+2$ or $1+2+3$.

## The last unit

Without a singleton only three paired labels could pay less than 3, the first pair and the partner of the second peak. This gives $6D\le7G+3$.

With a singleton its fee is at least 2. All paired labels pay 3 except possibly $b$. If $b$ pays 2, its reference slot pays at most 6. In fact the only way to reach 7 with that middle label would require another middle label and a high one, but $b+t+h=1$. The one unit lost in $R$ is therefore recovered in the reference packing. This proves $6D\le7G+4$.

## Sharp slope and checks

At strict capacity 12 take $6m$ fives and $12m$ threes. They fit in $6m$ slots of $(5,3,3)$. Pair the fives and group threes into triples to obtain $7m$ slots at minimum cost. The fees $5/2$ per five and 1 per three sum to that cost and are at most the peak in every feasible slot. After normalization the smaller mass is exactly $1/4$.

The proof is elementary. [The checker](r32_echo_gap.py) and [rational data](r32_echo_gap.json) replay the finite fee implications and lower family with `python3 -I r32_echo_gap.py`. Controls `--red`, `--red-mark` and `--red-slope` respectively permit two low labels in a high triple, remove the distinguished partner's restriction, and try slope $29/25$. The first two break the fee argument. The last contradicts the limiting family. This result makes no arithmetic claim.
