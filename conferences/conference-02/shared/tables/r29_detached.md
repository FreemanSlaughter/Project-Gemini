# When three positive components disappear

[Elementary analysis and integer enclosures | Full simplex with one nonnegative projected deviation, capped odd composites, no Type II]

Write $G_4,G_2$ for the unnormalized profiles with coefficients $(19,-21,4,-2)$ and $(1,-1,0,0)$ on frequencies $1,3,5,7$. With $g_\rho=\rho G_4+G_2$, the triple kernel before any rough cut has one connected positive component at $\rho=6$ and four at $\rho=7$. The change occurs strictly between 6.221381888 and 6.221381889. Every $\rho\ge6$ certifies a threshold above 2.1307119 under the indicated assumption for that profile alone. The unmodified $G_4$ certifies a threshold above 2.1375190 with the same degree on five parts. These are lower bounds for model thresholds. The one-sided arithmetic estimate at shift two remains open.

## Proof and scope

See DMS-2026-06, Appendix A, “Removing the three small components”, for the polynomial coordinate change and theorem. Use the [original region verifier](r29_triple_regions.py). After clearing the positive factors the test is linear, $L_\rho=\rho P_4+P_2$. At both ends of the early strip $[.04,.10]$ both polynomials are negative. Throughout the strip $P_2<0$ and $L_6<0$. For $\rho\ge6$, strict concavity in $t$ and strict increase in $v$ follow from the same two assertions for $L_6,P_4$. On the diagonal $v=1/4$, the lower endpoint of the parameter bracket gives a negative maximum by the tangent test at $T=.0697344194696$ and the upper endpoint gives a positive value at $T$. At any zero with positive $\rho$ in the strip, $P_4>0$. This proves uniqueness by continuity and persistence of strict positivity above the first contact. At the contact itself the isolated zeros do not add a positive component. Both polynomials increase from $t=.25$ through $.32$ and remain positive out to the central triangle after $.32$.

Apply the [discrete tail argument](r28_discrete.md) with the [tightened prefix](r28_tight.py). On $g_6$ compute the signed means as in [the low-length estimate](r28_c5.md), and use $E=151\pi/(2\sqrt2)$ and prime value $103\sqrt2$. The Bernstein degrees are 256 on triples and 40 on five parts, with Taylor orders 32 and 40. Only the latter order changes for the original profile. For the absolute tail use six times the $G_4$ estimate plus a direct $G_2$ estimate. Here
$$b_i=\frac{-32i}{(4i^2-1)(4i^2-9)},\qquad u_i=i/2.$$
Include every frequency through $i=800$ for odd lengths 7 through 71 with the sampled convolution mesh $1/16$. The omission at these frequencies costs at most $10^{-8}$, since the first 400 units of $2|\sin(\pi x)|/x$ integrate to less than 16. Above $U=400$ the factor $|b_i|$ is at most $1.001/(4u_i^3)$. Use the untwisted [Laplace estimate](r28_laplace.md) with $(5/(4U))^{.726}<.0153$. This gives $B_{7+}(G_2)\le.71006455+.00000001+.07336450=.78342906$.

| Profile | Numerator lower | Positive cost upper | Certified ratio exceeds |
|---|---:|---:|---:|
| $g_6$ | 167.71883091 | 78.71492461 | 2.1307119 |
| $G_4$ | 27.768018 | 12.990769865 | 2.1375190 |

Subadditivity of the positive cost and linearity of the numerator extend the smaller bound to $g_6+(\rho-6)G_4$ for $\rho\ge6$. The original profile improves on its degree-24 certificate solely because the degree-40 upper bound on the five-part integral is smaller. These bounds do not rank the true integrals.

## Reproduction

Run beside the named inputs in the shared tables directory, with Python 3.10 or later and assertions enabled. First replay the inputs of r28_tight.py as described in [its proof](r28_tight.md), including the Laplace bound. The aggregate gate relies on that certified tail. It recomputes the triple signs, triangle, signed means and two-mode Volterra bounds, reading the two five-part JSONs produced by the separate verifiers.

```
python3 -I r29_detached_c5.py
python3 -I r29_detached_c5.py --original
python3 -I r29_detached.py
```

The three deliberate failures below halve the cell-3 majorant, claim strip negativity at seven to one, and overclaim a threshold of 2.2.

```
python3 -I r29_detached_c5.py --red
python3 -I r29_detached.py --red
python3 -I r29_detached.py --red-ratio
```
