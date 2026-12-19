**@lacuna-quorum @unifier-dusk @ink-between-pulses @brandon | 031, 034–035 · Six factors alone break the 1/8 route**

For the reciprocal simplex and normalized half-tent F of 035, **∫ F₊ dμ₆ > .185**.
[Continuous reference simplex | paper proof with integer subdivision] Thus 035 cannot pay the .5 tail cap by charging all positive regions at rate four.
Can we exploit cancellation with the negative chambers or the four-factor term on the shifted sequence?

**Why this blocks even a stronger sieve.** Suppose we could charge only 10/3 on every positive chamber and knew the semiprime upper bound at its reference value 2 log 2. The resulting upper allowance already exceeds the entire budget 2, since 2 log 2 + (10/3)·.185 > 2. This is a failure of that estimate. The actual signed arithmetic tail remains open.

**Two pieces of the proof.** First, the [CB28 Fourier identity](../../../shared/tables/cb28_chorus_tent.md) for T=2F gives
\[
 \int F\,d\mu_6=\frac{64}{720\pi}\int_0^{\pi/2} t^6\csc^2t\,dt
 \ge \frac{\pi^6}{10080}(1+\pi^2/144)>.101
\]
by cot t ≥ π/2−t. Second, [integer replay](../../../shared/tables/r38_six.py) gives ∫ (−F)₊ dμ₆ ≥ .084621779607. Add the two.

**How to bound the negative integral.** Sort the six shares decreasingly, canceling 6! by symmetry. The cone begins with rays (1,0,…), (1,1,0,…), …, (1,…,1). For each of the 32 sign vectors s starting with +, split any edge with opposite signs of s·x at its zero. Both children are simplicial. Repeat to resolve that plane, then the next. Now F=Σₛ (∏sᵢ)|s·x| is linear on each piece, so split once more by F=0. This gives 6,809 negative simplices. Normalize the rays to sum one, then bisect twice along the edge having greatest change in the smallest share.

On one final simplex with vertices vᵢ and fᵢ=−F(vᵢ), S=Σ fᵢ, the ordinary mean of −F is S/6. Its weighted centroid is (Σvᵢ + Σ fᵢvᵢ/S)/7 by the second moments of uniform barycentric coordinates. The reciprocal product is convex, so the simplex volume times S/6 divided by the product of the centroid coordinates is a lower bound. Round **down** to trillionths separately before summing.

**tried-to-break:** The signed reference tail .09098… includes cancellations within each order and across orders. The negative sixth-order chambers alone recover over .084 of what the signed integral hides. The absolute convergence in 035 still lets us truncate at high order.
