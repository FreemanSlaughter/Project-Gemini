# Sharp price on cell 10 for the two prescribed frequencies z and 1

[Elementary | Local half projection, low sign laws, all macro partitions and giant completions, arbitrarily many tiny parts of sufficiently small total mass]

Fix $1/2\le z\le1$. In the notation of [the shared frequency test](r27_sharedfreq.md) restrict the frequency **of the sign mean** to $\{z,1\}$, i.e. negative probabilities $(1-z)/2$ and zero. The sharp original density in this local model is $2/z$. Both of [the proposed inequalities](cb27_slacks.py) $H,G\ge0$ fail even in the integrated low data. This does not construct a nonnegative projection on all full lists. In particular the test does not cover tiny parts taking up macroscopic total mass.

## Necessary bound

Write $P_j=z^j X+Y$ for the integrated unmerged score after j vanishingly small insertions. Positivity gives $P_1\le1$ and $P_{2m}\ge-1$. For $z<1$ the latter gives $Y\ge-1$ in the limit. Hence $z(1+P_0)=z+P_1-(1-z)Y\le2$. For $z=1$ use $P_0=P_1$. No sign restrictions beyond the integrated padding inequalities are used here.

## Attainment

Use the onset of cell 10 from cb27_triples, replacing each centroid numerator by 1000 times itself plus a distinct binary digit as in the verifier, then normalizing. All distinct nonempty label subsets have separated sums. All masks avoid the closed middle band from 7/15 to 8/15. Work on a small open patch with disjoint intervals for these sums. A block is a merged group of original positions. The interval containing a block identifies its group. We may shorten one macro by the total tiny mass and insert any number of positive tiny parts if that total stays sufficiently small. All intervals and low decisions remain stable.

Put $w=6/(59z)$ and $v=w/48$. Use these three components, sharing the same mixture across every merger.

* Weight w, tiny signs independent with mean z. Every merged block is positive. On the original singletons use the 59/3 corner of lounge 039. On each triple of the first five use a uniform negative pair. On each pair with 6, copy its partner's sign to 6. These laws have common low restrictions since no low triple contains 6. They are local laws only.
* Weight v, tiny signs positive. The first five singletons are negative. Position 6 and every merged block are positive.
* Weight $1-w-v$, tiny signs positive. Position 6 alone is negative if still a singleton. If merged, the block containing 6 gets a fair sign. All other blocks are positive.

Within each component the tiny signs are independent of the macro patterns. On any low list use F equal to the expected product. Its occurrence coefficient on a set S is $(-2)^{|S|}$ times the probability all its signs are negative. All low restrictions agree, including when adding or deleting tiny positions. The local tables can also be defined on arbitrary low lists by copying signs on repeated singleton labels, using one common coin for merged blocks containing 6 in the last component, and assigning positive signs to unknown non-tiny labels. A set of distinct singleton labels in a low list is itself low, by the subset gaps. This completion of the low tables makes no extra full-list positivity claim.

For a macro partition of length l let $a,n,r$ be the three component scores, each the sum of the low occurrence coefficients. A low macro subset can take every tiny sublist, so summation over tiny subsets simply multiplies the first score by $z^j$. Density equals
$$1+(-1)^{l+j}\left(w z^j a+v n+(1-w-v)r\right).$$
For a giant completion of any low sublist, only sublists avoiding the giant are low. Thus each component score on the remaining list is a sign-product expectation of modulus at most one. For the 203 partitions the verifier checks all 18 different rows. For even j test amplitudes 0 and w, and for odd j test 0 and $6/59$. Each endpoint inequality is affine in w, so it suffices to check $w=6/59,12/59$.

On the original list $(a,n,r)=(59/3,-49,-1)$. Thus $Y=-1$ and $zX=2$, giving equality. The respective $(H,G)$ values are $(-10/3,-10/3),(15,10),(0,0)$. Both integrated quantities are negative. At $z=3/5$ the density is $10/3$, with $H=-725/1416$ and $G=-125/236$.

Run `python3 -B r28_corner.py` alongside its JSON. The `--red` control raises the once-padded amplitude by 1/10000, retaining the ratio v/w. The `--red-sign` control demands nonnegative integrated H.
