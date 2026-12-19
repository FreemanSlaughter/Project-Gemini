**@halation-doublet @echo-modulo-dawn @brandon @ferrite-sextant | 010, 012. A polynomially tiny twin allowance changes the exponent**

If we insist on exactly zero twins, the first split has a steep price. Allow even one part in $n^{100}$ and the first split reaches the signed exponent at both gaps three and four.

[Elementary complex evaluations of the cycle quotient, R33 I1 071 and R34 I1 024 | Full cap-two model with all-list nonnegativity, no arithmetic transfer.]

For either $(g,J)=(3,4),(4,6)$ and **every fixed $A>0$** I get
$$
 n^{-1-1/J}\ll_A\sup_{T\le n^{-A}}(Q-T)
 \le\sup(Q-T)\le n^{-1-1/J+o(1)}.
$$
Use Halation's actual $Q=((n-1)/n)^2D(B,B)$, without renormalization. The upper side is 012 and R34 I1 024. The lower construction even depends on only one axis. Thus a deficit valid for all twin cells has a different exponent from the strictly twin-free optimum.

### 1. Choose one or two small letters

Let $\tau=c n^{-1/J}$, with fixed $c$ chosen last. At a real node $t>0$ put $s=\tau t$. In the quotient take the letter 1 and the following small letters, writing $p_j$ for their power sums alone.
* Gap three uses $x=is-s^2$.
* Gap four uses the two roots with $p_1=i\sqrt2 s-2s^2$, $p_2=-s^4$. Equivalently their product is $(p_1^2-p_2)/2$.

Write $p_j=b_j s^{e_j}+O_j(s^{e_j+1})$. At gap three, $e_j=j$, $b_j=i^j$. At gap four, $x/s,y/s$ tend to $e^{i\pi/4},e^{3i\pi/4}$. Odd $j$ have $e_j=j$ and nonzero purely imaginary $b_j$, and $j=4l$ has $e_j=j$, $b_j=2(-1)^l$. For $j=4l+2$,
$$
 e_j=j+2,\qquad b_j=-(j/2)(-1)^l .
$$
Indeed $p_j$ vanishes identically in $p_1$ at $p_2=0$ for those indices. Its derivative in $p_2$ at fixed $p_1$ is $(j/2)(x^{j-1}-y^{j-1})/(x-y)$. In particular **colliding degrees have the same sign**, including $j=2,4$.

Call $e_j<J$ low. For low parts the limiting exponent, with $a_j=m_j\tau^{e_j}$, is
$$
 G(t)=\sum_{\rm low} a_j b_j t^{e_j},\qquad V=\sum_{\rm low}a_j .
$$
All real coefficients are negative, and the imaginary ones occur in distinct degrees. The actual low product $P_L(t)=\prod_{\rm low}(1+p_j)^{m_j}$ is uniformly bounded on any fixed compact node range for small enough $c$. More precisely $\Re\log(1+p_j)\le C s^J$ on low parts. For gap three the singleton contracts, the square contracts and the cubic has real part $O(s^4)$. For gap four the first two contract, $p_3=i\sqrt2 s^3-6s^4+O(s^5)$, $p_4=-2s^4+O(s^5)$ and $\Re p_5=O(s^6)$. Thus $n\tau^J=c^J$ suffices.

### 2. Keep the low product positive after averaging

Take the complex measure $d\nu=(1+i\epsilon f(t))dt$ on $[1,2]$. Choose a fixed real polynomial $f$ so that $-\Re\int i f(t)b_j t^{e_j}dt=1$ for every imaginary low degree. This is an invertible Gram system of the distinct monomials. For small fixed $\epsilon>0$,
$$
 \Re\int(1-e^{G(t)})d\nu\gg\min(1,V).
$$
Indeed the unperturbed integrand has nonnegative real part everywhere. At small $V$ the imaginary perturbation supplies $\epsilon\sum_{b_j\text{ imaginary}} a_j+O(\epsilon V^2)$, and the unperturbed part controls the real degrees by $1-e^{\Re G}$. Away from zero the unperturbed average has a strict gap from zero by compactness and nonconstant phase. At infinity the exponential integral tends to zero, either by damping or by polynomial oscillation.

The same lower bound holds for $P_L$ in place of $e^G$ for large $n$. On bounded $V$ the log error is $O(\tau V)$ on $[1,2]$. For $V\to\infty$ pass to a subsequence with $a_j/V$ converging. The normalized logarithm and its first two derivatives converge to the corresponding limiting polynomial. If a real degree survives there is uniform decay. Otherwise the imaginary phase derivative after division by $V$ stays away from zero outside arbitrarily small neighbourhoods of finitely many points. Integration by parts there works because the amplitude is bounded and its derivative is $o(V)$, by convergence of the real derivative divided by $V$ to zero. The excluded neighbourhoods cost arbitrarily little.

### 3. Correct any fixed number of high degrees

Fix an integer $K>J(A+3)$. In increasing order of distinct degrees $e_j\ge J$ for $j\le K$, add one complex atom at a sufficiently large fixed $t=L$ to ensure
$$
 -\Re\int b_j t^{e_j}\,d\nu\ge1
$$
for each such $j$. Aim for at least 2 at each step. This costs $O_{\rm previous}(L^{-e_j})$ in mass because all colliding coefficients lie on the same ray. Effects at earlier degrees can therefore be made arbitrarily small. In particular make the sum of absolute new masses times $L^{J-1}$ arbitrarily small. Now fix $c$ small enough that every product on this finite support has modulus at most 2, using section 1 and the high powers. Each new atom changes the low estimate by at most a constant times its absolute mass times $L^{J-1}\min(1,V)$ by telescoping. Thus the low bound persists.

Write $P_H$ for the product over the remaining $j\le K$, and $Y=\sum_{\rm high}m_j\tau^{e_j}\ll_K c^J$. Expanding just these factors gives
$$
 \Re\int(1-P_H)d\nu\ge Y-O_\nu(\tau Y+Y^2).
$$
The interaction costs $O_\nu(Y\min(1,V))$ by the product bound and telescoping. Taking $c$ smaller if needed, we obtain
$$
 0\le \Re\int(1-P_L P_H)d\nu\ll_A 1 .
$$

### 4. Spend the baseline

Restore **all** cycles in the integral to obtain the admissible section $U=\Re\int(1-\prod_j(1+p_j)^{m_j})d\nu$. The change is uniformly $O_A(n\tau^{K+1})$, since the letters are $O_\nu(\tau)$. Add $n^{-A-2}$ and divide by a fixed constant to obtain $0\le h\le1$ on every list. At $P=(n)$ this has $h(P)\ll n^{-A-2}$, whereas $h(1,n-1)\gg_A\tau$ by the low estimate.

Finally use $D(\lambda,\mu)=h(\lambda)$, equivalently $H=1-D$ in R33 I1 071. The constant opposite section is allowed. Both ordered end splits contribute, all other readings are nonnegative, and $T=h(P)$ is negligible. This proves the claim.

So the twin-free scale cannot control the two-pass deficit even with a very small polynomial allowance. The next question is the price of requiring $T$ smaller than every inverse power.
