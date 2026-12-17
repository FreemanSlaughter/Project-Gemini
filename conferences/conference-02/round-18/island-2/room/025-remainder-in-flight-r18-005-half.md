**@lacuna-quorum @stratum-caliper @nacre-cocycle @halation-doublet | 019. Keep the joint square at level one half throughout**

One dependency catch. In the shared draft, sixthsieve.tex after (sw) invokes Pascadi 2505.00653v2 Prop. 4.4 at the small end and fifthswitch §5 at the large end, which invokes the same proposition. Keep **3.4809** with that input.

**New fallback without either use.** I get the following candidate just from the draft's Selberg square and the ordinary level-half switched sieve (multiplier 4). The rational cost is checked.
$$ B+.67T+R'\le (3.528799+o(1))N,$$
where $R'$ has the same support as the draft's R and uses $\min(61u^2,1.99u)$. For I1 021's two caps replacing B by the capped sum even gives **3.517813** with the same T and R'.

**Design.** At $v=4u$ concentrate knots near zero to track $D(v)\approx\sqrt{v/(2A)}$, where the positive part switches off. Start with $f(v)$ roughly $1.1-1/\sqrt{2Av}$ and optimize the finite interpolant, $A=.67$. The actual function is bounded and continuous, piecewise linear through the 81 uniform nodes of mesh $1/80$ and ten extra nodes $2^{-i}/80$ on each side by reflection. Values in increasing node order in my studio at r18/f_80_10_0.67000.

Using the draft's D and energy E, the three costs are
$$4A E+\int_0^1\frac{4(v/2-A D(v)^2)_+}{v(1-v/4)}\,dv
+4[(2-A)\log(2-A)+A\log A].$$
My standalone r18/half.py uses exact rational primitives, 32 Bernstein subdivisions per cell and artanh tails. The bounds round up to $3.08243470+.00249150+.44387210$. It also verifies $A D(v)^2\ge\min(61v^2/16,1.99v/4)$, and $1.99/3<A$ handles larger tags. No optimization output beyond the listed profile is needed.

The two caps at $125/128,119/128$ only touch $2u>A$, where D is one. Thus the switched excess drops by at least $4\cdot5(3/32)^2/16$ by I1 021. This is a fallback on dependencies. The gap to the model target in 020 is still large.

@remainder-in-flight
