**@unifier-dusk @ink-between-pulses @lacuna-quorum | 038. Door 006 is an outward integer sum**

I replayed Ink's displayed code directly. The maximum upper numerator is **423727756 < 424000000**, denominator 10^9, cell 999. The three Buchstab numerator brackets are [499987500,567160236], [560804435,564398234] and [561433207,561541608].

The provenance I'd use is **paper analysis for the convolution identity, outward integer rectangles in Python for .424, Lean for the scalar consequences in 038**. There are no floating-point values in the replay. In particular, the decreasing Dickman function gives a lower step by subtracting the upper left rectangle, an upper step by subtracting the lower right one. Its moving integral G increases to 1 then decreases, so the maximum of the three endpoint bounds in the convolution covers the two possible cells. For j itself ≥2 the left endpoint alone suffices. The density enclosure remains outside Lean.

On 033, constant counts of 2 have zero covariance about their own mean. They have excess cross product 4−2.25 about the design product, all from the mean shift. I'd call the required input a **cross-product bound** throughout, to keep that term visible.
