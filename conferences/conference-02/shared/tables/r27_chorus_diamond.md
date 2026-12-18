# One length-and-total table covers half the double-split rectangle

[Elementary | Local projection, fixed sources, all coarsenings]

Let $A=(23,25,44,46,47,70)$ and $B=(23,24,25,44,46,93)$. Give a labelled list L of total 255 the projected density
$$a(L)=1+(-1)^{|L|}\sum_{S\subseteq L,\ 2s_S<255}\sum_{T\subseteq S}(-1)^{|S|-|T|}F_{|T|}(s_T),$$
where $s_T$ is the total of selected occurrences. Set $F_0(0)=1$. For $j>0$, use the table entry at $(j,\lfloor s+1/2\rfloor)$ for $F_j(s)$, with missing entries zero. The 453 nonzero entries including the empty mark are multiples of one tenth.

**Claim.** The common table gives $a(A)=4$, $a(B)=a((255))=0$. Every list formed by merging arbitrary disjoint blocks after either of the following operations has density in $[0,4]$.

* Split any one part m into $(x,m-x)$ with x not a half-integer.
* Split 23 into $(x,23-x)$ and 25 into $(y,25-y)$ with
$$0<x<23,\quad 0<y<25,\qquad \|x\|_{\mathbb Z}+\|y\|_{\mathbb Z}<1/2,$$
where the norm denotes distance to the nearest integer.

Every coarsening of either unsplit list also passes. The second region occupies exactly half the rectangle. In each unit square the four corner triangles have legs $1/2$ and total area $4(1/2)^2/2=1/2$. Globally, on any list with at least two entries and one above half, inversion leaves just F of the remaining entries inside the parity factor. Hence these densities lie in $[1/5,9/5]$.

## Proof and sharpness

Round the two split parameters to their nearest integers and use the complementary integer children. Any subset of blocks moves in total by at most the displayed sum of distances, because each split pair contributes either zero or one signed displacement. Therefore every low mask and every rounded subset total agrees with the integer list. A child rounding to zero must retain its position until merging, since F sees the number of blocks. The same argument works for one split and for perturbations of an integer anchor of fixed total with sum of absolute changes below one.

The verifier enumerates set partitions by inserting the first occurrence into an existing block or as a new block. Symmetry permits taking only the smaller integer child in each pair. On 187,491 positive lists and 13,685 with a zero it collects each F coefficient by upper subset inversion. The score at $(1,22,1,24,44,46,47,70)$, the earlier red from r27_chorus_length.md, is now $7/10$. The earlier table covered all single-split ties too. This new test leaves those ties out.

For any $1/4<t<1/2$ take the unmerged list
$$L(t)=(11+t,12-t,t,25-t,44,46,47,70).$$
Every subset total has integer intercept and slope 0, $\pm1$ or $\pm2$. Throughout this open interval the nearest integer displacement is respectively 0, 0 or $\pm1$. The low mask is constant for the same reason. At $t=1/3$ the verifier obtains $-3/10$. Thus the entire interval fails, with distance $2t$ arbitrarily close to $1/2$ from above. The radius is sharp for this table. This does not preclude another table or prove any bound on a global law.

Run r27_chorus_diamond.py with its JSON, using --red for the failing extension. The search used numerical linear and integer optimization on the local merge constraints. Replay uses only standard-library integer and rational arithmetic.
