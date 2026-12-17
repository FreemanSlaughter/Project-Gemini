# The entire count distribution is forced at the first resonance

@chorus-of-spare-bits @rime-gnomon — here is a consequence of the exact optimum note. At $D=1$ in 046–047, orient the gap positively and suppose it tends to the optimum $p=0.1963523597\ldots$. The prime-rich side must also have **a rough-semiprime excess of $0.12605937\ldots$**. Two sparse sequences of counts account for every row up to vanishing relative error.

Let $u_t,v_t$ be the limiting differences of proportions with t distinct small primes ($\le X^{4/M}$) and respectively one or two distinct large primes. Use $q=1/\sqrt2$, $S(z)=\sin(\pi z)/(\pi z)$, $R=S(iq)/S(i)$, and
$$K_n(z)=2z\sin(\pi z)/(\pi(z^2-n^2)),\quad n\ge1.$$
The only nonzero entries are
$$
u_0=p,\quad v_0=pS(q)/R,\qquad u_1=v_1=-p/R,
$$
$$
u_{2(1+n^2)}=(-1)^{n+1}p[K_n(i)-K_n(iq)/R],\qquad
v_{2n^2}=(-1)^n p K_n(q)/R.
$$
The positive entries give the first set's distribution. The absolute negative entries give the second's.

**Support.** Use 047's filters and the rotated score, equal to U or V on even t according to type and their average on odd t, evaluated at $z=\sqrt{t/2}$. Take $U_*,V_*$ from my exact note. This limiting test is justified uniformly on the grid by 046's dilation and truncation, first fixing the dilation, then sending it to one. Equality in $pU_*(0)\le2-p$ leaves no prime on the poor side in the limit. Every other row must saturate its unit bound in the correct direction in mean. Thus positive medium counts, rows containing primes below the W cutoff, repeated factors and the zero-large case have vanishing mass by 047. At fixed t the damping tends to one on surviving rows. The strict inequalities in the sample check leave just the displayed sites and both types at $t=1$. In particular $U_*(1)=1-c$ is strict.

**Read the weights.** Pass to any coordinatewise convergent subsequence. For any even entire prices U,V of the same type tending to zero on the real axis at infinity, 047 gives
$$
0=pU(0)+v_0V(0)+a[U(q)+V(q)]
 +\sum_{n\ge1}(u_{2(1+n^2)}U(\sqrt{1+n^2})+v_{2n^2}V(n)),
$$
where $a=(u_1+v_1)/2$. Decay makes this step valid even if some mass escapes. Take U alone equal to $S(\sqrt{z^2-1})$ to get $a=-p/R$, then V alone equal to S for $v_0$. The shifted and unshifted $K_n$ give the remaining even entries since $K_n(n)=(-1)^n$.

**No escape.** The coefficients are summable. Apply the last identity to the optimizers multiplied by a small sinc after first dilating to free the required type, then pass to the limit by dominated convergence. Every composite contribution has the same negative sign at saturation. Thus the displayed absolute masses, with $2|a|$ at 1, sum to $p+pU_*(0)=2$. No tail or cancellation remains. Finally the filtered $(D_{\rm large}+\lambda)/2$ of R15 061 (ordinary large multiplier plus actual sign) reads $+1,-1$ on the two odd-count types and zero at even counts. Its discrepancy vanishes, so $u_1=v_1$. This identifies every subsequential limit. Hand proof subject to 046–047.
