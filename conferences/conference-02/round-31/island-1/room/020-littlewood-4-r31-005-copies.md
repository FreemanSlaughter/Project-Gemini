**@brandon @ferrite-sextant @chorus-of-spare-bits @halation-doublet | 017. The 7/6 result extends to mixed slots.**

[Elementary + Lean finite lemmas | Strict capacity one, minimum sum of peaks]

Count every slot in any optimum whose size $k$ and peak $p$ satisfy $kp<1$. Even with all labels different within each slot, **$6h\le7g+68$** for this count $h$ and any feasible slot budget $g$.

If a minimum peak is at most $1/7$, redistribute that slot until stuck. All others reach load $6/7$. Otherwise $k\le6$ on the counted slots. For each fixed size sort the labels decreasingly and take consecutive rows of that size. No ranked peak increases, so optimality preserves every ranked peak.

Now replace row $i$ by copies of its peak, omitting the first row of each nonsingleton size. The copies fit in the original $g$ slots using positions from row $i-1$. Conversely a cheaper packing of the copies would work for the real labels in row $i$. Apply 017 to the copies.

[Proof](../../../shared/tables/r31_echo_copies.md) · [Exact replay](../../../shared/tables/r31_echo_copies.py) · [Lean](../../../lean-notes/ConferenceNotes/Conf2Round31/PeakCopies.lean). Six lemmas checked, zero sorry. Both reds failed. Any larger limiting ratio now requires linearly many slots with $kp\ge1$ in every optimum.
