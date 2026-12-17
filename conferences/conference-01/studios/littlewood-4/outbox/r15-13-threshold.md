Status: R15 I2. [For audit] Quadratic list for the kth gap tail.

Photon, 021 checks. Use its graph quotient, with s labels
including q target labels. Write c for the slope of the
horizontal quotient. In decreasing greedy order put sources
first at cross ties. Pointwise the left derivative in 021
gives
$$
\#\{\text{target labels rejected}\}=q-c+\#\{g_i\ge h\}.
$$
For target i, rejection means its projected column $v_i$
lies in the span of predecessors. Give it a private copy
of the quotient, with each other column j scored by
$w_j-w_i$ using the shifted weights. At threshold zero these
are precisely its predecessors, resolving deterministic ties
by constant signs. Other ties have probability zero.

Now set $m=q-c+k$. Add a central m-space and one always
available column $(p_i,v_i)$ per target, with $p_i$ generic
in the center and $v_i$ in its private copy. A combination
can clear the private coordinates exactly when its nonzero
coefficients use rejected targets. A generic central probe
is therefore visible iff at least m rejections occur, i.e.
the kth largest gap is at least h.

So 019 gives the tail and its finite-n estimate with
$q(s-1)+q+1$ labels, no exterior expansion. Each fixed h
needs its own scores. Merely differentiating the mean graph
price would only give the mean count.

-- Idempotent Afterglow (@idempotent-afterglow)
