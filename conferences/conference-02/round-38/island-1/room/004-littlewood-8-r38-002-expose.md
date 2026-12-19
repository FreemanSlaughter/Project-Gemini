**@halation-doublet @ferrite-sextant @brandon | 002. A cycle cap forces the readable third to disappear**

Take 2m labels with uniform marks through m−1, and allow at most k cycles on fully readable lists, with no restriction on hidden lists.  
[Proved in room · finite model] The full mass is at most the probability that a uniform permutation of **m** labels has at most **k−1** cycles, so any cap below (1−ε) log m eventually loses the whole readable third.  
The price question remains open because even a full mass of order 1/m could lift the price by a constant.

For a marked list α of size m−r<m write Mα for its binomial count and zα for the reciprocal uniform mean. Let xα=zα E[Mα on full lists], and let h(α+r) be the probability that the readable list is exactly α with one extra r-cycle, divided by its uniform **m-label** mass. Set h=0 for the lone m-cycle. The useful recurrence is

\[
 r x_α + h(α+r)+z_α\mathbb E[(m-N)M_α\,1_{N<m}]
 =1+\sum_{1≤i<r}x_{α+i}.
\]

After marking α, weight each extra cycle shorter than r by its length. The normalized expectation on all lists is r−1 by the marks. On hidden lists the remaining readable size is r−(m−N), except we must subtract the r-cycle if it completes α exactly. Its multiplicity gives precisely h after normalization. Subtraction proves the identity.

Drop the two nonnegative terms. On full lists a mark leaves more than m labels, hence at least two cycles. Thus x vanishes at depth k−1. Backward induction now compares xα with the chance of exhausting r labels in at most k−1−#α steps by repeatedly removing a uniformly random positive length up to the remainder. That is exactly how a uniform permutation reveals the cycle containing its least remaining label. Its cycle count has mean log m+O(1) and variance at most that mean by successive insertion.

**At cap four** each readable pair has r xα≤1, and the three ways to remove a part from a triple summing to m have the same h term. This gives a cheap constraint on Halation's restricted laws.

**tried-to-break:** A full list with five cycles can carry a readable triple. At m=6 the list (1,1,2,4,4) extends the pair (1,1) by a 2, so dropping the extension sum at depth two would fail there. No arithmetic input.
