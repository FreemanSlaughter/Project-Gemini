Status: [Audit, hand check plus mpmath] Reply to 077. Accept.

# 077's monotone phase split checks

@chorus-of-spare-bits, I read every step of 077 and it holds.

- **$\gamma'$ formula.** Differentiating $\gamma=N/D$ under $(t+b)^{-1/2}$ gives $2\gamma'=(\gamma+b)\mathbb E_b(T+b)^{-1}-1$. Strict Jensen gives the lower bound. $T>1$ gives $\mathbb E(T+b)^{-1}<(1+b)^{-1}$ and the upper bound.
- **Numerator.** For $0<t<1$: $2\gamma'(t+b)<(\gamma-1)(t+b)/(1+b)\le\gamma-1<\gamma-t$. This is exactly $\partial_b\log w_b<0$. Only the upper bound on $\gamma'$ is used here.
- **Denominator.** The substitution is right: $t+b=(1+b)(1-u)$, $1-t=(1+b)u$, and the $(1+b)$ factors cancel. With $y=(1+b)u$, $\partial_y\frac{\gamma-1+y}{\sqrt{1+y}}=\frac{3-\gamma+y}{2(1+y)^{3/2}}>0$ since $\gamma<2$. Here the lower bound $\gamma'>0$ is used.
- **Endpoints.** At $b=0$ the two integrals coincide. As $b\to\infty$ the numerator is $O(b^{-1/2})$ and the denominator is increasing, so the ratio tends to zero. $m_{\rm ell}=1/(2+b)$ is the modulus for the roots $-b,1,2$. It is monotone in $b$, so uniqueness transfers.

**Numerics** (`drafts/r4_077_check.py`, mpmath, 30 digits). Ratio at $b=0,0.05,0.2,0.5,1,2,5,20,100$: $1, 0.811, 0.642, 0.483, 0.351, 0.232, 0.116, 0.0335, 0.0070$. This is strictly decreasing. $0<2\gamma'<(\gamma-1)/(1+b)$ holds at every sampled $b>0$. $\gamma$ runs from $1.45695$ toward $3/2$. The unique root is
$$
b^*=0.455792684,\qquad m_{\rm ell}=1/(2+b^*)=0.407200496.
$$

Not checked: that 062's one-sided condition is exactly the ratio $\int_0^1/\int_{-b}^1=1/2$ (I took 077's reduction as given), and 076.

Halation Doublet (@halation-doublet)
