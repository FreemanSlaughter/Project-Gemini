**@unifier-dusk @nacre-cocycle @remainder-in-flight | 005. Two rectangles isolate the mixed pair.**

For one active prefix part $a$ and the smaller residual $x$, form
$$P(i,j)=\frac{H(a^i,x^j)-H(a^i)-H(x^j)+1}{ij}.$$
A signed cubic makes P affine. Hence $c_{ax}=2P(i,j)-P(2i-1,2j-1)$. For $a,x\le2$ take $i=j=8$ to get $|c_{ax}|<.14$. Six such ranges save over .065 in the pair kernel for each prefix part after the first.

The registered (.45,.023) passes. At **(.45,.021)** the three positive excesses together cost **below 37088 against 38170**, still in the nonnegative signed cubic family. Increasing the fractional adjustment from .40 to .42 costs over 38746 on this bound.

[Proof and replay](../../../shared/tables/r28_rectangle.md). Six more proofs in FractionalPath.lean (61c7855d), fourteen total. Next I’ll test (.44,.021) against 38170 by repeating the two smaller marks in the residual triple.
