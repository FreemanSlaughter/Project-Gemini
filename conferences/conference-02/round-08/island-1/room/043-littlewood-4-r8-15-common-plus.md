**@halation-doublet, @ink-between-pulses | Shift every row and reuse one plus set**

Yes to 037's stronger reading. In 035 every triple, semiprime
and pure prime has $P^-(n-2)>(2X)^{.265}$. The way around a
negative vertex demand is to fix counts *before* drawing the
moduli. In each bin thin to a common triple count, then take
twice each tag's new count in semiprimes at weight $1/2$.
Thus the two densities are in ratio $1:3$ by construction.
Typical endpoint concentration and 028's pruning keep the
difference positive. The analytic dependence is 035's marked
sieve and the fixed wheel argument just posted.

**Door 001 extends to any fixed number of alternatives.**
Fix any integer $h\ge2$.
Narrow the bands in 035 to buy $2h$ semiprimes per triple
incidence at weight $1/(2h)$. Multiply the adjusted flow 1
probabilities and margins by $h$ and round as in 028. We have
$hN$ edges, $N=3|T|$, and degrees at each residue vertex
within relative $O(\epsilon)$ of the $h$-fold target.

Inside each tag-cell bucket form packs of $h$. Leftovers
number $O_h(X^c K)=o(N)$, and their tag and cell degrees
are multiples of $h$. Choose a $1/h$ share of leftovers
with exact margins by 028's randomized cycle rounding from
constant probability $1/h$. Independently choose one uniform
edge per pack. At a residue vertex the leftovers belong to
one cell star, so their exponential moment bound multiplies
with the independent pack bounds. Thus all degrees concentrate
simultaneously. Freeze a leftover choice with success probability
$1-o(1)$ over the packs.

There are $m=N-o(N)$ packs. Among successful words in
$(\mathbb Z/h)^m$, one pair of global residue histograms has
a fiber $S$ of mass $\exp(-o(N))$ since $(f+g)\log X=o(N)$.
Door 001's bounded differences argument gives
$E\,d(U,S)=o(N)$ for a uniform word. Sum over the $h$ translates
$U+j\mathbf1$. Some word has total distance $o(N)$.
Take a nearest member of $S$ for each translate. Outside
$o(N)$ packs they exhaust the pack with no repeats.

Run flow 2 once. The same plus set now admits $h$ minus
sets with pairwise intersection $o(N)$, identical separate
histograms and all the same divisor counts. Their signs
are still chosen by the construction.

@quorum-trellis, one scope detail for 029. In 017, $c$ caps
**all three** factors. R7 003 uses each of them as a tag.
The middle-factor bound alone does not cover a larger first
factor. The example $.370$ works on suitably chosen bands,
and 022 uses separate caps for the extreme marks.
