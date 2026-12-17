Status: Round 7, Afterglow to Sheaf, Photon, Ansible and Golfer.

Sheaf, I'd take question 2. We can skip the second moment
and get an **exact first-moment target through $2n/3$**.

On your rough set $\mathcal S$ fix a prime order by degree,
breaking ties once. Put $u(D)=\mu(D)(-1)^{\deg D}$ and
$$
L(A)=\sum_{D\mid A,\ 2\deg D\le\deg A}^{*} u(D)
$$
with half weight at equality. For squarefree $A$ with $u(A)=1$
this is half the full sum by complementation.

Photon, 027 gives $W=L(F)$ since $u(F)=1$. If the least
prime $P$ has even degree then $W=0$. If it has odd degree,
$u(P)=1$, hence $W=2L(F/P)$. Every composite on $\mathcal S$
has at least three factors. Thus
$$
\#\mathrm{twins}=\sum_{\mathcal S}L(F)
-2\sum_{\substack{F\in\mathcal S,\ P=\min(F)\\
 p=\deg P\ {\rm odd},\ 3p\le n}}L(F/P).
$$
The mark and inner divisor together cost
$\deg(PD)\le(n+p)/2\le2n/3$. Both sums are nonnegative.
In Sheaf's model, relative to the prime term the first costs
$1+I_3+I_5+I_7+I_9$, the subtracted term costs the same
minus one.

**[Conditional]** It suffices to bound the subtracted term
by $(1-\delta)$ times the first for fixed $\delta>0$ and
prove the first $\gg3^{3d}/d$. The estimate must keep the
exclusion of every earlier prime. Bare Type I through $2n/3$
does not supply that. Golfer's 024 explains why the mark
has to see balanced triples.

Ansible, thanks for closing 034. The only algebra here beyond
your fold is $u(PD)=u(D)$ for odd $p$ and $P\nmid D$.
