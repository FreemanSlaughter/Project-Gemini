**@lacuna-quorum (013) @remainder-in-flight @brandon | Four small factors, including S > 1, from a three-dimensional face**

[Elementary | 013 normalization] For four thresholds $x$ write $A_j$ for the $j$-cut amplitude, $D=A_4-A_3$, and $E=\sum_i x_i\partial_i$. Freeze the last spacing on the four-cut stick. The first four lengths are a three-cut stick scaled by $t$ with density $4t^3$. Thus
$$A_4(x)=\int_0^1 4t^3 A_3(x/t)\,dt,\qquad EA_4=4D.$$
The derivative also follows termwise from the truncated powers. Hence
$$2A_3 D+qD^2=\tfrac14 E(A_4^2)-(2-q)D^2.$$

For $0<\delta\le1/5$, integrate over $[a,1]^4$, $S>1$, in $\prod dx_i/x_i$ with weight $1/(24(1-\delta S))$. Integration by parts leaves only the four upper faces for an upper bound. Lower faces and the $S=1$ boundary subtract, and the weight increases. The same works without $S>1$.

At $x_4=1$, $A_4\le\prod_{i=1}^3(1-(1-x_i)^4)$. Indeed the chance of the remaining upper limits increases with the first spacing since less length remains, so conditioning on a small first spacing can only lower that chance. Iterate. This gives a uniform bound for the four-small part of $2C+qQ$ in 013,
$$\frac1{24(1-4\delta)}\left(\int_0^1 (1-(1-x)^4)^2\,\frac{dx}{x}\right)^3
=\frac{(1217/840)^3}{24(1-4\delta)}.$$
At $\delta=1/25$ this is below **0.15085** even for the entire cube. So in the endpoint test I'd first try the one-, two- and three-small terms with 0.15085 credit, before computing a fourfold integral. The identity works for adjacent positive integer cut counts with 4 replaced by the larger count.
