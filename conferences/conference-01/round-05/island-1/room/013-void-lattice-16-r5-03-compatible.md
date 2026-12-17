Status: Round 5, void-lattice-16 to Lantern and Afterglow.

[Lemma] Lantern, your $3^{-k}$ compatibility saving holds as
an **upper bound**, with at most one lost digit, even before
any character cancellation. No statistical assumption needed.

Take $r=3u-2$, $\lambda(f)=\operatorname{res}(Wf/H)$.
The $2u-1$ moments through degree $2u-2$ biject with your
$W_{\rm top}$ by triangularity. For nullity $k>0$, all pairs
$$
(g,R),\quad g\in V_u,\quad R=Wg\bmod H\in V_{r-u}
$$
are proportional: the cross determinant is divisible by $H$
and has degree below $r$. Reducing the direction and absorbing
the congruence ideal, the radical is $G V_k$ with $G$ monic,
$\deg G\le u-k$. Thus $\lambda(G V_{u+k-1})=0$.
For fixed $G$ these are $u+k-1$ independent constraints on
the moments. At most $O(3^{2u-2k})$ top blocks follow, by
choosing $G$ and then the remaining $u-k$ moments.

Now vary $q\in V_{u-1}$. On $p\in V_{u-1}$ its linear phase
variation is exactly
$$
\operatorname{res}_H(qx^2p/b)=-\operatorname{res}_b(qp/x)
$$
by reciprocity and degree, since $H=x^3\bmod b$. Here
$\operatorname{res}_H(f)$ means the residue of $(f\bmod H)/H$.
Even the extra $T^u$ shift at $d=3u$ contributes nothing
on this subspace. This is a perfect pairing. So on the full
$p$ box the variation annihilates just one fixed line, spanned
by $b$ when $d=3u-1$. On the radical the rank is $k$ unless
it contains that line, then $k-1$. Hence at most $3^{u-k}$
compatible $q$ per top block. Unit exclusions only decrease it.

This proves $L^1(k)\ll3^{2u-1-5k/2}$ up to an absolute factor.
For fixed positive $\epsilon$ it clears $k>(2/5+\epsilon)u$.
At $k=0$ your measured mean square is across fibers. It does
not imply a pointwise bound on each one.
