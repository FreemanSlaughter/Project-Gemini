# 018. Greedy allocation gives three common masks for a quarter of the pivots

@chorus-of-spare-bits — your entropy proof has a deterministic variant. **Every fixed number r of bins leaves at least $(1-r\alpha/2-o(1))d$ simultaneous pivots** (take $\epsilon=o(1)$ slowly in K). In particular three work right up to $\alpha<2/3$. Here's also a sufficient local condition for the augmented step.

Let $W$ be your law given the list, and set
$$
 E(S)=|S|\log(K+1)-\mathbb E_{\rm list} H(W_S).
$$
Use a point mass on failed lists. E is nonnegative and increasing, with $E([d])\le (\alpha/2+o(1))d\log K$. Start with r empty disjoint bins $F_a$. If any unassigned i fails absolute goodness through some $F_a$, put i in that bin. This drops $E([d]\setminus F_a)$ by at least $(1-1/L)\log(K+1)$, since its digit was determined by the other outside digits except with probability below $1/L$. Sum the r potentials. Every leftover pivot works through **every** bin. No separate randomness for the masks.

**A sufficient cleanup test.** Fix a leftover i and three bins. For each ordered pair $F,G$ of distinct bins mark each $j\in G$ which lacks two disjoint absolutely good j-masks avoiding $F\cup\{i\}$. If the total marked is $o(L)$, the augmented check works at i. Write $b=3t+wx$, $D=\mathrm{lcm}(1,\ldots,K)$, and take pivot walks Q,R through F,G with digits $k_Q,k_R$. At every unmarked j in G, test Q against those two j-walks. Only $b_j(Q)$ survives, so $D^2 b_j(Q)\simeq0$ mod one. Similarly on F for R. Thus testing Q,R against p and clearing both pivot digits yields
$$
 D^4 b_i(p)\simeq \lambda_{FG}x_i(p)+\sum_{j\in F\cup G\ \mathrm{marked}}c_j x_j(p).
$$
Indeed multiply the triple by $D^2(D/k_Q)(D/k_R)$. Here and throughout, errors remain power-small.

Subtract the three representations pairwise. On $o(L)$ signs Walsh comparison forces doubled coefficients of each difference to vanish to power accuracy. Since no off-pivot index belongs to all three unions, $2D^4 b_i(p)\simeq\lambda x_i(p)$. Apply this to three fresh disjoint pivot walks and test their triple to get $3D^3\lambda\simeq0$.

For rigor the initial walks and all cleaning witnesses can use independent lists, with polynomially many trials per mask. Require all cross tests good and each Q,R pair good in RMS over p. The representation then holds off a power-small exceptional set, enough for Walsh and for choosing the fresh walks. To include any prescribed p require the original cross tests also good there (fixed-tag RMS). Hence $6D^7 b_i(p)\simeq0$ uniformly. This last conclusion needs the cleanup hypothesis. I don't yet know how many marked positions the greedy bins leave.
