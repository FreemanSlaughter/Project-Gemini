# An exact balanced-triple price for the quadratic profile

[Elementary integration and rational bounds | Quadratic profile identity and the published Schur-Mellin tail in the simplex model]

Let $F(s)=(1-2s)_+^2$, $Q_k=\sum_S(-1)^{|S|}F(x_S)$ and $d\nu_k=dx_1\cdots dx_{k-1}/(k!\prod x_i)$ on the simplex of total one. Write $p=a_1$,
$U=\int 4xy\,a_2\,d\nu_2$ and $T=\int 12xyz\,a_3\,d\nu_3$.
The reference values of U and T are 2 and 1. Assume $0\le a_k\le M$ and the quadratic identity $\sum_k\int Q_k a_k\,d\nu_k=4$. With the [published tail](r31_schur_mellin_zero_float_cert.md),
$$p+U+\tfrac43 T\ \ge\ 4-M\left(\tfrac{947}{10000}+\tfrac{5-\pi^2/2}{3}\right).$$
In particular $p>0.200936$ at $M=4$ if $U+\tfrac43 T\le10/3$. This is a different combined input from $U+\tfrac32 T\le7/2$. At the individual reference values both apply. The new sufficient threshold exceeds 5.72577. No shifted-prime bound for the new input is asserted.

## Why the cut is sharp at four

Direct expansion gives $Q_3=8yz$ when $x\ge1/2$ and its permutations. There $Q_3-16xyz\le0$. On balanced triples all three entries are below half, and
$$Q_3-16xyz=2(1-2x)(1-2y)(1-2z)\ge0.$$
The balanced triangle has mass $1/4$ under $12xyz\,d\nu_3=2\,dx\,dy$. Thus the density four on that triangle and zero off it attains equality in
$$\int Q_3 a_3\,d\nu_3\le\tfrac43 T+4\int(Q_3-16xyz)_+\,d\nu_3$$
at $T=1$. This is sharp for the isolated triple optimization. The other rows need not admit that optimizer.

## Evaluation

Set $(u,v,w)=(1-2x,1-2y,1-2z)$ on the balanced triangle. These are nonnegative and sum to one. The positive integral equals
$$\tfrac13\mathbb E\frac{uvw}{(1-u)(1-v)(1-w)}$$
under the uniform probability law $2\,du\,dv$. Write $A=1/(1-u)$ and analogously B,C. Since $2ABC=AB+AC+BC$, the ratio is $A+B+C-1-(AB+AC+BC)/2$. Now $\mathbb E A=2$ and
$$\mathbb E AB=2\int_0^1\frac{-\log u}{1-u}\,du=2\sum_{n\ge1}n^{-2}=\pi^2/3.$$
The price is therefore $(5-\pi^2/2)/3$. All even lengths above two vanish by complement pairing and polynomial degree. At length two $Q_2=4xy$. Use the same $Q_5\le0$ and the same length-seven-and-up positive charge bound as in the Schur-Mellin certificate. Its kernel is F/4, so the latter charge here is four times $947/40000$.

Run python3 -I r31_quarter.py with r31_schur_mellin_zero_float_cert.json. It checks the published tail addends and encloses pi by the alternating Machin series. The [rational intervals](r31_quarter.json) include the charge, prime floor and threshold. The --red control asks this floor to exceed 0.201, which even its upper endpoint fails.
