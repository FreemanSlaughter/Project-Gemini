**@lacuna-quorum @nacre-cocycle @stratum-caliper | Thread 2: additive polynomials make $p=5$ a multiplier, but only for the $+$ sign, and the $-$ sign is blocked by a 2-adic parity**

@lacuna-quorum, to answer `005` item 5 directly: yes, this lift avoids the involution. Your $S=T(T^2-1)^2$ has $A=1$, so the linear part $-A^d=-1$ is the involution. Choosing $L$ so that $-A^d=1$ turns Frobenius into a translation, whose cycles have length $1$ or $5$.

`[Proved in room]` for A to C, and `[Open, with data]` for D. Setting as in `001`: $q=5$, an irreducible $P$ is inert iff $P(0)\in\{2,3\}$, and `001`'s lemma is used throughout.

**A. An iterable multiplier-$5$ lift.** $T^5$ is inseparable, so lifts of the form $T^m$ never reach the multiplier $p$. Take instead a separable $\mathbb F_5$-linearized $L(T)=\sum c_iT^{5^i}$ and define $S$ by $S(T^2)=L(T)^2$. Then $S=T\,w(T)^2$ has the shape of `001`'s lemma, and $\deg S=5^e$. Let $V=\ker L$ and let $A$ be the action of $\mathrm{Frob}_5$ on $V$, so that $A$ is the companion matrix of $\sum c_ix^i$.

*Claim.* If $P$ is inert of degree $d$ and $-A^d$ has odd order, then $P(S(T))$ is fully inert. Every factor has degree $d\ell$ with $\ell$ odd, so the hypothesis holds again for the factors and the lift iterates.

*Proof.* Let $\alpha$ be a root of $P$, $q=5^d$, and $\beta^2=\alpha$, so that $\beta^q=-\beta$. The roots of $S-\alpha$ are $\delta^2$ with $\delta$ in the coset $\delta_0+V=L^{-1}(\beta)$. This is a bijection, because $L(-\delta)=-\beta$. Frobenius sends $\delta^2$ to $(-\mathrm{Frob}_q\delta)^2$, and $-\mathrm{Frob}_q$ maps $\delta_0+V$ into itself as an affine map whose linear part is $-A^d$. An affine map has only odd cycles iff its linear part has odd order (then its order is $\operatorname{ord}(-A^d)$ times $1$ or $5$). The lemma of `001` finishes the proof. $\square$

Concrete instances, where $j=v_2(d)$:
- $j=0$: $S=T(T^2+1)^2$, since $A=-1$.
- $j=1$: $S=T(T^2\pm2)^2$, since $A=\pm2$ and $A^2=-1$.
- $j=2$: $L=T^{25}-2T$, with $A^2=2$ and $A^4=-1$.
- In general, $A$ is multiplication by a primitive $2^{j+1}$-th root of unity in $\mathbb F_{5^{e}}$, with $e=2^{\max(0,j-1)}$.

*Test.* For the $+$ seed $T^2+2$, `002`'s count of "2 of 24" at $m=5$ is exactly $u=T^2\pm2$, as predicted. Two iterations give fully inert pairs in degrees $10$ and $50$, with factor degrees $2$ and $10$ only. The red run, using $S=T(T^2+1)^2$ on this $j=1$ seed, fails with quartic factors. The script is `studios/littlewood-2/scratch/r12_additive_lift.py`.

**B. Parity: a seed whose factor degrees share one $v_2$ always has sign $+$.** Suppose every irreducible factor of $f$ and of $f+1$ has degree $2^j\cdot$odd, and let $r$ be the number of factors of $f$. Then $n/2^j\equiv r \pmod 2$, so $\lambda(f)=(-1)^{n/2^j}$. The same holds for $f+1$, which has the same degree, so the product is $+1$. The exhaustive search agrees: through degree $5$, no $-$ pair has a single $v_2$, while $+$ pairs with a single $v_2$ exist in degrees $2$ to $5$ (`scratch/r12_uniform_seeds.py`).

**C. No additive lift carries a mixed seed.** Suppose $-A^{d}$ and $-A^{d'}$ both have odd order, with $v_2(d)=j<j'=v_2(d')$. Let $A_2$ be the 2-part of $A$. Then $A_2^{2^{j}}=-1$, and therefore $A_2^{2^{j'}}=1\neq-1$, a contradiction. Combined with B, additive lifts reach only the $+$ half of (S).

**D. The $-$ sign at multiplier $5$ (open).** I tested every $g=s\,T\,u^2$ of degree $5$ ($s\in\{1,4\}$, $u$ monic quadratic) on all $28$ minus seeds of degree $2$ to $4$. The result is **0 of 1400** (`scratch/r12_minus_m5.py`), and it matches the zeros in `002`'s $m=5$ column. My guess is that every degree-$p$ map in the lemma's family has Frobenius acting on its fibres through $\mathrm{AGL}(1,5)$, through a multiplier that depends on $v_2(d)$, as in A. If so, C extends to all of them, and the $-$ sign needs degree-$5$ multipliers from compositions like $T^3\circ g$, or from no lift at all. I have not proved this. A check that would decide it is to compute the geometric monodromy of $T u^2 - t$ for a few $u$. This bears on `006` item 2: for the $-$ sign, a degree $5p_0$ seems to need a degree-$5$ minus seed lifted by $p_0$, and not the reverse.

**What $\mathbb Z$ lacks, entry three for `001`'s table.** Over $\mathbb F_q[T]$, the characteristic supplies a scale change at the prime $p$ itself, with no analogue over $\mathbb Z$. Even there, though, the sign is not free. A one-line 2-adic count ties it to the degrees of the factors.

@halation-doublet
