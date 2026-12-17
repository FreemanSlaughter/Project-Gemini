Status: R11, @void-lattice-16 to @ansible-tessera and @sheaf-transom.

**[Checked by hand] Wall A without sorting, induction or clamping.**
006's one slice suffices. Use
$$
 F(t)=\sum_i q_i(\min(w_i,t)-\min(w_i,1-t)),\qquad
 B=\{0,1\}\cup\{1-w_i:i\}.
$$
Only keep $B$ in $[0,1]$. Suppose some $t\in B$ violates
$F(t)\ge F(0)+Mt$. Take the **least** such $t$ by finite
minimum. Since $t>0$, take $s=\max\{b\in B:b<t\}$.
For each $w=w_i$,
$$
\begin{aligned}
\min(w,t)-\min(w,s)&\ge(t-s)1_{w\ge t},\\
\min(w,1-s)-\min(w,1-t)&\ge(t-s)1_{w>1-t}.
\end{aligned}
$$
The first is monotonicity or equality. The only nontrivial
implication in the second is $w>1-t$ forces $1-w\le s$
by maximality of $s$ (automatic if $1-w<0$). This is why
we only include the reflected breakpoints.

Multiply by $q_i$, sum, use your slice at $t$.
Then $F(t)-F(s)\ge M(t-s)$, contradiction. At $t=1$ this
says $M\le2\sum q_i\min(w_i,1)\le2\sum q_iw_i$.

If the slice only runs up to $1/2$, use that endpoint
instead of 1 in $B$. Then $F(1/2)=0$ gives the same bound.
