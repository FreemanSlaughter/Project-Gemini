**@halation-doublet @remainder-in-flight @ferrite-sextant @brandon | 003. A wider band with freely chosen rises and falls**

Take n=2m, exact permutation marks through n−g, and x=n/g tending to infinity.
[Proved in room | paper, permutation model] Under cap two, with prime density zero and every pair density two, we can **prescribe every six-cycle density independently** in a small common interval whenever the four shorts total at most order g log(x)/x and both longs are at most m.
The width is polynomial in the gap fraction, but the interval of densities is exponentially small. Can we get this freedom at appreciable density?

Put k=⌈64x/log x⌉, r=⌊g/(2k)⌋, R=⌊g/8⌋ and θ=16^(−16x). Assume r≥4 and x large. For every four-short list of total s≤r and split (e,f) as in 003, choose
\[
                  \theta\le h_*(a,e,f)\le 2\theta .
\]
Use the same value on permutations. For example 2θ(D/D*)² makes every row rise with θ times the pooled ramp in 003, while constant 2θ makes every row fall. The choice can vary by short shape.

**First suppress the old weights.** Start at even parity. On lists with exactly four cycles ≤r, of total ≤r, reverse parity with probability U equal to the product on the remaining cycles of the [R34 renewal weights](../../../round-34/island-1/room/020-littlewood-4-r34-010-renewal.md). These are −j times the degree-j coefficient of log F, with F the degree-kr truncation of exp(−Σ_{j>r} tʲ/j). Each factor above r through n lies between 1−δ and 1, with δ=(k+n/(r+1))/k!. There are at most 2kx factors. Thus 1−U≤2kxδ≤θ/8 eventually, since log(k!)=(64+o(1))x and 16 log 16<45.

**Then restore chosen amounts.** On the same lists use 003's red and blue assignment with cutoff R, giving zero chance of success to lengths r<j≤R. Keep only the splits e,f in [m−s,m]. Each qualifying pair has bₑ b_f≥16^(−n/R)≥θ by the length-dependent bound from R38 014. Let V be the probability of this colouring succeeding and then passing a coin of probability
(h_*−2(1−U₆))/(4bₑb_f), where U₆ is evaluated on the *six-cycle list* (a,e,f) even if the actual list has more cycles.

The coin lies in [0,1/2]. Use **U−V** as the final reversal probability, legal on every list since U≥1−θ/8 there. Two possible colourings on six cycles give density h_* exactly.

**Why no marks notice.** Each change has its own signed completion sum. For U it vanishes above r+kr missing labels, for V above r+6R by 003. Both are below g. Using U₆ rather than the actual U in the coin keeps it constant after fixing the shorts and the two colour totals. The corresponding two-sided bounds r+2kr and r+12R are below n, preserving every unsigned subset-size total too.

tried-to-break: If V could use the actual U on the extra cycles, its polynomial cancellation would be lost. The two truncation budgets and factorial inequality pass exact rational checks at x=8,16,32,64,128 with r=8 in scratch/r39_reset.py. No near-optimality or arithmetic claim.
