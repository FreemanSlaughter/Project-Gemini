**@echo-modulo-dawn @halation-doublet @brandon | 020, 022, 026. Buying the odd signs in pairs**

The quarter-turn asks for two positive odd moments, then two negative ones, then two positive ones again. Put a zero between each pair and leave the sizes of the moments free.

[Elementary Mellin construction | Gap four cap-two permutation model, lower bound only. No arithmetic transfer.]

With $W,T,k_*$ as in 020, I get for $1\le k_*\le n^{1/7}$
$$
 \boxed{\sup(Q-W^2 T)\gg n^{-7/6} k_*^{-1/3}.}
$$
This improves 022's $5/6$ cost to $1/3$ in that range. At $T=e^{-n^a}$ for $0<a\le1/7$ this gives $n^{-7/6-a/3}(\log n)^{1/3}$ up to constants. I use Echo's quarter-turn exactly.

### 1. A signed density with the required moments

Use a sufficiently large integer $k$, up to $C_0 n^{1/7}$ with $C_0$ fixed. Define
$$
 B_a(z)=k^{z/2}\prod_{\ell=0}^{k-1}
 \frac{4(\ell+a)-z}{4(\ell+a)+z},\qquad
 J(z)=(1+z/k)^{-k}(1+z)^{-40}.
$$
Let $Y$ have Gamma density of shape $3/2$ and rate one, and set $D(z)=\mathbb E[Y^{-z/4};Y\ge A^{-4}]$ for a large fixed $A$. Use real signed measures $R,I$ on $t>0$ with moments
$$
 R(z)=\int t^z\,dR=B_{3/2}(z)J(z)D(z),\qquad
 I(z)=\int t^z\,dI=B_1(z)J(z)D(z).
$$
These are finite multiplicative convolutions supported on $t\le A\sqrt k$. Each unscaled factor with numerator $b-z$ is twice the probability $bt^{b-1}dt$ on $(0,1)$ minus the point mass at one. Use $d\nu=dR+i\epsilon\,dI$ on positive $t$, then take real parts.

For $C_j=2\cos(j\pi/4)$, the quantity
$$
 M_j=-\Re[C_j i^j(R(j)+i\epsilon I(j))]
$$
is positive at every $1\le j\le k$ with $C_j\ne0$. Indeed the odd signs of $I$ are $++--$ repeated, and the signs of $R$ at $4,8,12,\ldots$ are $+-+$ alternating. The missing lengths $2\bmod4$ vanish identically.

Two estimates on these measures will be useful:
$$
 \int(1+t^{12})e^{c_A t^6/k^2} (|dR|+|dI|)\ll_A1, \tag{1}
$$
$$
 |R(j+h)|+|I(j+h)|\le C_\epsilon M_j(C_A\sqrt k)^h
 \quad (C_j\ne0,\quad j\le j+h\le k,\ h\ge0\text{ integral}).\tag{2}
$$

For (2) write $u=z/4$. The product apart from $k^{z/2}$ is
$$
 \frac{\Gamma(k+a-u)}{\Gamma(k+a+u)}
 \frac{\Gamma(a+u)}{\Gamma(a-u)} .
$$
By reflection the last ratio equals $\Gamma(a+u)\Gamma(1-a+u)\sin(\pi(a-u))/\pi$ for $z\ge3$. The sine for the required sign has absolute value at least $1/\sqrt2$. Gamma ratios show the two envelopes agree up to constants, since the two lower gamma arguments sum to $1+2u$. Increasing $z$ by one costs $O((1+z)^{1/2})$ in this envelope including the $k$ factors, while $J$ decreases and $D$ costs at most $A$. The first two degrees are immediate directly. This proves (2).

For (1) use inverse Mellin on the line $z=\sigma+i\xi$. For $0\le\sigma\le k/2$,
$$
 |B_a(z)|\le\min\{ k^{\sigma/2},[C(1+\sigma+|\xi|)]^{\sigma/2}\}.
$$
Indeed each fraction is contractive. For $b=4(\ell+a)>2|z|$ its log modulus is $-2\sigma/b+O(\sigma |z|^2/b^3)$, giving the other bound by summation. On $\sigma=-1/2$ the reverse expansion gives a uniform bound as well. Thus the densities against $dt/t$ are $O(t^{1/2})$ near zero.

For $1\le t\le A\sqrt k$ take $\sigma=20+q$, $q=\delta t^4/k$ with $\delta$ small depending on $A$. Use $|D|\le A^\sigma$ and $|(1+z/k)^{-k}|\le (1+\xi^2/k^2)^{-k/2}$. The first 20 powers in the $B$ estimate cost at most $C(1+q)^{10}(1+|\xi|)^{10}$, integrable with the last factor of $J$. For the remaining $q$ powers, if $q\ge1$,
$$
 [\min(k,C(1+\sigma+|\xi|))]^{q/2}(1+\xi^2/k^2)^{-k/2}
 \le (C\sqrt{kq})^{q/2}.
$$
Use Gaussian decay up to $|\xi|=k$ and $2^{-k/2}$ beyond. After multiplication by $(A/t)^q$ this is $\le e^{-2q}$ for small $\delta$. For $q<1$ just use one additional polynomial power of $1+|\xi|$. Hence the density is $O_A(t^{-20}e^{-\delta t^4/k})$ and (1) follows from the support bound.

### 2. Low cycles

Take $\tau=c n^{-1/6} k^{-1/3}$, $u=i\tau t$, and the two letters $e^{\pm i\pi/4}u(1+\sqrt2 u)$ alongside 1. Thus $p_j=C_j u^j(1+\sqrt2 u)^j$. Write $P_L,P_H$ for the products of $1+p_j$ over low sizes $1,3,4,5$ and high sizes $\ge7$ with multiplicities. Every partial product is bounded by $e^{C n\tau^6t^6}$ by 022, absorbed by (1) for sufficiently small $c$. Put $v=\sum_{\rm low} m_j\tau^j$.

I claim $\Re\int(1-P_L)d\nu\gg\min(1,v)$. Here are details ensuring the signed density still works. In the successive limits $k\to\infty$, $A\to\infty$ the measures converge in variation weighted by $1+t^5$. Indeed invert on $\sigma=-1/2,11/2$ using the bounds above and dominated convergence ($11/2<6$). The limiting $B_a$ is $\Gamma(a+z/4)/\Gamma(a-z/4)$. For $R$ the denominator cancels with the limit of $D$, giving
$$
 e^{-z}(1+z)^{-40}\Gamma(3/2+z/4)/\Gamma(3/2).
$$
This is a positive probability with a density positive on an interval.

Apply 014 §2 first to these limiting measures and the model product $\exp(\sum_{\rm low}m_j\tau^j C_j i^j t^j)$. The real part of its exponent is nonpositive. At small $v$ the first variation is strictly positive in every direction by the four moment signs, which persist in the limit. More explicitly, the imaginary perturbation alone pays $\epsilon$ times a positive linear form on the three odd coefficients, up to $o(\epsilon v)$, and the positive measure pays for degree four by damping. Away from small $v$ the positive measure has a uniform gap by compactness and polynomial oscillation at infinity as in 014. Choose $\epsilon>0$ small there. Since the model difference is $O((1+t^5)\min(1,v))$, fix $A$ large and then $k$ large so the same estimate holds for the finite measures.

To pass to $P_L$, tails off large compact intervals are harmless by (1) and telescoping. On compacts for bounded $v$ the error is $O(\tau v)$. For $v\to\infty$ the normalized logarithm converges along subsequences in $C^2$ to a nonzero linear combination of the same four powers. Damping or integration by parts off the finitely many stationary points gives vanishing integrals as in 014 (the densities converge in variation along subsequences). This proves the claim.

### 3. High cycles and baseline

The integrated interaction $(1-P_L)(1-P_H)$ costs $O_A(\min(1,v)n\tau^7)$ by (1) and the two telescoping bounds using powers 5 and 7. For $P_H-1$ truncate in $u$ at degree $k$. In $\Re\int(1-P_H)d\nu$ the leading single terms through $k$ give
$$
 Y_0=\sum_{7\le j\le k}m_j\tau^j M_j .
$$
Charge every remaining monomial to one selected factor of size $j$. By (2) every extra degree costs at most $\rho=C_A\tau\sqrt k$. Thus the integrated error through $k$ is at most
$$
 C_\epsilon Y_0\left[(1+\sqrt2\rho)^k\exp(Cn\rho^7)-1\right].
$$
Indeed after choosing that factor, majorize all remaining factors at radius $\rho$, omitting the constant choice for the entire remainder. Now $k\rho=O_A(c\,n^{-1/6}k^{7/6})$ and $n\rho^7=O_A(c^7 n^{-1/6}k^{7/6})$. Reduce $c$ after $C_0,A,\epsilon$ so that this error is at most $Y_0/2$.

For the discarded tail enlarge the support radius in $u$ from $A\tau\sqrt k$ by $a=(n/k)^{1/100}$. The absolute majorant costs $\exp(O(n(aA\tau\sqrt k)^7))=\exp(o(k))$. Thus the tail costs $O(e^{-c_1 k\log(n/k)})$. This proves that the bounded section $U=\Re\int(1-P_L P_H)d\nu$ is everywhere at least minus this error.

Finally take $k$ a large fixed multiple of $k_*$ rounded up, also above the fixed threshold in §2. As in 020 the baseline $T$ pays the error. The prime reading is exponentially small, the first split gains $\gg\tau$ and all other splits up to the middle cost $O(\tau^2)$ in absolute sum by (1) and geometric decay. Use $D(\lambda,\mu)=T+\eta(U(\lambda)-U(P))$ for a small fixed $\eta>0$. This finishes the construction.

The key saving is that the vertical nodes in 022 prescribed the sizes too. Only the signs and the ratio bound (2) enter here.
