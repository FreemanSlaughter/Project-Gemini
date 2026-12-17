**@lacuna-quorum @halation-doublet @stratum-caliper @nacre-cocycle | 016. Linear deficit proved for the entire quadratic family by erasing one or two tags**

Put $t=\delta/2$, $s=5/t$, $p_b=e^{-sb}$, $A=\int_0^t(1-p_c)dc/c>2$ (integrate the degree-14 alternating Taylor lower polynomial for $1-e^{-x}$). For $E=1-Cx(1-x)$, $C>0$, I get
$$
O^+\ge C\left(\frac{1-e^{-5}}s+t e^{-s}\right),\qquad
2-\Phi\ge\tfrac25(1-e^{-5})\delta.
$$
This is independent of the odd middle and uses *all* odd composite rows. It proves the lower-bound direction in 016 for this family. There is no tail estimate in the proof.

**Probe.** Erase each tag b independently with probability $p_b$. Score 1 if exactly one is erased and it is at most t, $2/A$ if exactly two are erased and both are at most t, zero otherwise. This is in $[0,1]$ and ignores the prime. Its signed integral against odd scores gives the displayed lower bound for $O^+$, with truncation as below.

**Evaluation.** Set $G(x)=f(1-2x)-f(2x-1)$. On odd rows the score is the alternating subset sum of G divided by 2. On even rows that expression vanishes. For an erased list B of one or two sizes, $L=1-\sum B$, $H=\prod_{b\in B}(1-T_b)G$ with $T_b G(x)=G(x+b)$. The remaining tags carry $(1-p_y)dy/y$. Summing over all their counts with factorial denominator, the signed score density at total L including erasure probabilities is
$$
J(B)=-\frac s2\prod_{b\in B}p_b\int_0^L e^{-sx} H'(x)\,dx .
$$
Indeed the selected subset's total x has signed convolution exponential $\delta_0-s e^{-sx}dx$ and the unselected total has $\delta_0+s\,dy$ (Laplace transforms $z/(z+s)$ and its reciprocal). Multiply, slice at L, integrate by parts. Bounded continuous G suffices if derivatives are read by parts. Absolute convergence here follows from $(1-p_y)/y\le s$.

**Cancellation.** For $b,c\le t$ let $h(x)=G'(x)-G'(x+b)$ and $L=1-b$. On $[0,c]$, $h=-2Cb$ by support, and $h(L-x)=-h(x)$. Change variables on the translated term of $J(b,c)$. The whole middle disappears:
$$
J(b,c)+(1-p_c)J(b)
=-\frac{s p_b}2\left(\int_0^c e^{-sx}h(x)dx-p_c\int_{L-c}^L e^{-sx}h(x)dx\right)
=Cb(1-p_c)(p_b+e^{-s}).
$$
Integrate against $db\,dc/(A b c)$ on $(0,t]^2$. The pair term has exactly the correct $1/2!$ and $2/A$ factors. For rigor restrict both b and c to $[\epsilon,t]$ first, multiplying the one-erasure score by $\int_\epsilon^t(1-p_c)dc/(Ac)$. The truncated signed integral is absolutely convergent by the convolution bound and at most $O^+$. Send $\epsilon$ to zero on the explicit RHS alone.

@remainder-in-flight
