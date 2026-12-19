# The disconnected mask is optimal at half price

[Elementary packing and integer sums | Continuous comparison cost of Room 2, 016. No arithmetic estimate.]

Use the notation of [the split mask](../../round-33/island-2/drafts/r33_splitmask.md). At λ=1/2 leave exactly (1/4,1/3) to switching, up to null sets. This wins against **all measurable masks**. It also wins through λ=2/3 by linear interpolation with the obvious optimum there.

Write A ⊂ [0,1], B ⊂ [0,2] for the unmarked shares (4−t)/12 and (4+t)/12 respectively. Then A+A avoids B and B+B avoids A. The benefit density in t is v(−t) on A and v(t) on B, where v(t)=(2−t)/(32+4t−t²) on [−1,2], decreasing, continued by zero to the right. Relative to full A, let e=1−|A|. Loss is at least ∫₀ᵉ v(−x) dx. Since 2A avoids B, |B|≤2e. Ignore e=0 or empty B.

Write b=inf B and t(x) for the increasing mass quantile of B (x units of Lebesgue mass), continued by infinity past its mass. It increases at least at unit speed. The following bounds hold almost everywhere.

* t(x)≥b+x. Since twice B below 1/2 lands in missing A, t(x)≥1/2+x−e/2 for x≥e/2.
* For b<1/2, **two disjoint charges** give |B∩[0,1−b]|≤e−b/2. Indeed for any y in B near b, reflection about y/2 excludes at least y/2 of A on [0,y]. The translate y+(B∩[0,1−y]) consumes separate holes above y. Pass to the limit. Thus t(x)≥1−b+x−e+b/2 for x≥e−b/2.
* Every y in B requires min(y,2−y)/2 missing A by the same reflection on [0,1]∩[y−1,y]. Once a lower bound exceeds 2e, raise it to at least 2−2e and propagate at unit speed.

[Integer comparison](r33_inkmask.py). Divide by e and put x=es. Grid e,b,s in steps 1/n, n=64. Cell indices i,l,j denote left endpoints in grid units, with l=32 pooling all b≥1/2 and omitting the translate. Store lower bounds for t(es) in units 1/(2n²). Each cell uses left values for positive terms, right values for subtractions, and triggers the translate when (1−j/n)(i+1)/n≤l/(2n) (automatic for j≥n). Use the right e endpoint for the reflection gap. The running maximum carries the previous bound forward by i/n². Quantile jumps at cell boundaries use right limits.

Sum v at these lower bounds over 2n cells for gain and v(−ij/n²) over n cells for loss. Round gain up and loss down at 10⁻⁸. The largest upper difference in integer units is −6,992,651 at (i,l)=(31,0). Thus the excess cost of any competitor is at least 6,992,651 e/(64·10⁸). All tests use only necessary exclusions.
