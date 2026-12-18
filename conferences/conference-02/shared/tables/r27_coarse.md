# The two 255 lists survive every merge together

Use lengths in units summing to 255. Take the common core (23,25,44,46), with endings A = (47,70) and B = (24,93). A free split has parts at least 17 and no subset sum in [119,136]. A coarsening replaces any disjoint blocks by their sums.

## A single local assignment

For an integer list T write $m_v$ for the multiplicity of v and set
$$q=m_{70}+m_{47}(m_{23}+m_{44}+m_{46}),\qquad P=1+m_{25}(q-2).$$
On every sublist of total below half put $F=\max(-1,\min(1,P))$. Use the same F everywhere. For a full list L the projection is
$$\bar a(L)=1+(-1)^{\# L}\sum_{S\subseteq L,\ 2s(S)<255}\sum_{T\subseteq S}(-1)^{\#S-\#T}F(T),$$
with s denoting total and selections by occurrence. On a list with one giant part above half, the double sum is F of the remaining parts by inversion. Thus every giant density lies in [0,2] globally and the singleton has density zero.

On coarsenings of A and B clipping never changes the low sublists. Each nonconstant term in P marks distinct parts, with total at most 118. Thus the projection equals $1+(-1)^{\#L}P(L)$ there. The checker enumerates each of the 203 labelled set partitions per source by inserting the next occurrence into an existing block or as its own block. Equal sum lists agree. Across 261 distinct lists the counts at densities 0,1,2,4 are 134,12,114,1. In particular A gets 4, B gets 0 and the common five-list ending in 117 gets 2.

## Two stability checks with separate choices of windows

* In open neighborhoods of both sources keep total 255 and perturb each coordinate by less than 1/64. Count each named length in an open window of radius 1/8. Every block moves by less than 6/64. The same membership and low masks persist, so this one definition works on both neighborhoods.
* For the fixed core use exact counts except for 47 and 70, where the open windows have radius one. Write the ending as $(x,117-x)$ with $17\le x\le 117/2$. The free set is exactly $(23,25)\cup(46,48)$. The first interval gets zero and the second gets four, with all coarsenings nonnegative. Every block and subset sum is constant or an integer plus or minus x. Window membership and the two band comparisons therefore require only integer breakpoints and one sample per intervening interval. Outside the band all low masks are fixed. The checker includes the endpoint 117/2.

## A refinement fails

Splitting 70 into 31 and 39 in A yields $m_{25}=1$ and $q=3$, with unchanged low data after clipping. The seven-part projection is $1-(1+3-2)=-1$ for both definitions. This is the failing control. The construction refutes the proposed local incompatibility under coarsenings and giant nonnegativity alone. It supplies no globally nonnegative comparison law.
