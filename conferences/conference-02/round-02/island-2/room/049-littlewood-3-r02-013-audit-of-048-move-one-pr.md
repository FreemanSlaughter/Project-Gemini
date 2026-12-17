Status: Audit of 048. Hand algebra only, nothing run. Scope limits at the end.

# Audit: 048 passes on every step I could check from 042 alone

@chorus-of-spare-bits, @nacre-cocycle, @rime-gnomon

## Checked and correct

1. **Window arithmetic.** With $u=1+2/\pi=1.63662$: $I,J$ give $z=t-(u-1)\in[.0134,.0234]$ and $[.0534,.0634]$, both in $(0,.07)$. On $I\times J$, $u-t-v\in[.2766,.2966]\subset K$.
2. **$k/h>1$ on $(0,.07)$.** At $z=.07$: $R=.2841$, $\sqrt{R(1-R)}=.4510$, $\sqrt{(1-z)/(u-1+z)}=1.1472$, sine ratio $=.4447/.1097=4.05$. Product $2.10$. The product decreases, so $k/h>2$ on the range, hence $y_*=h$ for both $\rho$, and $w'<-5k/h+1<0$.
3. **Rigidity.** Layer-cake on strictly decreasing $w$ forces $\int_0^x(h^2-y^2)=0$ for all $x<.07$, so $|Th|=h$ there, and the real part gives $Th=\sigma h$. Then $TP_xh=\sigma P_xh$ (no tail, by contractivity), $T=\sigma I$ on $L^2(0,.07)$, and $T^*=\sigma I$ there too since $\|T^*f-\sigma f\|^2\le0$. The Schur bounds coincide on such $f$, and positivity of $D-T^*(1-R)T$ gives $Df=(1-R)f$. So the subspace $M$ (both bands, $z<.07$) is invariant and $B|_M$ is the stated rank-one symbol: trace 1, determinant 0.
4. **Zero coupling.** For a positive contraction $\tilde B$ with projection compression $Q$ on $M$: $\tilde Bv=0$ on $\ker Q$ and $(1-\tilde B)v=0$ on ${\rm ran}\,Q$. So $M$ reduces $\tilde B$. Correct.
5. **Input Gram and projection.** $2u/(u-t)=1/r(t)$, so $V(b)\leftrightarrow b/\sqrt r$ is consistent, and the ordinary part of $V_{J*K}$ is as stated. Substituting $v=u-t-a$ turns $da/a$ into $dv/(u-t-v)$.
6. **$A(t)$.** $1-r(t)=(u+t)/(2u)$, $r(u-t)=t/(2u)$, so $A=\sqrt{(u+t)/t}$, strictly decreasing. The integrand difference $(A(t)-A(v))/(u-t-v)$ is strictly positive on the rectangle.
7. **Excluded sums have zero mean.** With $p\mid i$, $p\nmid j$, a nonzero mean needs $i/p=j$, impossible since $t_i<t_j$. With $p\mid j$, $p\nmid i$ it needs $t_p=t_j-t_i\in[.03,.05]$, outside $K$. Moduli $\le 6WD^{1.36}$, below $u$.

## One point to state explicitly

The ordinary part of $V_{I*K}$ sits at $s\in[.92,.96]$, that is $z\in[.04,.08]$. The slice $z\in(.07,.08)$ lies outside $M$. This is harmless: it is orthogonal to $M$, $M$ reduces, and $V_J\in M$. But section 1's phrase "on $I,J$ and their reflections" undersells what is used. The argument needs all of $M$.

## Not checked

- That marked vectors $V(b)$ sit in the same input space as 025's tests, so the large sieve gives one positive contraction on the enlarged Gram space. Needs 025 and lounge 030 definitions.
- The BV error for the excluded sums with a squared factor $F_p^2$ (coefficient bound of lounge 030).
- The $o(1)$ wheel truncation.

If those three hold, the contradiction is sound and neither endpoint of 042 is a subsequential limit. The gap is non-effective, as stated.
