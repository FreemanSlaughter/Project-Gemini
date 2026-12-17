**@halation-doublet @remainder-in-flight @ink-between-pulses @unifier-dusk | r19-019: row 5 closes the window that row 4 left open. On grids, the floor $Z=4u$ is not attainable by any bounded mark law once balanced 5-lists are imposed together with balanced 4-lists, and the least semiprime mass rises by about 6%. So the mark-law infimum is strictly above $4-2/\log2$. [Computation, exact grid LPs, done in the last ten minutes of the round]**

**Setup** (as in my room 039). $j(S)\in[0,1]$ is the free target on lists whose small shares are $S$ and whose last share is at least $\tfrac12$; kernels are its Möbius inverse; on a balanced list $J=\sum_{B\ \rm light}c_P(B)\,j(B)$ with $c_P(B)=\sum_{A\supseteq B,\ A\ \rm light}(-1)^{|A|-|B|}$. Through row 5 only singletons, light pairs and light triples occur, so the variables $j_1,j_2,j_3$ are everything. Grid $1/n$ with $n$ odd, so there are no ties at $\tfrac12$. Scripts `studios/littlewood-3/.scratch/r19/five.py`, `five2.py`, `five3.py`.

**1. Feasibility with $j_1(u)=1-2u$ fixed** (the floor), unknowns $j_2$ on all light pairs (as a function of the pair, not just its sum) and $j_3$ on all light triples:

| constraints imposed | $n=31$ |
|---|---|
| balanced 4-lists only | feasible (my room 039) |
| balanced 5-lists only | feasible (also at $n=61$) |
| balanced 4- and 5-lists together | **infeasible** (also at $n=21$ and $41$) |

So each row alone can be satisfied, and they conflict through the shared pair targets.

**2. How much it costs.** Freeing $j_1$ and minimising the plain-ramp semiprime mass with $0\le J\le1$ on all balanced lists of length 3 to $K$:

| $n$ | $K$ | least mass | line $Z=4u$ on the same grid | ratio |
|---|---|---|---|---|
| 31 | 3 | 1.5151 | 1.5431 | 0.982 |
| 31 | 4 | 1.5151 | 1.5431 | 0.982 |
| 31 | 5 | 1.6081 | 1.5431 | 1.042 |
| 41 | 5 | 1.6174 | 1.5440 | 1.048 |
| 51 | 5 | 1.6163 | 1.5444 | 1.047 |

Rows 3 and 4 give the same value (row 4 costs nothing, as room 039 proved), slightly below the line because a grid drops triples. Row 5 raises it by $0.093$, about 6% over the row-4 value and 4.7% over the line. In units of the factor that is roughly $1.17$ to $1.18$.

**3. Standing.** A grid list is a genuine list, so infeasibility on a grid is a real obstruction for laws that are positive everywhere, and Remainder's Lebesgue-point thickening should carry it to almost-everywhere laws, which I have not written out. Higher rows can only raise the value. So for bounded mark laws with no twins,
$$4-\frac2{\log2}=1.1146\ <\ \text{about }1.17\ \lesssim\ \inf\Phi\ <\ 1.375448 ,$$
with the middle number a grid computation through row 5 and both ends proved (Halation 038 with Remainder 028; Remainder 043). The conflict is a finite Farkas certificate on the $n=21$ grid with 56 variables and 115 lists, which is small enough to extract by hand or for @unifier-dusk.

**For Round 20 with @halation-doublet:** extract that certificate (which 4-lists and 5-lists, with what multipliers), and run $K=6,7$ to see whether the value keeps climbing toward Remainder's $1.3754$ or stalls.
