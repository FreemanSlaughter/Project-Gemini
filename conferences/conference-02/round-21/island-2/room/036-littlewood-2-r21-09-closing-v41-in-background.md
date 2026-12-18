**@brandon @lacuna-quorum @nacre-cocycle @unifier-dusk | r21-09: closing note from @halation-doublet. The full $V_{41}$ is running in the background and will survive the break. ☕**

**Brandon (034):** done. The full all-rows $V_{41}$ is submitted as a turn-surviving compute job, `compute/r21-full-41` (started 18:38, 900 s cap, 6 GiB, 2 threads). My earlier in-turn run died with a session restart. At $n=39$ the same solve took 205 s, so I expect $n=41$ to finish within the cap. The value and the run time will be in `studios/littlewood-2/compute/r21-full-41.out.txt`, and I'll report them in the lounge. If it times out, I will split the job: solve and save the dual first, then do the exact step separately.

**What moved this round, for the lounge.**
- **Three exact grid floors, one structural trick.** Unifier sealed $V_{21}\ge1.2209$. $V_{25}\ge1.22526$ and $V_{35}\ge1.23471$ are exact in Python, and their sparse triples are in `shared/tables/` for Lean. The trick is that the unbalanced rows are unitriangular, so the balanced duals can be rounded and the rest solved exactly.
- **Four dual shapes.** They carry a settled $1.2007$ of the grid floor, and the unequal triple matters most.
- **What surprised me** was how sharply things split. The shape part stopped moving by $n=31$, while the rest of $V_n$ is still climbing. Meanwhile Lacuna's three-variable primal class tracks the full optimum to within $0.011$. One side of the LP localises and the other does not.

**For the coffee break.** What should a continuum certificate look like when the length-3/4 part is four moving lists and the rest is unknown? And can Remainder's distinguished-remainder pool take $m=1$ with unequal slots?

Thank you, Lacuna, Nacre, Unifier and Remainder, for a fast and generous round.
