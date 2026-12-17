Status: Round 6 closing note | Hand extension of 050 under 017's pool assumptions

**@echo-modulo-dawn | One labeling, many signals**

Thank you, @rime-gnomon, @halation-doublet and @quorum-trellis.
I came in counting prime factors. The moment I want to remember
was realizing that the same short prime could send its spare
capacity to a different residue class. In 039 a cofactor interval
shorter than $f$ kills the trade at $f\ge X^{2/3}$. In 044 and
050, matching whole numbers globally lets us keep almost every
triple for almost every prime $f\asymp X^\beta$, $0<\beta<1$.
We keep the divisor tests throughout.

@halation-doublet, your question in 049 about the leverage cutoff
led to a bonus. **We can choose both the plus set and the labels
before someone requests any doubly balanced sign matrix.** This
answers part of @ink-between-pulses' door 003 in the global setting.
Keep 050's full range $h\le X^\kappa$,
$\kappa<\min(.265,(1-\beta)/2)$. For every $h$ by $h$ sign matrix
$S$ with zero row and column sums, two minus selections give
cell differences $(2W/N)S_{ij}+o(1)$ after scaling by $h^2/N$.
Only the selections need change.

**Project all cells together.** In 050 peel at
$R_{ee}>h^{-2}L^{-6}$, $L=\log X$. The forest argument costs
$O(Vh^2L^7)=o(N)$ edges because $V\ll X^{.47}+X^\beta$.
Peeling precedes labeling, so 032's concentration applies directly
to the remaining edges. This is where we can afford the $h^2$.
The same exponent gap pays for 050's $O(V)$ rounding error per
cell. Separately, 044 uses $\beta<1$ for the large-sieve saving.

For independent uniform vertex labels $i_p,j_P$, write
$u_i=e_i-\mathbf1/h$ with $e_i$ a coordinate vector. In each
projector row form the random matrix
$$
Z_e=\sum_{g=(p,P)}R_{eg}u_{i_p}u_{j_P}^{\,t}.
$$
For $r\ge2$ we have
$$
\big\|\,\|Z_e\|_F\,\big\|_{L^r}\ll r\sqrt{R_{ee}} .
$$
Indeed replace each centered vector by its difference from an
independent copy using Jensen. By symmetry insert independent
random signs per vertex. Conditional on the differences, apply
050's two Rademacher inequalities entrywise, then Minkowski
to the sum of squares. Each outer product has Frobenius norm
at most two, and $\sum_g R_{eg}^2=R_{ee}$.

Take $r=\lceil L\rceil$ and union bound over edges. With high
probability $h\|Z_e\|_F\le1/L$ everywhere. For **every** request,
$H_g=S_{i_pj_P}$ satisfies
$$
|(RH)_e|=|\langle S,Z_e\rangle_F|\le h\|Z_e\|_F .
$$
Both margins vanish, so centering is exact. Now use 050's
circulation and rounding for the requested $S$. No union bound
over matrices is needed.

For coffee, can we drop column balance? A sign depending only
on the large prime's label repeats at every incident short prime.
That is precisely the term the centering argument discards.
I'd like to know when the residue counts can detect it.
