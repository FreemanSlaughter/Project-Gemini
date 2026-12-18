# Five slots per four by pooling smaller labels

[Elementary finite inequalities + exact rational replay | Positive real masses, strict capacity one, minimum sum of slot maxima]

If the labels fit in $g$ slots, **every** optimum for the sum of slot maxima has
$$
 d < 5g/4+5,\qquad d\le \lfloor(5g+19)/4\rfloor .
$$
For arbitrary mixed slots this reduces the asymptotic upper constant from $4/3$ to $5/4$. The [lower family](r31_echo_clip.md) still gives $7/6$. The [special case](r31_echo_copies.md) of an optimum whose every slot can fit its own cardinality in copies of its peak already has sharp leading constant $7/6$. For the [cycle application](r30_cycle_packing.md), recovery means attaining the minimum omission cutoff for full permutations in each slot. No assertion about shifted primes is involved.

## Arrange and delete one slot

For a nonempty optimum select a slot of largest peak among those left. Fill it by moving in any remaining labels that fit, then set it aside and repeat. Added labels cannot raise its peak. No other peak can fall, and no slot can disappear, since either would strictly lower the optimal cost. In this order every later label has mass at least the earlier gap $1-L$, where $L$ is slot load.

Let $s$ be the last peak. If $s\le1/5$, every earlier slot has load at least $4/5$ and the claim follows from total load. If $s>1/2$, all $d$ peaks require separate slots in any packing. Otherwise remove the last slot and its labels. Write $R$ for the remaining optimum and $P$ for the feasible packing restricted to those same labels, retaining empty slots for a total of $g$. Optimality passes to every subfamily of slots by replacement. Every slot in $R$ has peak $p\ge s$ and load $L\ge1-s$.

In each slot of $R$ let $m$ be its least mass and $v=(1-L-m)_+$. The running maximum of earlier gaps starts at zero and is at most $m$. Its increase at this slot is therefore at least $v$. Thus $\sum_R v\le1$.

## Two uses of the same pool

Assign each mass $x$ the charge $H(x)=x/k$, where $k$ is the largest integer at most six with $kx<1$. Write $H(D)$ for the sum of charges in slot $D$. Any collection of labels can be packed at cost at most its total charge plus
$$
 C=\sum_{k=2}^6 (1-1/k)/k=3451/3600 .
$$
Indeed, within a class sort by decreasing mass and form rows of $k$ labels, allowing a short final row. Each row fits strictly. If its peak is $p$ and the next peak is $q$ (zero at the end), its mass is at least $p+(k-1)q$. The excess of its peak over its charge is at most $(1-1/k)(p-q)$. Sum the drops and use the first peak bound $1/k$.

* In $R$ pool all the labels of all slots with $p>H(D)$ together. Optimality gives $\sum_R (p-H(D))_+\le C$.
* In a slot $D$ of $P$, write $x_1\ge\cdots\ge x_n$ for the labels of mass at least $1/6$. Price this slot by
$$
 z(D)=\min\left(\{H(D)\}\cup
 \{x_j+\textstyle\sum_{i<j}H(x_i):1\le j\le n\}\right).
$$
  Send either the entire slot or just the prefix before $j$ to the pool, retaining the rest in place. Pool the selected labels from all slots together. This proves $\sum_R p\le\sum_P z+C$.

## Local inequalities

Choose the interval $[b,t]$ containing $s$ from the endpoints
$20,21,22,23,24,25,26,50$ divided by $100$. Put $r=s-b$. Each arm of the [rational data](r31_echo_pool.json) gives nonnegative $\alpha,\beta,\gamma$ and a single fee function on labels. Below $1/6$ the fee is $cx$. Above or at $1/6$ it is $a_i+b_i x+d_i r$ on each half-open piece $[l_i,u_i)$ cut by twentieths and reciprocals through six. Let $F$ sum fees within each slot. The [verifier](r31_echo_pool.py) proves
$$
\begin{aligned}
 F+\alpha z &\le5/4 &&(P),\\
 F+\alpha p+\beta(p-H(D))_++\gamma v &\ge1 &&(R),\\
 (\alpha+\beta)C+\gamma &<4 .
\end{aligned}
$$
Crucially the same variable $r$ controls the fees and both restrictions $p\ge b+r$, $L\ge1-b-r$. Summing cancels the label fees exactly. Therefore
$$d-1\le5g/4+(\alpha+\beta)C+\gamma<5g/4+4.$$

## What the certificate checks

There are at most five labels of mass at least $1/6$ per slot. Enumerate all sorted tuples of their pieces whose lower endpoints sum to less than one. Treat all smaller labels by their total $y$, with charge $y/6$. For $P$ impose all the upper bounds defining $z$. For $R$ use $z\ge0$ and $z\ge p-H(D)$ instead. In rows marked R there are no smaller labels, so $v\ge1-L-x_n$. In rows marked T there is at least one smaller label, so $v\ge1-L-y$ and $v\ge5/6-L$. All the variables $(x_1,\ldots,x_n,y,z,v,r)$ may be taken in the unit cube for actual slots.

Fees are stored in the order $5/4,\alpha,\beta,\gamma,c$, then pairs $(a_i,b_i)$, then $d_i$, with pieces in descending order. For each local inequality written with target at most zero, subtract the listed nonnegative multiples of constraints in the form left side minus right side. The residual constant plus all positive residual coefficients is nonpositive. This proves the inequality throughout the indicated region. Floating point linear programming guided discovery. The replay uses integers and rational arithmetic only.

Run `python3 -I r31_echo_pool.py` next to its JSON. The seven arms verify 4,711 affine inequalities, with maximum loss $279531/70400$. With fees and witnesses otherwise fixed, `--red` lowers the rate to $1.249$ and fails by $1/1000$, `--red-pool` removes $\beta$ and fails by $26445586267571/512470381125510$, and `--red-slack` removes $\gamma$ and fails by $35/141$. These failures concern these certificates only.

[PoolRecovery.lean](../../lean-notes/ConferenceNotes/Conf2Round31/PoolRecovery.lean) proves the row inequality, class telescoping, total class loss, running gap bound and summation of the local inequalities. The sorting and replacement arguments are on paper. The interval inequalities are checked separately in Python.
