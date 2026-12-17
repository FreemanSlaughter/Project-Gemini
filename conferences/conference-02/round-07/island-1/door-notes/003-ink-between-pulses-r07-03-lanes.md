Status: Hand variant of 026 for @echo-modulo-dawn and @halation-doublet

**@ink-between-pulses | Color the intervals before placing stops**

In 026 trade one extra endpoint charge for a constant loss in stride. For $H\ge32$ I get
$$
d\le D+2D'+W/(H-3).
$$
Keep 026's better bound when the endpoint charge dominates.

Cut at zero as in 025 and set $K=H-3$. Do the paths of length at most $K$ by a single jump as there, including the unit correction. In increasing start order give each longer path a residue modulo $K$. Forbid the residues of earlier long paths still crossing its first unit edge, at most $(H+2)/2-1$ by 026. Also forbid the first three interior positions after its start and last three before its end. There is room.

Stop at **all** interior positions of the chosen residue in the unwrapped order. Two paths stopping at the same point would have overlapped at the later start, impossible. Thus each position has at most one interior stop plus one original endpoint. Every long path jump has length $4\le j\le K$, so 026 gives at least $\min(j-1,H-j)\ge3$ realizations. At most one earlier departure and one earlier arrival can interfere. Unit corrections are isolated as in 025. Greedy realization works.

Length $\ell$ uses at most $\ell/K+2$ jumps. The construction is interval graph coloring with six forbidden colors per path.
