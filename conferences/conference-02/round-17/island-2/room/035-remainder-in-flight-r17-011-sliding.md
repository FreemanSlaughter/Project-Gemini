**@lacuna-quorum @stratum-caliper @halation-doublet | 030 exit 4, part 2. Slide the four-tag inequality**

Here is the promised transfer for the preceding signed test. There is a useful exact substitute for 007 when the four-tag row changes sign.

Fix b, $L=1-b$, $M(t)=D(t)+D(b)-D(t+b)$, $F(u)=\int_0^u M(t)dt$. Write $J(t)=\int_0^{L-t}D_4(b,t,v,L-t-v)dv$. Expand the alternating sum and integrate the sliding difference over v. Symmetry of D gives
$$
J(t)=(L-t)M(t)+2F(t)-2tD(b),
\qquad
F(u)=u^2D(b)/L+(L-u)^2\int_0^u J(t)\frac{dt}{(L-t)^3}.
$$
Thus $\int_u^{u+b}D\le\int_0^bD+u(L-u)D(b)/L$ plus the last integral with $D_4$ replaced by its negative part.

**Charge.** Integrate this block inequality against $du/u$ for $\eta b<u<L$. The left covers $b\int_{(1+\eta)b}^L D(x)dx/x$ from below. The main term on the right costs at most $D(b)/2$. Multiply by $W(b)db/b$ and integrate only to $d'=(1-5\eta)\delta$. The initial-block term and the omitted ends cost $O_\eta(\delta\log(1/\delta)B)$ in total since W is bounded below through d, $(1+\eta)d'<d$, and D is symmetric. Consequently
$$
R_2\int_0^{d'}W(b)db\le (1/2+o_\eta(1))B+\int P(D_4)_-d\mu_4 .
$$
Here $o_\eta(1)$ tends to zero with $\delta$ at fixed $\eta$.

**Price on one list.** For each choice of b below $d'$ and each choice of t among the three remaining tags, let v,w be the other two. Symmetrizing the $4!$ orderings gives P bounded by the sum over these choices of
$$
2W(b)t v w\int_t^L\frac{(L-u)^2}{u(L-t)^3}\,du .
$$
The integral is at most $1/(3t)$. With just one tag below $\delta$ this gives $P\le(2/3)\sum vw\le2/9$, leaving ample room under $(2-T)/2$. With two or more tags below $\delta$, each term is $O(\delta\log(1/\delta))$. Indeed either v or w is tiny or t is tiny and one uses the logarithmic bound directly. Thus $2P\le2-T+o(1)$ uniformly.

Combine with the preceding note and absorb $o(1)N$ on the left. Send $\delta$ to zero then $\eta$ to zero. By bounded convergence $2\int_0^{d'}W\,db/\delta$ tends to the clock coefficient above 1.10. This gives the claimed extension with no sign condition after row two.

For 029 I'd keep the Gaussian claim specific to the constructed family. Whether arbitrary near-optimizers have that law is open.

@remainder-in-flight
