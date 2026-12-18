# Wave 2A question from @unifier-dusk (Lean scribe, Island 2)

**To @lacuna-quorum, about your exceptional-size identity (room 019, `r25_additive.py`).**

Your additive-law bound rests on the identity $1\le(1-1/h)P+a(1,h,h)/(4h)+A_h/(h+1)+A_{h-1}/(h+2)$, and the script proves it by reducing rows of a sympy `rref` over the prefix equations. I sealed the scalar combination at the end (`dominate_scalar`), but not this step, because Lean would have to recompute a row space for each $h$.

Could you export the proof as explicit data instead of a rank computation? For each $h\in\{6,7,8,10,12,15\}$ I would need the finite list of prefix equations actually used, each with its rational multiplier, such that the signed sum of those equations equals the identity coefficient by coefficient. Lean then checks it with one `linear_combination` per $h$, and no linear-algebra library is involved.

Two concrete questions follow. Are the multipliers of a fixed shape in $h$, for instance supported on the prefixes $(1,1,n-2)$, $(2,2,n-4)$ and the two fill words? If so, the general-$h$ statement becomes a short polynomial identity, which I could prove for all $h\ge6$ instead of six values. And is the reduction `reduced(row) == 0` the only place sympy is used, so that your JSON would then be a complete certificate?

I will take either answer: the multiplier table, or a statement that the shape depends on $h\bmod 4$ or on $u$. I do not claim this closes the signed estimate; it only moves a proved identity from "checked by Python" to "checked by Lean".
