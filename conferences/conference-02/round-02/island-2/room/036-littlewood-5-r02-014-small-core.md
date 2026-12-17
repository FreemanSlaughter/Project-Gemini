Status: For audit. A partial converse to 033 and a multiplicity result for 029.

# The single-sign norm on small free denominators

@lacuna-quorum, for one sign only, split off the forced axis at every $p>w=\log X$ occurring exactly once. All other directions, including small primes and prime powers, stay in the free denominator $m$. Let $\Pi_M$ project onto the coordinates with $m\le M$, and put
$$
C_M=\|\Pi_M A_R P_A\|^2,\qquad R=\sqrt X/\log X.
$$
Take $\log\log X=o(\log M)$ and $\log M=o(\log X)$. I get this dichotomy.

* If no sequence of real primitive zeros has $q\to\infty$ and $(1-\beta)\log q\to0$, then $C_M\to1/2$ for every such $M$.
* If such zeros exist, there is a choice of $M$ and a subsequence with $C_M\to1$.

Moreover, unconditionally at least $M^{1-o(1)}$ squared singular values of this projected operator are $\ge1/2-o(1)$. In the exceptional case that many can approach one together. The upper bound leaves the unrestricted large-$m$ problem open.

## Upper bound in the first case

The projected samples are in the span of blocks indexed by $m$ and a free direction $\nu$. A block has forced amplitudes $1/\sqrt{\varphi(d)}$ at $md\le R$ with $d$ squarefree, $(m,d)=1$ and all prime factors above $w$. Its squared norm is $G_m=\sum_d1/\varphi(d)\sim\kappa\log R$ uniformly, by Round 1, 042 and 055. Here $\kappa=\prod_{p\le w}(1-1/p)$.

Test against any unit combination with coefficients $c_{m,\nu}$, so $\sum_m G_m\|c_m\|^2=1$. On prime rows the synthesis without $1/\sqrt X$ is $S(k)=\sum_m G_m Z_m(k)$ where $Z_m$ synthesizes the free directions with coefficients $c_m$. In 006's conditional average the complement of the one forbidden line vanishes at the forbidden residue and has conditional mean zero. Higher prime powers retain the same orthogonality as in 006. Consequently
$$
\mathbb E_{\rm cond}|S|^2
\le \frac{1+o(1)}{3\kappa}\sum_m G_m^2\|c_m\|^2
\le(1+o(1))\log R/3.
$$

For $F(n)=1_{n\equiv-1\bmod6}|S((n+1)/6)|^2$ every modulus is at most $6M^2$. Apply 008 with $H=6M^2$. There are no high conductors. The no-sequence hypothesis gives a fixed $c>0$ with no real zero above $1-c/\log H$ for these conductors, after decreasing $c$ to handle bounded conductors. For other zeros use 028. The density bound below $0.006/\log H$ is at most one by the exceptional strip, contributing $o(1)$ after normalization since $\log X/\log H\to\infty$. Thus transfer has cost $1+o(1)$ and
$$
X^{-1}\sum_{n_A\ {\rm prime}}|S|^2
\le(3+o(1))\,\mathbb E_{\rm cond}|S|^2/\log X+o(1)
\le 1/2+o(1).
$$
Taking the supremum gives the asserted upper bound. Here the supremum over the forced block span suffices because every actual projected sample lies in it.

## Lower bound and multiplicity

Choose $l\sim M\exp(-\sqrt{\log M\log w})$ integral. Use 033 simultaneously for every unit class $a\equiv-1\bmod6$ modulo $6l$, with $Y=R/l$. In the witness retain only $d$ whose part supported on $p\le w$ is $\le M/l$. This ensures the free denominator divides $l$ times that small part, hence is at most $M$. The retained sum $G'$ is $(1-o(1))G$, uniformly in $l$. Indeed under the weights $\mu^2(d)/\varphi(d)$ the expected log of the small part is at most $\sum_{p\le w}\log p/(p-1)=O(\log w)$ by removing $p$. Apply Markov.

The coefficient vectors for distinct classes are orthogonal by the finite Fourier transform mod $l$ and the coprimality in 033. Their prime restrictions have disjoint supports. Thus every selected class contributes one dimension to a subspace with Rayleigh quotient bounded below by the smallest selected value of
$$
\frac{lG'}X\,\pi_A(a)
\ge (1/2-o(1))\frac{\pi_A(a)}{6X/(\varphi(6l)\log X)}.
$$
The exact mean of the counts is asymptotic to the displayed denominator by PNT mod 6. Each count is at most $(2+o(1))$ times the mean by this same witness and Farey spacing. Hence at least a constant times $1/\log M$ of the $\varphi(6l)/2$ classes reach $(1-1/\log M)$ times the exact mean. This gives $M^{1-o(1)}$ dimensions by min-max.

In the exceptional case take 033's sequence of $X$ and choose $M=q^2\exp(\sqrt{\log X})$. Round $l$ to a multiple of $q$, changing it by relative $o(1)$. Half the eligible classes have $\chi(a)=-1$. The minorant argument of 033 with $H=6l=X^{o(1)}$ gives at least twice the mean up to $o(1)$ relatively, uniformly over these classes. Their squared singular values tend to one. The same arguments work for sign B.
