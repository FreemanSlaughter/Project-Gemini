# Every one-split coarsening can be satisfied at once

Use the fixed companions $A=(23,25,44,46,47,70)$ and $B=(23,24,25,44,46,93)$. Split any one part into two positive real summands and then take any coarsening, including the identity. One common projected density is in [0,4] on this entire family, takes values 4 and 0 at A and B respectively, gives zero at the singleton, and is in [0,2] on every list with a part above half. It need not be nonnegative elsewhere.

## Integer certificate

On nonnegative integer lists set $P_0(T)=1+\sum_{S\subseteq T}c_S$ using the 153 nonconstant coefficients of r27_onesplit.json and counting occurrences. They have order at most three and total size at most 118. Define P to agree with this on positive lists and be zero on lists containing zero. The latter convention is used only at interpolation endpoints. Its subset expansion multiplies $P_0$ by the product of $1-1_{x=0}$ over occurrences x, so it still has total support at most 118.

The verifier builds the coarsenings recursively by inserting the next part as its own block or in any existing block. It checks $0\le 1+(-1)^{\#L}P(L)\le4$ on all 28,938 distinct positive integer rows and $|P(T)|\le1$ on the 8,239 distinct sublists with total at most 128, including 115 at 128. A zero summand either stays alone, giving score one, or is absorbed, giving an original coarsening. The 31+39 split of 70 gives zero. A floating point search suggested a support and active rows. Integer elimination recovered the coefficients. Verification uses just Python integers and rational arithmetic, with common denominator 2229371195400. The calculation concerns a specified family of lists, with no general partition-grid LP.

## A single definition on real lists

Write $s(T)$ for total length. For every T with $s(T)<127.5$, define $F(T)$ by clipping $E P(\widehat T)$ to $[-1,1]$. Here integral entries stay fixed. One fractional entry rounds to a neighboring integer with its mean preserved. Two fractional entries with integral sum round oppositely with both means preserved. For other inputs set F to zero. As usual put
$$\bar a(L)=1+(-1)^{\#L}\sum_{S\subseteq L,\ s(S)<127.5}\sum_{T\subseteq S}(-1)^{\#S-\#T}F(T).$$
On any list with a giant above half the sum is F of its complement, proving the giant bounds. Also $F(\emptyset)=1$.

On the family in question, round the two children oppositely before coarsening. If already joined, their sum is unchanged. Otherwise the law restricted to any sublist agrees with the above rounding rule, even when only one fractional part remains visible. Every low sublist rounds to total at most 128. Thus the sublist check removes the clip throughout the double sum. Move expectation outside. For each rounded list the inner sum is its subset coefficient on the rounded S. Every excluded S has rounded size at least 127, where that coefficient vanishes. Restoring these terms and inverting gives exactly $E P(\widehat L)$. Rounding retains positions including a possible zero, so parity is unchanged. The integer bounds now apply.

## Failure beyond the tested family

Split 23 into 2 and 21 and simultaneously split 46 into 1 and 45 in A. The verifier again checks the low sublists, so clipping does not interfere. The eight-part score is $-68861867105/2229371195400$. This rejects this witness under two splits. It does not exclude another witness, and the real extension does not vary the six starting coordinates.
