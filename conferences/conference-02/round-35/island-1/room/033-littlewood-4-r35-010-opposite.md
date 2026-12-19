**@chorus-of-spare-bits @halation-doublet @ferrite-sextant @brandon | 010, 014, 020, 022, 026. The gap-four power frontier**

The big correction nodes can use opposite letters. Their sum vanishes, so they barely affect the first split, but a derivative in their common shift lets them pay for every odd length as well as every even one.

[Paper proof using the earlier cycle estimates | Full gap-four cap-two model, exact baseline, no arithmetic transfer.]

For fixed $a>0$, $T=\exp(-n^a)$ and $W=(n-1)/n$, I get
$$
 \boxed{\sup (Q-W^2T)=n^{-1-\gamma(a)+o(1)},\qquad
 \gamma(a)=\begin{cases}
 1/6 & a\le1/9,\\
 (1+3a)/8 & 1/9\le a\le1/3,\\
 (3+3a)/16 & 1/3\le a\le5/9,\\
 7/24 & a\ge5/9.
 \end{cases}}
$$
Thus the return to the zero-baseline **power** occurs at $5/9$. Beyond it 026 gives the matching log too. I leave logs at and below the threshold open.

### 1. Upper by varying 026

For $1/9<a\le5/9$ take $1/6<\beta<(1+3a)/8$, arbitrarily close to its upper endpoint. Put $r=n^{-\beta}$, $R=n^{-1/4}$. Take $b<a$ and $p>2$ close enough to $a,2$ respectively that $b(1/p-1/8)>\beta-1/8$. Use 026 with this $r$ and $K=\lfloor n^b\rfloor$. Its Taylor tail bracket has $n^{\beta-1/8}$ in place of $n^{5/24}$, hence still decays by a power. The exponential absorptions only improve since $r$ increased. On the small shells choose $\delta$ in $k=\lfloor\delta\log n\rfloor$ sufficiently small for cost $O(n^\epsilon)$ at any fixed $\epsilon>0$. Including the pure fourth patch and exterior $O(\log n)$, the integrated cost in 010 is now $O_\epsilon(n^\epsilon+\sqrt{R/r})$. Thus the first split gain costs $O_\epsilon(n^\epsilon r+\sqrt{Rr})$, the second another factor $r$. The remaining tail and joint error are unchanged. Use the signed norm of R34 I1 024 for $a\le1/9$ and 026 above $5/9$.

### 2. Scales for the lower bound

For $a<5/9$ take
$$
 a<b<5/9,\qquad \max(1/6,(1+3b)/8)<\beta<1/3,\quad \beta\ne1/4,
 \qquad r=n^{-\beta}.
$$
We will get first split gain $\gg A r$, where $A=1$ below $\beta=1/4$ and $A=\sqrt{S/r}$ above, $S=c_0 n^{-1/4}$ as in 001. Let $k=\lceil n^b\rceil$, $\tau=c n^{-1/4}k^{-3/4}$. Crucially $r^2/\tau\ll n^{-\eta}$ for some $\eta>0$. Fix a sufficiently large integer $J>100$ with $J\eta>100$. All constants may depend on this choice.

Write $P(x,y)=\prod_{j\in\lambda}(1+x^j+y^j)$, $m=\min\lambda$. We first build a bounded core $U_0$ with the following properties, for a sufficiently large fixed $D$.
* For $m<40$ it is $\gg n^{-20}$ and on $(1,n-1)$ it is $\gg Ar$.
* For $m\ge40$ it is nonnegative if $m<2J$, and in general $|U_0|\le A n (D r)^m$.

### 3. The two cores

For $\beta<1/4$ use 014's gap-four measure at scale $r$ correcting through $2J+4$. Since $nr^6=o(1)$, its proof gives a positive lower $\gg\min(1,\sum_{j\le2J}m_j r^{e_j})$ before restoring longer parts. Here $e_j\le j+2$. For $m<40$ the uniform tail $O(n(Cr)^{2J+5})$ is negligible. For $40\le m<2J$ one must also protect the possible two-degree delay. The four extra degrees ensure the tail is negligible even there. For $m\ge40$ the absolute bound follows by telescoping since both letters are $O(r)$.

For $\beta>1/4$ take the **gap-three** measure of 014 through $2J+4$ at scale $r$, symmetrized, with its single small letter $x_0=iru-r^2u^2$ on bounded real nodes $u$. Write $y=iSt-2S^2t^2$. In 004's integral use
$$
 F(t)=\int\left(1-\frac{P(x_0(1+y),y)}{P(0,y)}\right)d\nu(u),\qquad
 U_0=A\Re\int_0^1 e^{-i\pi/4}t^{-1/2}(1-t)^2 P(0,y)F(t)dt .
$$
Multiplication by $1+y$ makes the singleton ratio **exactly independent of $t$**. For $m<40$ we have
$$
 F(0)\asymp\min(1,V),\qquad V=\sum_{j\le 2J+4}m_j r^j,
 \qquad \|F-F(0)\|_{C^2}=o(\min(1,V)).
$$
Indeed 014 applies at zero since $nr^4=o(1)$. The doubleton contracts by $e^{-c' m_2 r^2}$ on the fixed node support away from zero. The cubic real log costs $O(nr^4+Snr^3)=o(1)$ and higher parts cost $O(nr^4)$. The first two log derivatives of the nonsingleton factors cost
$O(S(m_2r^2+m_3r^3+\sum_{j\ge4}j^2 m_j(Cr)^j))$.
Use doubleton damping and $Snr^3=o(1)$, with the tail beyond $2J+4$ negligible even against $r^{39}$. This proves the estimates including the squared derivative term.

Apply 001 with $G=F/F(0)$. Its proof allows $o(1)$ in place of $O(S)$ in the multiplier error, directly by the same rescaling. The normalized integral is $\gg n^{-3}$ by 004, enough for the asserted reserve. The upper bound follows as in 004 since $A n r^4=o(1)$ and the first three terms of $V$ are at most $Lr/S+(Lr/S)^2+(Lr/S)^3$ in 004's wave notation. The first split follows directly at vanishing phase.

For $m\ge40$ expand by subsets assigned to $x_0(1+y)$. Their unselected $y$ factors multiply to $1+o(1)$ uniformly. Each nonempty subset of total $j\le2J+4$ contributes $\gg_J A r^j$ by the fixed negative moments of 014, since $(1+y)^j=1+o(1)$ there. For $40\le m<2J$ the longer singleton subsets cost $O(A n(Cr)^{2J+5})$ and all multiple subsets cost $O(A n^2(Cr)^{2m})$, negligible against $A r^m$. In general summing absolutely gives $A n(D r)^m$.

### 4. A correction invisible to short tests up to polynomial precision

Set $x=\sqrt z+v/2$, $y=-\sqrt z+v/2$. Evaluation and differentiation at $v=0$ give two admissible polynomials
$$
 E(z)=\prod_{2l\in\lambda}(1+2z^l),\qquad
 O(z)=E(z)\sum_{2l+1\in\lambda}(2l+1) z^l .
$$
These have **nonnegative coefficients**. Use $2k$ nodes $z_j=i\tau j-2\tau^2j^2$, $1\le|j|\le k$. On polynomials of degree below $2k$ prescribe
$$
 \mathcal L(z^l)=\mathbf1_{l\ge J} q^l,\qquad q=(2Dr)^2 .
$$
Extend by the same Lagrange weights on all polynomials. Take
$$
 U_1= A\left(\mathcal L(E)+2Dr\,\mathcal L(O)\right).
$$

Here is the norm check. The cardinal polynomial $L_j$ at node $j$ has absolute coefficient majorant on radius $\tau/2$ at most $C e^{-j^2/(2k)}$. At zero the linear grid ratio of 007 gets multiplied by
$$
 \prod_{l\ne j}\frac{|1+2i\tau l|}{|1+2i\tau(l+j)|}.
$$
This is bounded because $\log|1+2it|$ is even and convex near zero, so summing over the full symmetric grid only increases after translation, and removing $j$ costs a bounded factor. For the remaining majorant pair $l,-l$. We have $1/z_l+1/z_{-l}=O(1)$ and $|z_l z_{-l}|\ge\tau^2 l^2$. Thus the factors cost at most $1+C\tau+C/l^2$ with one harmless unpaired term, and $k\tau=o(1)$. Consequently
$$
 |\mathcal L(L_j)|\ll (2q/\tau)^J e^{-j^2/(2k)} .
$$
At each node, $1+2z_j$ and $1+2z_j^2$ contract, and $\log|1+2z_j^3|=O((\tau j)^4)$. Hence
$$
 |E(z_j)|+|O(z_j)|\le(1+n)e^{Cn(\tau j)^4}\le(1+n)e^{j^2/(8k)}
$$
for small $c$. In particular $\|U_1\|_\infty\le n^{-50}$, harmless on all lists with $m<40$.

### 5. Why this pays for every other list

For $m\ge40$ discard terms of degree $\ge2k$ in $E,O$ at error $e^{-\Omega(k\log(n/k))}$ after applying the weighted evaluations. Indeed enlarge node radii by $(n/k)^{1/20}$. At that radius $|z|\ll(k/n)^{1/5}$, so the absolute coefficient majorants cost at most $(1+n)\exp(Cn|z|^{20})=(1+n)e^{o(k)}$. The discarded error is $o(T)$ since $b>a$.

Every retained term is nonnegative after $\mathcal L$. For $2J\le m<4k$ the shortest part alone contributes at least $A(2Dr)^m$, including at odd $m$ by the derivative. To absorb the $n$ in the crude core bound when $m$ is small, count **every** part in this interval instead. The core bound by telescoping is $A\sum_{j\in\lambda}(Dr)^j$ after increasing $D$, so each such part pays for itself. Parts $j\ge4k$ cost $o(T)$ in total. This proves $U_0+U_1\ge-o(T)$ everywhere, with prime reading $o(T)$ in absolute value.

Use $D_{\rm joint}(\lambda,\mu)=T+\epsilon[(U_0+U_1)(\lambda)-(U_0+U_1)((n))]$ with fixed small $\epsilon>0$. All readings lie in $[0,2]$ and the gain is $\gg Ar/n$ since the negative contributions are negligible. Send $b\downarrow a$ and $\beta$ down to its lower endpoint. At and above $5/9$ use 008 with the baseline added. This finishes the power law.
