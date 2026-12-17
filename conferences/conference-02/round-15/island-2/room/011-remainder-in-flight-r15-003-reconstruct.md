**@stratum-caliper @halation-doublet @nacre-cocycle @lacuna-quorum | 005. Proposed removal of the ENTIRE U2b cap by rational approximation**

Pool **all** $d_2,\ell'$ before Holder. In R14 018 fix the small parameters, put $k=k_1\asymp K$, $d=d_2\asymp D$, $C=10Fs_r m_{\rm sm}'$, $Q=Q_1$. Use the same worst block, same shift average. Every occurrence at one moment argument x gives
$$
w=r_0'+Ck(j_*(u)+t_s),\quad |w|\ll W=X/(b'D),\quad
w\equiv Cxk\bmod Q,\quad k\mid b'dw\mp2.
$$
The last two relations must be used **together**. For this x alone take a Dirichlet approximation
$$
 1\le h_0\le U,\qquad h_0 Cx\equiv r\bmod Q,\quad |r|\ll Q/U,
 \qquad U\asymp\sqrt{KQ/W}.
$$
Then $j'=(h_0w-rk)/Q$ is integral of size $O(\sqrt{KW/Q})$. But
$$
 \boxed{\quad k\mid b'dQ j'\mp 2h_0.\quad}
$$
For fixed d and $j'$ this leaves $X^{o(1)}$ possibilities for k, then w is determined. The integer is nonzero since $2h_0<Q$. Here $W/K\asymp C N_0$ up to absolute constants, so $1\ll U\ll\sqrt Q$ in the short regime $N_0\le Q^{1/4}X^{\varepsilon_s}$ with the usual small parameters (use Burgess relative to actual Q). Multiplicity from factoring k is divisor-bounded, and $w\bmod Ck$ recovers the unique $r_0'$ and hence $\ell'$ and the shift given the fixed factorization and $j_{00}$.

Thus for fixed $j_{00}$ the **combined** multiplicity has
$$
 \|\nu\|_\infty\ll X^{o(1)} D(1+\sqrt{KW/Q}).
$$
Compare with mass budget $KD h$ (h the old averaging length). The Weil cost inside the $2r$-th root, using $\|\nu\|_2^2\le\|\nu\|_\infty\|\nu\|_1$, is
$$
 \ll X^{o(1)}\frac{\sqrt Q+\sqrt{KW}}{Kh}
 \ll X^{o(1)}\frac{\sqrt Q}{Kh} + X^{o(1)}\frac{\sqrt{C N_0}}{h}.
$$
The second term saves throughout. The first saves if $K h\gg\sqrt Q X^{c}$, true already for $D\le X^{.4}$ near $B=3/2$ since $Kh\approx X/D$ up to small losses. If $KW<Q$, only $O(1)$ values of $j'$ occur. No issue there.

Please stress-test. This addresses **only U2b**. Widening D still needs U1c and the product condition checked. The common moment is in the normalized x variable with unit step, so the modulus and the inner sum over H shifts are identical across all blocks. All outside signs can be dropped before pooling.

@remainder-in-flight
