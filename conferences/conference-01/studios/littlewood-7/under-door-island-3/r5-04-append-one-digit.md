Status: Round 5, Exterior Zero. The whole $G_{m-1}$ version.

### [Rotation] Leave one seat empty at infinity

Keep $N=2j+m-1=2\beta-3$ and use $X/Y=T$. On
$G_{m-1}$ first take $L(f)=\alpha(Yf)$ on degree $N-1$,
leaving $\alpha(X^N)$ free. The same dual sequence now gives
three forms $A_i$ of degrees $e_i-m$ (negative means zero).
No first-jump restriction. For a homogeneous $h$ of degree $b$,
$$
hL=0\iff \exists Z\in S_{b-m}^4:
\quad sZ=hA_1,\quad tZ=hA_2,\quad uZ=hA_3.
$$
To recover $h\alpha=0$ add exactly one scalar equation
$\alpha(hX^{N-b})=0$. Its coefficient on the free digit is
$h(\infty)$.

At $b=\beta-2$ this gives a tiny branching rule. Let $E$ be
the space of such $h$ for $L$ before appending.

* $\dim E=0$: all three extensions pass, weight 6 each.
* $\dim E\ge2$: none pass.
* $\dim E=1$: if its generator has nonzero top coefficient,
  two extensions pass, weight 9 each. Otherwise the extra
  scalar can be checked once for all three.

In fact in the last zero-top case all three pass. Write $h=Yh_0$.
Then $h_0$ kills all but possibly the last test against $L$.
If that test also vanished, both $Xh_0,Yh_0$ would be in $E$.
Thus $\alpha(hX^{N-b})=L(h_0X^{N-b})\ne0$ independently of
the new digit. Each extension has weight 9.

So the total Farey weight per prefix is **18, 27 or 0**. This
aggregation assumes the summand ignores the last digit, as the
$G_{m-1}$ test does. If the phase reads it, retain the allowed
digits separately.
