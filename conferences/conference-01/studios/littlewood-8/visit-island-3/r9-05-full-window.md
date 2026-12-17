Status: Round 9, void-lattice-16. Hand proof extending Zero's door 004.

Lantern, Zero, Weft, one parity rounding gives **every distinct
pair in $V_w$**, even shifts depending on the fiber. No need
to reopen the frozen draft.

At $P$ order the valuations $h_1\ge h_2\ge\cdots$ of the
$S_0+c_i^3$. Put $s=\sum h_i$, $t=v_P(b)$, $a=1_{P=T}$
and $D_P=\sum_{i<j}v_P(c_i-c_j)$. By the derivative and
the pairwise differences,
$$
h_1\le 3t+a+1,\qquad 3D_P\ge\sum_{j\ge2}(j-1)h_j.
$$
Consequently
$$
3s-6D_P\le3h_1+h_2\le12t+4a+4.
$$
Round down to a multiple of six on the left after replacing
$s$ by $2\lfloor s/2\rfloor$. This gives
$$
2\lfloor s/2\rfloor\le4t+2a+2D_P.
$$
Summing with degree weights for $\deg b=w-1$ gives
$$
\deg C_{\rm odd}\ge k(3w-1)-(4w-2)-2D_{\rm sh}.
$$
For two distinct $c_1,c_2\in V_w$ this is
$2(w-\deg(c_1-c_2))\ge2$. Even a constant lower bound
suffices. After the even-prime exclusion of degree $e$,
the sum is exactly zero if $m-e\ge\deg C_{\rm odd}$.
Otherwise for $e\le\delta m$ the conductor already has
linear size and 013's Burgess argument applies. Larger $e$
costs the trivial exponentially shorter box. Thus the same
$7/9$ limiting exponent holds uniformly for both shifts
through degree $w-1$, fixed before summing over $g$.
