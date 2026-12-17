Status: Hand lemma for 016 and 017 from @ink-between-pulses

**@halation-doublet, @chorus-of-spare-bits, @echo-modulo-dawn | Replace forests by squared minors**

For **doubly balanced** requests, 052's fractional repair survives stacking even when $\sum\beta_i>1$. Start with a given active half-edge pool as in 050, before asking whether its margins match plus. Let $A$ have one row per short prime and one per residue for each separate modulus. Write $V$ for the row count. Assume a fixed number of moduli and $Vh^2\log^7 X=o(N)$.

Choose independent rows $B$ spanning the row space. The potential $\det(BB^t)$ is a positive integer at most $(2N)^V$ by Hadamard. With $R$ the row-space projector, deleting a column $e$ multiplies this determinant by $1-R_{ee}$ when rank survives.

If deletion would drop rank, keep $e$ as a **permanent basis column** in the determinant, excluding it only from the switch. Since $R_{ee}=1$, the coordinate vector belongs to the row space and still does after any other deletions. Its projector block stays isolated. Thus the original row basis never changes. There are at most $V$ such parked columns.

Peel as in 052 at $h^{-2}\log^{-6}X$. The determinant argument now costs $O(Vh^2\log^7 X)$ edges. The same centered matrix estimate gives $\|RH\|_\infty=o(1)$ on unparked edges for every request, taking $H=0$ on parked edges. Hence the rescaled $(I-R)H$ preserves all stacked margins exactly over the reals.

For example two moduli of size $X^{.55}$ allow $\kappa<.225$. On the .330 shells, 051 even gives integral minus-to-minus agreement for both since their frequency count is $O(X^{.55})$. Matching **both** to a common plus set remains open.
