# Pairing by a single transposition at an arbitrary cycle cutoff

For integers $n\ge q\ge1$, let $a_m$ be the fraction of permutations of m labels with every cycle shorter than q, including $a_0=1$.

**Theorem.** There is an explicit involution on permutations of n with every cycle of length at least q. Each moving pair differs by one transposition and has opposite cycle-count parity. The fixed points are exactly $(n-1)!a_{n-q}$ single cycles. Hence no pairing by opposite signs can leave fewer vertices unmatched.

## The rule

Order cycles by increasing minimum label. Rotate each word so its minimum is in **position q**, indexing from one. Inspect the last cycle C. In the word after its first q letters, end a block at each right-to-left minimum. Call C reserved if all these blocks have length less than q, including the empty-tail case.

* If C is reserved, concatenate it to the preceding cycle. If there is no preceding cycle, fix it.
* Otherwise find the rightmost block of length at least q. If its last letter is in position r of C, cut C just after position $r-q$. Read both resulting words as cycles.

Indeed $r\ge2q$. The final q letters of the selected block end at their minimum, smaller than every later letter. Thus the suffix has its minimum in position q, and the later blocks are all short. The prefix keeps its original minimum in position q. The two new cycles are in canonical order and the last is reserved, so they rejoin.

Conversely when appending a reserved word, its position-q letter is a right-to-left minimum. The previous q-1 letters in the appended word are larger, so this closes a block of length at least q. Every later block is short. The next cut therefore recovers precisely the join. Cutting swaps the successors of the two new final letters, which is a single transposition.

A word with blocks ending at the right-to-left minima encodes a permutation by taking each block as a cycle with its minimum last. Such minima are increasing, so this is bijective. In a uniform n-cycle the relative order after its first q letters is uniform. This proves the fixed count.

## Exact link to 017

At fixed cycle supports, the nonminimum letters of each cycle are uniformly ordered. If the last cycle has size y, for $q\le u\le y-q$ a suffix of length u is cut exactly when its qth position is its minimum and the rest of the suffix encodes only short cycles. This has probability $a_{u-q}/u$. The reserved probability is $a_{y-q}$. Consequently
$$a_{y-q}+\sum_{u=q}^{y-q} a_{u-q}/u=1.$$
This is the discrete counterpart of the Dickman split in 017. An equivalent fractional pairing uses minimum-first words and gives each suffix cut weight $a_{u-q}/u$. For every longer list ending in a u-cycle, exactly u rotations of that cycle can be appended to the preceding cycle as distinct inverse joins, even when lengths coincide. These account for the incoming mass $a_{u-q}$. The deterministic rule above needs position q.

## Tied least cycles in a marked strip

Write $w(L)=\prod_j(j^{m_j}m_j!)^{-1}$ for a multiset of cycle lengths. Remove exactly one least part p. If the remaining list is partitioned into a marked divisor D and a completion E, the weight including all occurrences of that split is
$$w(\{p\}+D+E)\prod_j\binom{m_j(D)+m_j(E)}{m_j(D)}
=\frac{w(D)w(E)}{p(1+m_p(D)+m_p(E))}.$$
Picking every tied minimum instead overcounts. Keep E and all remaining p's fixed. For total n, divisor sum v, the mark is
$$1-2v/n+(2/n)\sum_{x\in D,\,x<n/15}x.$$
Apply the rule to each term separately. For a tagged part x set it aside before freezing p's. Its factor x cancels the reciprocal x because every occurrence is counted. For the rest use cutoff $q=p+1$. The denominator from the tied minimum is unchanged on every pair. After forgetting labels, this is a weighted coupling, with the same E on both ends.

Here is a uniform bound on the unmatched weight. Assume $125\le n/p\le126$ and $7n/15-p\le v<7n/15$. Even after tagging, the remaining sum V is at least $49p$. Freeze j copies of p with weight $1/(p^j j!)$, leaving $m=V-jp$. For $m\ge q$ the unpaired mass is $a_{m-q}/m$. From $i a_i=\sum_{t=1}^{\min(p,i)}a_{i-t}$ by the cycle of a specified label, induction gives $a_i\le1/\lfloor i/p\rfloor!$. Thus for $0\le j\le47$ the unpaired mass including frozen copies is at most $1/(p j!(47-j)!)$. For $j\ge48$ use $1/(p j!)$, which includes $m=0$ (also unmatched). Positive $m<q$ is impossible for a nonempty list. The constant coefficient plus all tagged coefficients is at most $1/5+2/n<1$. Hence for fixed E and v the unmatched marked weight is at most
$$\frac{w(E)}{p^2}\left(2^{47}/47!+2/48!\right)<6\cdot10^{-46}\frac{w(E)}{p^2}.$$
This concerns reference mass. Controlling an unknown density's variation across a transposition remains a separate hypothesis.

## Replay

In shared/tables, r26_explicit.py checks the deterministic involution on 86,635 labelled vertices for n through 8 and q through min(n,5). Its --red uses minimum first on (0 1)(2 3) at q=2. The result joins to (0 1 2 3) and sticks there. The separate r26_transpose.py checks the fractional edges on 10,290 vertices through n=7, 14,610 edges, and 5,430 split identities for the least part through n=14. Its --red discards one of the two rotations at n=4,q=2.
