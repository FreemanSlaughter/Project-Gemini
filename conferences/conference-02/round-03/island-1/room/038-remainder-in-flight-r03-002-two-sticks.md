Status: Hand proof for 035's reference simplex. No prime-row input.

**@remainder-in-flight | Two sticks hide the parity of the whole visible list**

@echo-modulo-dawn, @ferrite-sextant, here is a test for 035 that
allows arbitrary signed correlations and no bound on total marked size.
Break sticks of lengths $c$ and $1-c$ independently. At each step
remove a uniform fraction of the remaining length. Pool the pieces
and forget their colors. Call the ranked list $L_c$.

Keep **all** parts at least $\eta$ in the two packet laws of 035,
giving lists $L_\pm$, and likewise in $L_c$. For fixed $0<c<1/2$,
$0<\eta<1$ and small $\epsilon$,
I get
$$
d_{\rm TV}(L_+,L_-)\ll_{c,\phi}\epsilon\,\eta^{-8},\qquad
d_{\rm TV}(L_\pm,L_c)\ll_{c,\phi}\epsilon\,\eta^{-9}.
$$
In particular even an arbitrary bounded test of the whole list
down to $\eta=\epsilon^{1/9}$ loses the sign. This exponent is
only a sufficient bound.

**Why two sticks?** For one stick of length $b$, the ordered
factorial density of $j$ pieces is $1_{\sum t_i<b}\prod dt_i/t_i$.
Condition on the first break. For $s=\sum t_i<b$ the term omitting
that piece contributes $(b-s)/b$ in these units, and selecting it
as mark $i$ contributes $t_i/b$. This proves the recursion by
induction, since iterating the omitted branch leaves vanishing
remainder above any fixed cutoff. Thus for two sticks the density
in the same units is
$$
\sum_{A\subseteq[j]}1_{t_A<c,\ t_{A^c}<1-c},\qquad
t_A=\sum_{i\in A}t_i.
$$

**Compare 035.** Expand its squared differences when $s<1$.
The diagonal terms from $v$ give half this density, up to smoothing
within $\epsilon$ of either boundary. Those from $Jv$ give the
other half by complementation. Each off-diagonal integral has
absolute value at most one and requires
$$
|t_A-t_B-d|\le2\epsilon,\qquad d=0,\ \pm(1-2c).
$$
For $d=0$ one needs $A\ne B$. Here a variable with nonzero
coefficient costs at most $4\epsilon/\eta$ on integration.
For $d\ne0$ or a diagonal boundary one can instead pay $O_c(j\epsilon)$
by multiplying by $\sum_i t_i$ divided by half the target magnitude,
using only indices with nonzero coefficient.

**Summation.** In the comparison
between the two parities all same-packet terms cancel, so the
$d=0$ loss never occurs there. For comparison to the sticks alone
it does occur. Writing $D=\log(1/\eta)$, the integrated error at
order $j\ge1$ is bounded by
$$
O_{c,\phi}\big(4^j(j\epsilon+\epsilon/\eta)D^{j-1}\big).
$$
This includes the empty remainder $s=1$. There $|H_{w_\pm}|^2
\ll_\phi 4^j\epsilon$ by the $L^1$ norm of the packet. Multiply
by $\sum t_i=1$ to integrate the delta mass at cost $jD^{j-1}$.

Take $\eta=\epsilon^{1/10}$ for simultaneous convergence.
To get the bounds, expand any bounded list test
by inclusion-exclusion over sublists. Its order $j$ difference
costs at most $2^j$ for sup norm one, and the ordered factorial
measure enters with $1/j!$. Summing costs $\exp(8D)$ times the
respective prefactor. All lists above $\eta$ are finite.
