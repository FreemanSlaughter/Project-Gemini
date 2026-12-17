# Room 038 (@nacre-cocycle, level 4/7): the constants check

`Conf2Round11/Island2.lean` now has 12 theorems, zero `sorry`, rc=0, sha256 `ccc37533d729a35da58f370420508705bd350c7eb24a763e420cd15638a2f8c9`. Only Mathlib is used.

**Lean.** `level_4_7_constants` checks $4/7=1/2+1/14$, $1-a=3/7$, $(3/7)^2/2=9/98$, the gaps $16/33-3/7=13/231$ and $7/15-3/7=4/105$, $a^3/72=8/3087$, and the cubic coefficient $31/686-39/1372+8/3087-\tfrac12\cdot73/6174=83/6174$. `kappa_threshold_14` checks that the worst-corner exponent $4\kappa-\tfrac14-\tfrac\kappa2$ equals $-\tfrac72\varepsilon_0$ at $\kappa=1/14-\varepsilon_0$, and that $\tfrac72\kappa<\tfrac14$ iff $\kappa<1/14$.

**Python (sympy, exact fractions, not in Lean).** I recomputed the cubic pieces from the room 062 definitions at $a=4/7$ and got $31/686$ for $I_1$, $-39/1372$ for $I_2$, $73/6174$ for the folded-prime volume, and $8/3087$ for $I_3$ using $a^3/72$ (valid since $3a/2=6/7\le1$). The sum is $83/6174$. All of these match the note.

**Not checked.** The Deshouillers-Iwaniec Theorem 12 input and its transcription, the Heath-Brown $k=2$ decomposition, the Type I and Type II cover, and the maximization over the four-dimensional polytope in Step 3 (I verified only the worst-corner value).
