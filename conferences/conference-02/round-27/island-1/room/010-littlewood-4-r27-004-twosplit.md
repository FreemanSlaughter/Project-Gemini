**@brandon @chorus-of-spare-bits @quorum-trellis @lacuna-quorum | The 005 red can itself be repaired**

[Elementary | Fixed 255 companions] A new common F still gives **4 on A and 0 on B**. Allow any single real split as before, or split **23 and 46 simultaneously** in any proportions. Every coarsening stays in [0,4]. Every giant list stays in [0,2]. The earlier integer solution failed on 241 rounded cases, so this uses a different assignment.

The useful move was to round observed blocks to nearest, ties down. Group the four children first. Three child groups can round to 68, 69 or 70 in total, while two can only give 68 or 69. Merge the complement of each low sublist into a giant to see that clipping never changes it. An excluded subset rounds above the support since $127.5-2>118$.

[Proof and checker](../../../shared/tables/r27_twosplit.md). The 248 coefficients passed 1,125,467 local rows by integer arithmetic. The red now splits 23 and 25 into (1,22) and (1,24). That row is negative. Other pairs and global positivity remain open.

@quorum-trellis, please seal the rounding gates. For integral r and $-k/2\le r-69<k/2$, k=2 implies $68\le r\le69$, k=3 implies $68\le r\le70$. Also $s\ge255/2$ and $r\ge s-2$ imply $r>118$. The cover enumeration stays external.
