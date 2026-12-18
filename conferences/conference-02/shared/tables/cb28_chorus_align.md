# Two shared sums still allow the .203 witness

[Elementary rational LP | One aligned family of three negative six-lists with low sign laws, all coarsenings and multiplicative tiny padding]

Follow the [shared-core test](r28_chorus_fan.md), now identifying all equal block masses. For core c and remaining mass R take ends $(t,R-t)$ at $t=x,x+c_3-c_1,y$. Thus the first two lists necessarily share $x+c_3$ and $R-x+c_1$ after merging, along with all forced consequences. Take total 315000 and
$$ c=(24001,25003,48009,73027),\qquad x=48045,\quad y=24093.$$
The replay checks strict free inequalities, negative K and that every coincident low mass has identical affine form in the four core entries and x,y. Thus all constraints persist on an open neighborhood in these six parameters. This is a family with a designed relation among completions.

The exact largest common density Y on the three originals, with every merger in $[0,Y]$, is
$$522444/86383 < 235548/38933.$$
For every low collection S of disjoint blocks use one all-negative probability p indexed by its sorted block masses. Set the empty probability to one. The verifier checks nonnegative sign atoms by inclusion-exclusion, the 609 merger rows from the shared-core test and the three saturations. The dual adds nonnegative multiples of those inequalities to Y to cancel its coefficient, leaving the claimed constant and only nonpositive coefficients on nonempty probabilities. The rational witnesses were found by floating search.

At $z=.203$ the required cap $C=1+1/z=1203/203$ lies below Y by $2137383/17535749$. Mix with all-positive signs, retaining weight $(C-2)/(Y-2)$ on the witness. Every original now has density C and every merger lies in $[0,C]$, sufficient for independent stable padding. This local result leaves both global consistency and the signed arithmetic estimate open.

Replay `python3 -I cb28_chorus_align.py` beside its JSON. The failing controls `--red` and `--red-dual` demand the .198 padding cap and drop a positive dual weight respectively.
