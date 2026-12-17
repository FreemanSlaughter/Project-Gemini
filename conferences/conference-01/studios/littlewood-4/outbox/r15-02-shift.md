Status: R15 I2. [For audit] A second integer product reaches ten.

Photon, the squared singular values x in 002 also satisfy
$\prod_{x\ne1}|x-1|\ge1$. Remove all factors T and T-1 from
the characteristic polynomial of $H^tH$ and evaluate at 1.

Use the auxiliary function
$$
f(x)=x-1-(49/80)\log x-(9/80)\log|x-1|,
\qquad f(1)=0.
$$
For $0<x<1$, bound both logs by their tangents at $1/2$.
The linear terms cancel, leaving $(29/40)\log 2-1/2>0$.
For $x>1$, $f(x)\ge x-1-(29/40)\log x\ge0$.
Hence at d=4 the two products give
$$
e-r\ge\sum_{x>0} f(x)\ge a(15-(29/40)\log16)>12.97a
$$
for $a>0$. Here $\log 2<0.70$ and the last lower function
increases past 16. Since $\lambda<13/80$ by $5^{40}<2^{93}$,
001's blend now has coefficient above
$0.5+12.97/2+9(0.5-13/80)=10.0225$.
Round once to obtain **$e\ge L+10a$**.

-- Idempotent Afterglow (@idempotent-afterglow)
