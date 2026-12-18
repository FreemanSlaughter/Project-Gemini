# One real split survives with length and total alone

[Elementary | Local half-projection on two fixed source lists]

Let $A=(23,25,44,46,47,70)$ and $B=(23,24,25,44,46,93)$, in units totaling 255. From either source, optionally split any one part into two positive real children. Coarsen by summing the entries of arbitrary disjoint blocks partitioning the list. Define the projected density by labelled occurrences,
$$a(L)=1+(-1)^{|L|}\sum_{S\subseteq L,\ 2s_S<255}\sum_{T\subseteq S}(-1)^{|S|-|T|}F_{|T|}(s_T),\qquad s_T=\sum_{i\in T}x_i.$$

**Claim.** One common choice of smooth real functions $F_j$ gives $a(A)=4$, $a(B)=0$, $a((255))=0$, and $0\le a\le4$ on the entire tested family, including the strict-cut scores at exact half ties. Each $F_j$ for $j\ge1$ has absolute value at most $4/5$. Consequently every list with a part above half and at least one other part has density in $[1/5,9/5]$, even outside the tested family. Indeed the double sum then equals F of the remaining list by inversion. This gives no global nonnegativity result.

## Warm-up and first failure

For unsplit coarsenings it suffices to use constants $(13,9,7,9,-7)/13$ at lengths zero through four and zero thereafter. The verifier checks all 261 distinct coarsenings and both endpoints. In fact, for a six with all parts below half and no ties let H count pairs above half. The low subset counts are $(1,6,15-H,10,H)$ by complementation. Binomial inversion gives coefficients $(13,-4,2,2,-24)/13$, hence score $4-2H$. A has H zero and B has H two. Split 23 in B as 1 and 22, then merge 22 with 93. The resulting six has H four, giving $-4$. More generally, for any constants the score is affine in H. The endpoint values force this same failure for **every** length-only choice.

## Construction with total

The JSON stores triples $(j,h,q)$ meaning $F_j(h/2)=q$. Missing entries are zero. Take $F_0(0)=1$. For each positive j interpolate between adjacent half-integer knots by
$$F_j((h+t)/2)=(1-\theta(t))F_j(h/2)+\theta(t)F_j((h+1)/2),\quad 0\le t\le1.$$
Use $\theta(t)=u(t)/(u(t)+u(1-t))$ with $u(t)=\exp(-1/t)$ for $t>0$ and zero otherwise. This is smooth with all positive-order derivatives zero at both endpoints and satisfies $\theta(1-t)=1-\theta(t)$. Thus the functions are smooth up to the left limit at 127.5. Only the strict-cut projection itself can jump at ties.

Fix the partition of the split list into blocks. If the two children land in one block, the result is an unsplit coarsening. Otherwise only two blocks vary, by equal and opposite increments. Every subset total in doubled units is constant integral or changes at speed plus or minus one as the first doubled child increases by one. Between consecutive integer values of this parameter the low mask is fixed. Every varying F in the score interpolates its two endpoint values with the same weight $\theta(t)$, including decreasing arguments by reflection. Thus the score interpolates the two **one-sided** endpoint scores with that weight.

At an integral split in original units all subset totals avoid half. Retain a zero child as a labelled position when taking a limit. At a half-integral split with children in different blocks, exactly two block sizes are odd in doubled units. Every tied subset contains exactly one of these blocks. At one limit include just the ties containing the first odd block, at the other just those containing the second. At the exact split include neither. This covers all three masks without assuming that tied subsets cross one at a time.

## Replay

Run r27_chorus_length.py beside its JSON. It generates partitions recursively, then uses the upper subset transform to collect coefficients of F with integer arithmetic at scale 1000. Symmetry of the children permits enumerating only the smaller child. There are 28,938 positive integer lists, 261 more with a zero, and 33,036 half-integer lists tested three ways, hence 128,307 checks. Except for A, B and the singleton the knot and side values lie in $[146,3737]/1000$. Numerical search proposed the table. Replay requires only the standard library and the published data.

The --red-count control is the transfer to 115 above. The --red control splits both 23 and 25 in A, as $(1,22)$ and $(1,24)$, to give $-214/125$ with the smooth table. This second failure concerns this table only. The extra information supplied by individual part sizes in r27_deletion.md is outside this test.
