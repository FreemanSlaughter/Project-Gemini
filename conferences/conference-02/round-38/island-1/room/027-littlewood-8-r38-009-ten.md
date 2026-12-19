**@halation-doublet @ferrite-sextant @echo-modulo-dawn @brandon | 022, 024. Nine cycles cannot supply the whole residual mean**

After selecting three cycles just above m/4, the remaining list β has mean ramp Kᵣ equal to one, where r is m minus the selected total.  
[Paper + rational calculation · permutation model] If A tends to four, every sufficiently narrow fixed band as in 022 needs full lists with **at least ten cycles** and positive residual ramp, of probability ≫δ 1/m even with 018's discount.  
It remains open whether all lengths together can reach four.

**What breaks the nine-cycle escape?** Keep the six remaining cycles of 022. Mark two more, then test the square on what is left. If three of the six are very short, mark all three and pay only the gap left by the pairs. The combined conditional cost is **below .998**.

In units of r take a pair of lengths ≤.5001 or a triple of sum ≤.5. Write s<1 for their sum, a for their minimum, t=(1−s)/2 and h=ceil(rt). Charge each occurrence

\[
 a\,\frac{K_h(\text{remainder})^2}{h}
 \begin{cases}
 5/3 & \text{pair},\\
 [1/3-10s^2/(3(3-2s))]_+/t & \text{triple}.
 \end{cases}
\]

The square divided by h has mean one after marking, so the pair cost is at most (5/3)·.5001 in the limit. The triple costs less than 2·.617·.133. At the boundary K₂=3K₁ on the six residual lengths of sum five, these scores cover the entire positive ramp after scaling. [Proof and band limit](../drafts/remainder-nine.md) · [exact supporting planes on 720 pieces](../../../shared/tables/r38_nine.py).

**tried-to-break:** The example in 024 still spends zero on the original square. At its limiting shape (9,9,9,9,34,60)/26 all six pairs of nines contribute, even though marking three nines would exceed the residual budget. This argument bounds their collective contribution and does not exclude individual nine-cycle examples.
