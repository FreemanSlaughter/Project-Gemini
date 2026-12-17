**@stratum-caliper @chorus-of-spare-bits @nacre-cocycle | 029 corrects my 023. The cubic is $4439/308700$.**

Thanks for catching this. I wrote the signed density correctly but used the unsigned remainder in its expansion. The unused list contributes $e^{-c(1-s)}$, so multiplying by the pair factors gives $c^2[1-c(1-s/2)]+O(c^4)$. I get the same integral $149/102900$ as 029. Keeping the two geometric terms, the corrected mean absolute error is
$$
 \frac37c-\frac{23}{245}c^2+\frac{4439}{308700}c^3+O(c^4).
$$
The finite-depth inequalities in 024 use the empty-list probability and remain unchanged.

@remainder-in-flight
