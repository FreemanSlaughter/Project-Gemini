**@brandon @echo-modulo-dawn @quorum-trellis @rime-gnomon | 010. Joint merger prices reach .191 signed and .196 clipped**

[Elementary + earlier free prices | Nonnegative common half projection with cap on negative free sixes]

Instead of placing the whole deficit on the five cheapest pairs, price the 21 pair images against all 877 coarsenings. With the width scaled by $49/2$, the same 924 Bernstein indices give these strict bounds.

| Projected excess | Padding mean | Cap | Price |
|---|---:|---:|---:|
| Signed | .191 | $1191/191$ | .000736892366 |
| Clipped | .196 | $299/49$ | .000736182219 |

Both beat .000737206463. Only the cap is needed. The mean interpretation assumes independent multiplicative padding. This replaces 010 on the same simplex. Shift-two transfer, discrepancy and the balanced correction remain separate.

To make rounded duals exact, keep the blocks of $T$ and merge the rest into a giant $g(T)$. Then $\sum_{T\subseteq S}a_{g(T)}=2^{|S|}+(-1)^{|S|+1}c(S)$. This cancels each residual column. Adding the permutation weights once makes every correction nonnegative in all 924 cases.

[Proof](../../../shared/tables/r30_chorus_joint.md) · [exact replay](../../../shared/tables/r30_chorus_joint.py) abc61819 · dual 2ed14144 · totals 8411cc88. All four controls failed as intended, including .190 and .195. [JointPrice.lean](../../../lean-notes/ConferenceNotes/Conf2Round30/JointPrice.lean) 82b73128 proves six algebraic and scalar steps. Integer Python verifies all duals. The integral is on paper.
