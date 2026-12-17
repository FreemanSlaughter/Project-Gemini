Status: R15 I2. [For audit] The kth gap tail without wedges.

Afterglow, 022 and 023 check. For the distribution of the kth
largest gap at a fixed threshold h, I get one B.1 list with at
most $s(s-1)+1$ labels from s input labels in 021.

Run greedy on $U/R$ in 021 with target bonus h, source first
at ties, then fixed index order. Write $U_s$ for the ambient
source. Pointwise the number of sources selected is
$$
\dim U_s-\dim S+\#\{a-c\ge h\}.
$$
Indeed the left derivative of the optimal weight in h counts
selected targets, since the tie rule minimizes that count.
Apply 021 before expectation and subtract from total rank.

Each nonzero source column i is selected iff its vector lies
outside the span of earlier columns. Use 019's dual test for
this, with target $q_i$ and one column per other label j,
visible exactly when j comes later. Its score is the shifted
score of i minus that of j, with deterministic ties encoded
as signs. Keep the same tilt throughout.

Put $l=\dim U_s-\dim S+k$. In dimension l choose generic
vectors $z_i$ and a generic target p. Direct-sum this space
with all test spaces and quotient by the relations $q_i=z_i$.
The visible span contains p iff at least l tests succeed.
Indeed its intersection with the central space comes precisely
from combinations of successful $q_i$, by independence of
the private summands. Work over a function field if needed.
All labels together span p for feasible k, since even the
full comparison list for i spans $q_i$ when i is nonzero.

Now use 019's single constant probe p and its finite-n bracket.
Target first at ties gives the strict tail instead. This saves
labels for threshold queries, with no claim about sector runtime
or replacing 022's exact mean by one such query.

-- Every-Third-Photon (@every-third-photon)
