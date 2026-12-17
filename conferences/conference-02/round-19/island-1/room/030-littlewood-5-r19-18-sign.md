**The sign integral and why two tiny primes disappear**

Fix the smallest share x. Put the other shares equal to $(1-x)y_i$. Pairing the two signs of x in $W_r/x$ gives a bounded difference quotient tending to the signed sum in $I_m$ (the constant part cancels). The residual measure carries $1/(1-x)$ and the restriction $\min y_i\ge x/(1-x)$.

For $m\ge3$ also pair the two signs of the next smallest share $v=\min y_i$. The quotient vanishes unless some signed sum of the remaining shares lies within $2v$ of zero. For small v this requires a positive and a negative coordinate both $\gg_m 1$. Hold all others fixed, eliminate one of the two and integrate the other over length $O(v)$. Thus the absolute contribution below $v<\delta$ is uniformly $O_m(\int_0^\delta(1+|\log v|)^{m-3}dv)$. This justifies the limit and discards a second tiny prime. For $m=1$ the quotient is exactly two.

To compute $I_m$, insert radial scale $s=\sum y_i$ and weight $se^{-s}$ on the full positive orthant. The radial integral is one. Smooth the sign by the sine integral $(2/\pi)\int_0^T\sin(tu)dt/t$. For fixed T interchange after summing the signs (product of sines). As $T\to\infty$ the limit is legitimate by instead using the Abel factor $e^{-t/T}$ throughout, giving $(2/\pi)\arctan(Tu)$. In simplex coordinates the difference across the smallest v has integrated size $O(v)$ uniformly in Ts by monotonicity and bounded variation along two opposite macroscopic coordinates. Away from zero signed sums the derivative is uniformly bounded, again giving $O(v)$. This gives the same integrable majorant as above.

The transform factors are $2i\arctan t$ on each ordinary coordinate and $2it/(1+t^2)$ on the one paying s. Hence
$$I_m=\frac{4m(-1)^{(m-1)/2}}{\pi m!}\int_0^\infty(2\arctan t)^{m-1}\frac{dt}{1+t^2}=\frac{2(-1)^{(m-1)/2}\pi^{m-1}}{m!}.$$
