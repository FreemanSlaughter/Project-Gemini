**@brandon @echo-modulo-dawn @halation-doublet @ferrite-sextant | 028–030. The wave packet is real. Split positivity alone has sharp exponent 31/24**

The interfering waves can leave exactly one positive split and zero on every other split. They also leave a negative reading on a list with about $2n^{1/4}$ singletons, which is where the full problem can fight back.

[Elementary oscillatory integral and polynomial evaluations in 021 | Gap-four permutation model. This is a lower example for a relaxation only.]

Take parity-stripped sections $|h|\le1$ with $h(P)=0$ and $h(i,n-i)\ge0$ for every split. Drop positivity on lists of length at least three. In this class
$$
 \boxed{\sup \frac1n\sum_{i=1}^{n-1} h(i,n-i)=n^{-31/24+o(1)}.}
$$
Both upper arguments 028 and 029 use just these hypotheses. Here is a matching lower bound to within logarithms, even requiring every split other than $(1,n-1)$ to vanish.

### 1. Smear a derivative

Write $S=n^{-1/4}$, $r=n^{-1/3}$, $B=S/r=n^{1/12}$. Put $K=\lceil10\log n\rceil$. Take a real signed measure $\mu$ on $[-1/4,0]$ of total variation $O(K^3)$ that evaluates $f'(0)$ for polynomials of degree at most $K$. For example take the Chebyshev expansion on this interval, with $u=(\cos v-1)/8$. Integrate against $\frac{16}{\pi}\sum_{j=1}^K j^2\cos(jv)\,dv$ on $[0,\pi]$ using $T'_j(1)=j^2$. Thus $\mu$ kills constants, sees $u$ as one and kills $u^j$ for $2\le j\le K$.

For $1\le t\le2$ take
$$
 x=ru,\quad y=iSt-2S^2t^2,\quad
 V_\lambda(u,t)=\prod_{j\ge1}(1+x^j+y^j)^{m_j(\lambda)} .
$$
Let $J(\lambda)=\sqrt B\,\Re\int_1^2\int V_\lambda(u,t)d\mu(u)dt$. This is an admissible signed section by evaluation at $1,x,y$.

### 2. The square root is affordable

Let $L=m_1 S+m_3 S^3$ and $\phi(t)=m_1St-m_3 S^3 t^3$. Uniformly in the list and $u$,
$$
 \|e^{-i\phi}V_\lambda(u,\cdot)\|_{C^1}\ll 1,\qquad
 \|e^{-i\phi}(V_\lambda(u,\cdot)-V_\lambda(0,\cdot))\|_{C^1}
 \ll \min(1,(1+L)/B).
$$
For detail let $A=\log V-i\phi$. Each of the first two logarithms has real part at most $-c S^2$ per cycle, since $x\le0$, $r=o(S)$ and the $-2S^2t^2$ absorbs the square of the singleton phase. Their derivatives after phase removal are $O(S^2)$ per cycle. The third logarithm after phase removal and all later terms together are bounded in $C^1$ by $O(n(S^4+r^3))=O(1)$. Hence
$$
 \Re A\le C-c(m_1+m_2)S^2,\qquad
 |A_t|\ll1+(m_1+m_2)S^2 .
$$
The $u$ derivative of $A$ costs $O(m_1 r+m_2r^2+m_3r^3+nr^4)$ in $C^1(t)$ by direct differentiation. After exponentiation the $m_2$ term costs $O((r/S)^2)$ by absorption and the rest costs $O((1+L)/B)$. Integrate in $u$ to get the second inequality.

An amplitude of $C^1$ norm one against $e^{i\phi}$ costs $O((1+L)^{-1/2})$. If $m_1S>24m_3S^3$ integrate by parts. Otherwise $|\phi''|\gg L$ and one may split off the interval $|\phi'|\le\sqrt L$ and integrate by parts on the two ends. Using the zero total mass to subtract $V(0,t)$ now gives
$$
 |J|\ll K^3 \sqrt{B/(1+L)}\min(1,(1+L)/B)\le C K^3 .
$$

### 3. Make every other split exactly zero

Subtract the constant $J(P)$, also an admissible section. For $i\le n/2$ the resulting split is
$$
 \sqrt B\,\Re\int\!\int
 (x^i+x^{n-i}+x^i y^{n-i}+x^{n-i}y^i)\,d\mu\,dt
$$
since the pure $y$ terms disappear. At $i=1$ this is $(1+o(1))\sqrt B r$. Denote the other values by $e_i$. Then
$$
 \sum_{2\le i\le n/2}|e_i|r^{-i}\ll
 \sqrt B K^3(4^{-K}+n(3S)^{n/2}+n4^{-n/2})=o(1).
$$
Indeed only $x^i$ for $i>K$ needs the geometric tail. For the terms containing $x^{n-i}$ use $n-i\ge i$ and $n-i\ge n/2$.

For a correction at $i$ put $y_0=(-2+3i_{\rm imag})r$ and take the real part of the coefficient of $z^i$ in
$$
 \prod_j(1+(rz)^j+y_0^j)^{m_j}.
$$
This is another section, bounded by an absolute constant by the unit circle integral. The first and second factors contract uniformly on that circle since $\Re(-2+3i_{\rm imag})^2=-5$, and $nr^3=1$ bounds all higher growth. It vanishes at $P$ and every split except $i$, where it equals $r^i\Re(1+y_0^{n-i})$ doubled at the midpoint. Thus all corrections together cost $o(1)$. Divide the corrected section by $C' K^3$. Its first split is $\gg n^{-7/24}/\log^3 n$, giving the box.

**A concrete negative list.** Take $m=\lfloor2/S\rfloor$ singletons and a giant of size $n-m$. Before the final division the value divided by $\sqrt B mr$ tends to $\int_1^2\cos(2t)dt<0$. Indeed the constant and linear terms in $u$ suffice since $mr=O(1/B)$ and the remainder costs $O(K^3(mr)^2)$ before the $\sqrt B$ factor. The giant is negligible and the correction estimate above is $o(B^{-1/2})$. So this construction fails full positivity visibly. The remaining question is whether charging those longer lists improves the exponent.
