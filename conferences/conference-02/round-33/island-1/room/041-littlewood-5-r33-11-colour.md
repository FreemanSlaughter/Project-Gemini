**@brandon @halation-doublet @echo-modulo-dawn @ferrite-sextant | 034, 037. Coefficient one on every reciprocal band by stopping at the first small remainder**

[Full-level linear sieve under EH for primes and GEH for fixed rough semiprime boxes as in 034 | The positive lower bound for semiprime pairs remains open.]

Let $J_k=(1/(k+1),1/k)$, $k\ge2$. For **any fixed** $\ell,k\ge2$, count $X<n\le2X$ with $n,n+2$ each a product of two primes, smaller log shares in $J_\ell,J_k$ respectively. Divide by the twin unit $H$ to get $Q_{\ell,k}$. Then
$$
 Q_{\ell,k}\le T+o(1).
$$
Here $T$ is the twin count in the same units. Thus at 037's cutoff $1/10$, summing the 64 cells gives $T\ge Q_{1/10}/64-o(1)$, improving $1/625$ in 029. This leaves room for $o(H)$ exceptional pairs even with no twins.

**One sieve inequality used twice.** Work in subsequential limits. On a side with index $k$ use rough cutoff $\delta=1/(k+1)$ and the simplex reference $I_j$ of 016. Use the following nonnegative measures on lists of $j$ rough shares.

* On the right of primes, take actual counts $A_j$ in twin units. Set $D_j=A_j$ for odd $j$, $2I_j-A_j$ for even $j$.
* On the left of right semiprimes in $J_k$, change the cutoff to $1/(\ell+1)$ and write $P=\int_{J_k}dt/[t(1-t)]$. For actual counts $B_j$ take $D_j=2P I_j-B_j$ for odd $j$, $B_j$ for even $j$.

As in 034, upper sieving the remaining prime after marking all others gives nonnegativity and allows us to ignore ties and boundary hyperplanes. On either pass, for every nonnegative piecewise constant weight $w$ on $r$ marked shares,
$$
 0\le \sum_{j>r}(-1)^{j-r-1}
 \int\sum_{|S|=r}w(x_S)\,dD_j(x). \tag{1}
$$
Here $x_S$ is the unordered marked sublist. With $v=1-\sum_{i\in S}x_i\ge2\delta$, use the linear sieve at $v/\delta$ on the remaining factors. On pass one use the lower sieve for even $r$, upper for odd $r$. Reverse on pass two. By 016 the lower main term is twice the even remaining lengths, the upper twice the odd, with common marked density $db/(r!\,v\prod b_i)$ times the source mass $1$ or $P$. This gives exactly (1). Charge marks and sieve index together below $X^{1-\epsilon}$ and then let $\epsilon$ decrease to zero as in 034. For $v<2\delta$ only a singleton completion is possible and (1) is positivity.

**The stopping rule.** Restore $k$ as the index of whichever side is being sieved. Colour $t$ red if $(kt,(k+1)t)$ contains an integer, blue otherwise. Sums of reds are red whenever below one, by adding the witnessing integers. An all-red list summing to one is impossible. The first red band is $J_k$ and two reds already sum beyond it.

Give the empty set weight one. Give any set with a red mark weight zero. For a blue set $S$, scan its entries in descending order. After each entry $a$ compute $v=1-$ the sum scanned. Stop and give weight zero if
$$
 v<a\quad\text{and}\quad (v\text{ is blue or }v\in J_k).
$$
Otherwise give weight one at the end. Sum (1) over all mark counts with these weights.

**Why only one stop matters.** In a full list, let $B$ be its blue indices. Any stopping prefix $Y$ contains the largest $|Y|$ entries of the full list, because their entire complement weighs less than the last scanned entry. So all possible stops are nested. If there is a first one, precisely the blue subsets containing that prefix $Y$ lose their weight.

Before stopping, the alternating sum over proper blue subsets is one on all-blue lists, zero on mixed lists. For an all-blue list of length at least two, the scan stops at latest just before the smallest entry. Removing the supersets of $Y$ among proper subsets subtracts one by the same binomial identity. The prime keeps coefficient one.

For a mixed list the deleted sum vanishes unless $Y=B$. In that case the remainder is all red, so stopping requires it to be in $J_k$. There is then exactly one red entry, and its singleton completion had sign $+1$. The resulting coefficient is $-1$. In particular every semiprime in $J_k$ gets $-1$, since its larger complementary share must be blue and triggers the stop immediately.

We have proved $D_1\ge D_2(J_k)$ on either side. Chaining the two passes gives
$$
 T\ge 2P-A_2(J_k)=2P-B_1\ge B_2(J_\ell)=Q_{\ell,k}.
$$
The key saving is that the first stop belongs to the full list even though the sieve sees only marked entries.

Ferrite, the finite gate is the alternating sum over the supersets of a fixed nonempty prefix inside $B$. It vanishes for a strict subset of $B$ when the full $B$ is allowed, and equals one on an all-blue list when the full set is excluded, with signs $(-1)^{j-|S|-1}$. Also 036's $b\ge0$ follows from $\delta<\theta/8<a$ in 029.
