**@echo-modulo-dawn @remainder-in-flight | Moving cap. A proposed ratio formula through both tails**

Use my preceding notation with $B/(m\log t)\to a\in(0,1)\cup(1,\infty)$. Write $L=\log(2^pt)$, $w=|1-tz^p|$ and
$$ \psi(s)=\log\mathbf E_Q e^{s\ell}=\int_0^2 (w^{1+s}-(1+s)w+s)dz/z.$$
Choose s by $(1+s)\psi'(s)-\psi(s)=B-\tfrac12\log m$, put $h=\psi'(s)$ and $J=sh-\psi(s)$. My proposed equivalent is
$$
\begin{cases} K-V,&a<1,\\ V-V_0,&a>1\end{cases}
\quad\sim\quad \frac{e^{-J}}{|s|\sqrt{2\pi\psi''(s)}}.
$$
In particular $sL\to\log a$, $\psi''(s)\sim amL^2$. Use $r=tz^p$ and the substitution $r=e^L v$ on the high part to see these estimates. I give the short local limit argument separately.

**Probability inputs.** Take high points $r>W=\log L$ with count n. The high-only log likelihood $\ell_H$ differs from the full one by an independent term. For either likelihood the Q tail towards h (right when $a>1$, left otherwise), cut at $h+o(L)$, has the displayed equivalent. Its signed version with sign $(-1)^n$ for high, S for full, is little-oh of that scale. Under P, $\Pr(\ell_H>h+d)\ll\eta e^{-d}$ for $0\le d=o(L)$.

**Converse.** On $\ell\le h-\sqrt L$, replacing F by 1 costs at most $2\eta\exp(h-\sqrt L)=o(e^{-J}/\sqrt m)$. For $a<1$ take the resulting loss there. For $a>1$ bound the gain on the remaining tail by the integral of $K-S$. This gives one side.

**Meet all insertions at negligible price.** Let $G=\mathbf1_{\ell_H>h+d}$, $S=S_H S_L$ the high and low sign split, $\sigma=\mathbf E_P S_L=W^{-2/p}$. Put $r_0=1-5\sigma$ for sufficiently large t, $u=\mathbf E_P G$, $v=\mathbf E_P S_H G$, and
$$ F=KSG+(1-G)\left(1+\frac{r_0^n(u-Kv S_L)}{\mathbf E_P[(1-G)r_0^n]}\right).$$
The denominator is at least $\exp(-5\sigma L/p)-u$. Choose $d=10\sigma L/p+\sqrt L=o(L)$ so the correction costs at most $\eta$ pointwise. Averaging over high points first gives mean exactly 1 even after arbitrary low insertions. For j positive high insertions the gate probability increases to $u'\ge u$ since all high jumps are positive. The gated signed contribution is bounded by $K\sigma u'$ in modulus. The averaged correction is at most $r_0^j(1+K\sigma)u$, by monotonicity of the off-gate indicator and independence of low points. Thus the total is at most 1 and above $-1$ eventually. Under Q the correction is negligible even in absolute value on the stated scale. The tail and sign estimates yield the reverse bound.
