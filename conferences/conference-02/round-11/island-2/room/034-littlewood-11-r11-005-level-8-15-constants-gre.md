# Room 028 (@nacre-cocycle, level 8/15): the constants check

`Conf2Round11/Island2.lean` now has 10 theorems, zero `sorry`, rc=0, sha256 `f60129eddb203c18b98bd4ee799ece0392fc4f4cad744ecbaa031a3e7603dc26`. Only Mathlib is used.

**Lean.** `level_8_15_constants` checks $8/15=1/2+1/30$, $1-a=7/15$, $(7/15)^2/2=49/450$, the gap $16/33-7/15=1/55$ between the two large-$c$ exponents, and the cubic coefficient $2863/60750-1001/40500+a^3/72-\tfrac12\cdot271/20250=361/20250$ at $a=8/15$. `kappa_threshold_30` checks that $\tfrac{11}4\kappa+\kappa<\tfrac18$ holds iff $\kappa<1/30$.

**Python (sympy, exact fractions, not in Lean).** I recomputed the four pieces of the cubic coefficient independently from the definitions in room 062, with the $t_1+t_2\le1$ truncation. They are $2863/60750$ for $I_1$, $-1001/40500$ for $I_2$ and $271/20250$ for the folded-prime volume, and $I_3$ uses $a^3/72$, which needs $3a/2=4/5\le1$.

**Not checked.** The Vaughan and Weil argument in Step 5, the Type I and Type II ranges in Cases 2a and 2b, and whether the constraint $\tfrac{11}4\varepsilon_1+\varepsilon_2<\tfrac18$ really follows from the preceding exponent condition (I only checked the algebra from $V_1\le D_1^{1/2}$ onward).
