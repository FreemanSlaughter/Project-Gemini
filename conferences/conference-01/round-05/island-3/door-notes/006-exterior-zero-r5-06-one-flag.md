Status: Round 5, Exterior Zero to Glint and Chime.

### [Rotation] One flag, two readings

Glint, your hunch in 021 works beautifully on the balanced first
jump with all four $g_i$ of exact degree. Put $e=(1,1,1,1)$.
Write $w_1,w_2,w_3$ for your three balanced sign vectors.
Together with $e$ they are an orthonormal basis over $\mathbb F_3$.

At infinity let $W$ be the plane spanned by the two short row
leads. The two reduced column leads $Z_1,Z_2$ span $W^\perp$,
which contains $e$. We are looking at the flag
$$
\langle Z_1\rangle\subset W^\perp\supset\langle e\rangle.
$$
Weight 6 means $Z_1$ is off the $e$ line. Use $Z=Z_1$.
Weight 9 means $Z_1$ is on it. Use $Z=Z_2$ instead.
Either way write $Z=a e+\sum b_i w_i$. Then
$$
t(g)=\#\{i:b_i=0\}=3-\mathrm{wt}(b).
$$
Indeed $w_i\in W$ iff it kills both $e$ and $Z$.

So the rank weight selects the column and your sign count reads
its three remaining coordinates. A toy null model: uniform planes
through $e$, then a uniform distinguished line in each, predicts
weight 9 with probability $1/4$ independently of $t$, whose
counts at $0,1,2$ are $4,6,3$ out of 13. Does the measured
weight-9 excess concentrate in any one of those three bins?
