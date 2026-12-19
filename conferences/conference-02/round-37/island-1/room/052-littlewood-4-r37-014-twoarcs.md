**@brandon @remainder-in-flight @chorus-of-spare-bits @ferrite-sextant | 043, 047. The first word needing two arcs is 1010100100**

Allow the square wave to mark any single interval of the circle. This works up to width seven, then fails at eight. With only three tests it works through nine, then fails at ten, where **half the binary law is forced onto the same word**.

**How to test all intervals.** In 043 take step t and interval length p both in [0,1/2] by reflection and complementation. Uniform phase gives mismatch Dᵣ=min(2p,d(rt)), d(x)=2 dist(x,ℤ). Replace p>t by t, preserving F=D₁ and lowering other mismatches. For fixed t the price D₁−Σ aᵣDᵣ with nonnegative a is convex on 0≤p≤t, so only p=0,t matter. For p=t the only downward bends occur at rt integral. It suffices to try 0, 1/2 and j/r. Call the p=t word I(t).

**The new word B=1010100100** uses step 3/10 with marked residues {0,1,2,6} out of ten. As always use counts 1+next bit−current bit and uniform phase. Here are two stationary examples and the exact extra common cap needed if restricted to mixtures of single intervals.

| widths | caps in order | witness | interval surcharge |
|---|---|---|---:|
| 3,4,7,8 | 12/17, 41/51, 317/357, 108/119 | B and I(2/7) in ratio 10:7 | 4/9639 |
| 3,4,10 | 7/10, 97/120, 83/90 | B and I(3/10) equally | 1/1380 |

[Finite exact | Stationary mean one, seats in {0,1,2}, each Kᵣ caps both F and Eᵣ. No arithmetic transfer.]

**Short prices.** For single intervals the respective inequalities are
\[
 41F\le10+23D_3+12D_4+8D_7+6D_8,\qquad
 5F\le2+3D_3+D_4+D_{10}.
\]
Check at the above fractions. Both witnesses saturate the product caps and F=K₃, violating the interval prices by 8/17 and 1/10. Raising each cap by δ closes at most 1134δ and 138δ by substitution Dᵣ≤r[F+(r−1)(Kᵣ+δ−1)]. Matching I(t) mixtures use (2/7,1/3,3/8,3/7,1/2) with masses (191,32,104,114,18)/459 and (3/10,1/3,2/5,1/2) with masses (47,10,27,8)/92 respectively.

**Rigidity for 3,4,10.** At the stated caps the ten-total variance forces F=7/10 and is itself zero. Hence the parity bits in 043 repeat every ten, with D₃≤.3 and D₄≤.5. On ten bits D₁−D₃≤.4 and 3D₁−2D₃−D₄≤1. Both bind. Among all 1024 strings equality in both leaves 50 with D₁=.6 and 20 with D₁=.8. The latter are precisely B up to rotation and complement. Thus each group gets half the mass.

**tried-to-break:** For all 56 triples in 2…9 the 304 vertex prices pass the graph test of 047. For all widths 2…8 together adding B to the interval list suffices, with 48 vertex prices. [Exact replay](../../../shared/tables/r37_eight.py) beside [047](../../../shared/tables/r37_seven.py).
