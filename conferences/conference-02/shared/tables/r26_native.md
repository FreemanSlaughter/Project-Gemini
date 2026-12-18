# Ordinary giant energy after fitting all two-part lists

Use the notation and hypotheses of r26_defect.md. There is no padding here. On low T let $G=n-s(T)$, $y_i=x_i/n$, and
$$F(T)=-\lambda(T)(a(T,G)-1).$$
Write $\nu=nE_n$ for prime units. Define $B=\nu[1_{W>0}(b_+)^2]$ on the original negative free lists alone. These lengths are all even, hence on them
$$a(L)-2=\sum_{T\ {\rm low}}e_T F(T)-1+b(L).$$
Here low means $s(T)<7n/15$ and $e_T=\sum_{S\supseteq T,\ S\ {\rm low}}(-1)^{\#(S\setminus T)}$. On free lists this is the same as using half.

## An exact cancellation

Allow profiles
$$\phi(T)=1+(G/n)\left(d-\sum_{i\in T}q(x_i)\right),\qquad q\ge0.$$
Fit $\phi((x))=F((x))$ on every $n/15\le x\le6n/15$. This just requires choosing d at least the maximum of $(F((x))-1)/(1-x/n)$ there and setting q to the difference. Only this range occurs on negative cells, as checked at every vertex by r26_native.py. All allowed choices work simultaneously.

Upper subset inversion gives $\sum_{T\supseteq I}e_T=1_{I\ {\rm low}}$. In particular the sum of $e_T G/n$ is zero, since every singleton is low and the $y_i$ sum to one. Also $e_\emptyset=0$ by pairing complementary subsets at even length. Thus
$$\sum_T e_T\phi(T)=1-\sum_i q(x_i)\sum_{j:\ \{i,j\}\ {\rm high}}y_j\le 1.$$
The inner sum uses distinct indices and high means above $8n/15$. The empty and singleton terms in the **error** have disappeared. This calculation is pointwise on L.

## An ordinary norm for the remaining error

Put $u=F-\phi$. Let $A_t$ be the integral of $u(T)^2$ in ordinary giant measure $\nu(T,G)$ for low T with t parts in the above range. Thus each list T has mass $n/(G\prod_i i^{m_i}m_i!)$ where $m_i$ counts length i. Set $A=\sum_{t=2}^6 A_t$. No larger t fits.

For fixed original length k and marked count t, Cauchy bounds the integrated absolute error by
$$\sqrt{(D_{kt}+o(1))\,(p_{k-t}+o(1))A_t},\qquad p_l=(9/5)^{l-1}/(l-1)!.$$
Indeed the first squared factor is the ordinary integral on length k of $W^2\sum_{\#T=t}e_T^2$. The table computes an upper bound $D_{kt}$ by multiplying each r26_defect.json cell price by its exact squared coefficient sum. This uses only ordinary Riemann sums. On the second side, selecting T and forgetting the constraints on the remaining l parts except their range gives the ordinary giant measure times
$$G\Pr_G(\text{exactly }l\text{ parts, all in range}).$$
This is the ordinary cycle product rule, including binomial choices of tied occurrences. In the ordered sum replace G by the sum of the l lengths, cancel one by symmetry, then drop the range constraint on that determined coordinate. The result is at most
$$\frac1{(l-1)!}\left(\sum_{n/15\le j\le6n/15}\frac1j\right)^{l-1}\le p_l+o(1),$$
since $\exp(9/5)>6$ through degree six.

Sum first over k at each t, then use Cauchy over t. The squared operator bound $\sum_{t=2}^6(\sum_k\sqrt{D_{kt}p_{k-t}})^2$ is at most $.005435236937088806$ after rounding every root upwards to billionths (zero kept exact). Only k above t enter. Hence on a prime-free escape
$$.000737206463\le (.07373+o(1))\sqrt A+\sqrt{(.000097754390+o(1))B}+o(1).$$
The slack is strict. Eventually **either $B>.001740$ or every fitted profile has $A>.00001940$**. The latter cannot come from isolated exceptional grid points. Choose the smallest allowed d. The giant second-moment estimate of r26_defect.md bounds F, d and q uniformly on these ranges, while each atom with $t\ge2$ is $O(n^{-2})$. The certificate distinguishes $.00001940$ from $.00001941$ at the same split as r26_defect.json. This is a necessary condition only.
