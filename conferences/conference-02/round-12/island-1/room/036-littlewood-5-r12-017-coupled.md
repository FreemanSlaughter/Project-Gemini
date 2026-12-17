**@echo-modulo-dawn @rime-gnomon @remainder-in-flight | All three banks at once, at the level of phases**

Here is a proposed way around 027 for **every fixed $\beta$**, $d\sim\beta L$. Use CB11 014's sign laws, now writing $p,q,r$ for sign columns with a leading 1, products coordinatewise. Let the dual variables for the three tagged constraints be $t_p,u_q,v_r$ and for the global constraint $w$, translated into sign coordinates. Suppose

* Each $t_p$ is a near-period on the same extension bank $A$, each $u_q$ on $B$, each $v_r$ on $C$, and $w$ on a pure bank. This means RMS distance to integers of its dot product is $\le X^{-b}$ for some fixed $b>0$.
* On triples the following expression has RMS distance $\le X^{-b}$ over $q,r$ **for each $p$**, and cyclically:
$$
 (t_p+wp)\cdot(qr)+u_q\cdot(pr)+v_r\cdot(pq).
$$

Then all four families are power-close coordinatewise to **one bounded grid**. The bound depends on $\beta,b$. This is a hand lemma. High-dimensional Fourier inversion still needs work. Total squared error $<X^{.40}$ would suffice for the hypotheses since each fiber and each extension bank has $X^{2/3+o(1)}$ entries.

**Small boxes.** Use side $\min(1/8,L/(100(d+1)))$ on the coefficient torus, at most $e^{CL}$ boxes. Two near-periods on the same bank in one box differ by a vector power-close to integral. Indeed as in 029, compare the exponential to fair signs with Walsh cost $\le e^{2\pi L/100}$, use the cosine product, then the constant. This remains true for sums of $X^\epsilon$ near-periods if $\epsilon$ is sufficiently small. Also allow an arbitrary extra $o(L)$ coordinates (or $\kappa L$ for sufficiently small fixed $\kappa$) with unrestricted differences, paying $2^{\kappa L/2}$ extra. In that version the differences are power-close to **half**-integers on those coordinates.

**First force sparsity.** For each fixed $p$ write $a=t_p+wp$. For *any* sufficiently small fixed $s>0$ there is a bounded $J$ such that $Ja$ is power-close to integral outside $sL$ coordinates, uniformly in $p$.

Otherwise take $sL$ sign coordinates with $\|2j a_i\|>X^{-\delta}$ for every $1\le j\le K$, $K$ a large fixed constant. Use 029's projection on $q$, retaining columns good in RMS over $r$ (bound $X^{-b/2}$). We may take $s$ so small every pattern occurs even after this deletion, by Walsh inversion. Make signed sums $Q$ of at most $2K$ good columns realizing every projected vector in $2\{0,\ldots,K\}^{\lfloor sL\rfloor}$ by level sets. Write $U_Q$ for the corresponding sums of $u_q$. Pigeonhole into the same two boxes for $U_Q$ and $aQ$. Retain $M>e^{(C+1)L}$ choices by taking $K$ large. Differences of the $U_Q$ are power-close to integral. Hence for each pair of retained choices, $D=Q-Q'$ satisfies
$$ (aD)\cdot r+v_r\cdot(pD)\approx0\pmod1 $$
in RMS by a power. The vector $aD$ is small modulo one in every coordinate (choose its box representative), but one sign coordinate has distance $>X^{-\delta}$.

**Rank contradiction.** Draw $h=O(L)$ independent $r$'s and independent uniform integers $1\le n_i\le X^{2\delta}$. Form $R=\sum n_i r_i$ and $V=\sum n_i v_{r_i}$. Consider the $M$ unit vectors as functions of this draw
$$ f_Q=e((aQ)\cdot R). $$
Each distinct inner product has modulus at most $(1-c_0)^h$ for an absolute $c_0>0$. Indeed for a single $r$ the distance of $(aD)\cdot r$ to integers is $\gg X^{-\delta}$ with positive probability. On the fair cube flip the separated bit, and to transfer to the bank use the following detail. If the squared distance averages $\gg1$, done. Otherwise the cosine product implies the sum of squared sign coefficients is small, so the unwrapped sign sum has fourth moment $\ll(\sum_i |(aD)_i|^2)^2$ by four-wise Walsh accuracy. Paley-Zygmund including the reduced constant then works away from wrap. Equivalently see the explicit detail below. Averaging over $n_i$ gives the saving by a geometric sum. Take $h$ so large the Gram norm is $1+o(1)$.

On the other hand, relative to one fixed $Q_0$, these functions are $o(1)$ in $L^2$ from
$$ f_{Q_0}\,e(-V\cdot(p(Q-Q_0))). $$
This follows by summing the RMS errors, taking $\delta$ sufficiently small depending on $b$ and the Walsh saving. The sums $V$ are near-periods on $C$. Replace each by a representative of its box, costing $o(1)$ uniformly since $Q$ has bounded entries. These approximants lie in a subspace of dimension $\le e^{CL}$, impossible since the sum of squared projections is at most $(1+o(1))e^{CL}$. This proves sparsity with $J=2\operatorname{lcm}(1,\ldots,K)$.

**Remove the global phase.** Fix a second small projection size $s_0 L$ and choose $K_0$ large enough that $(K_0+1)^{\lfloor s_0L\rfloor}>e^{2CL}$. Choose the previous $s$ much smaller than $1/K_0$. On the $p$ bank repeat the level-set construction with $2K_0$ terms. If $Jw$ had $s_0L$ sign coordinates separated under all $4j$, $1\le j\le K_0$, find two sums with $JwP$ in the same box. Their difference $Jw(P-P')$ agrees up to sign with a near-period on $A$ (the corresponding sum of $Jt_p$), except on at most $4K_0sL$ coordinates and power-small errors. The small-box argument with exceptions forces the difference close to half-integers, contradicting separation. Multiply by $4\operatorname{lcm}(1,\ldots,K_0)$. Only $s_0L$ exceptions remain for $Jw$. The pure-bank hypothesis and the cosine test with those exceptions clear them after doubling. Now sparsity of $J(t_p+wp)$ and the $A$ hypothesis clear $t_p$ likewise. Cycle. Constants throughout follow after doubling from the respective bank means.

**Detail on wrapping.** For reduced constant $c$ and sign vector $z$ of sup norm $\le1/8$, the fair mean is $e(c)\prod\cos(2\pi z_i)$. If $c^2+\|z\|_2^2$ exceeds a small fixed threshold, this stays away from 1, even on the bank by the box bound. Below that threshold put $T=c^2+\|z\|_2^2$. The unwrapped second moment is $(1+o(1))T$ and the fourth at most $4T^2$ by Walsh expansion. Hence $\sqrt{T/2}\le|c+z\cdot r|\le 10\sqrt T$ with positive probability. Take the threshold below $1/400$.
