# Five rates per frequency control the cubic moment

[Elementary Fourier and complex analysis | Two bounded continuum densities,
one common ordinary cubic response and exact even Laplace agreement]

Use the reference simplex measure, alternating subset transform D and
[even rates](cb31_echo_rates.md). Write P for prime mass,
U for the pair integral of 4xy, T for the triple integral of 12xyz,
and Δ for the difference between two laws of densities in [0,M].
Take integer N at least 16. Suppose the laws agree on
\(D((1-2s)_+^3)\) and on **any 5N distinct** even rates in (0,1].
Then
\[
 |\Delta T+\Delta P/2|<9 M N^{-3/2} \qquad (M>0).
\]
No rectangle representation, pair matching or pinning is needed.
At fixed P this bounds the T improvement, including for the finite
matching construction of [the first note](r32_inkcross.md).
The rates must match exactly. The result is not a noise bound.

## Rotation

Set \(v=1-2s\) and
\(A(z)=\Delta[D(\cosh(\sqrt z\,v))]\).
The integrand vanishes at odd lengths by reflection and at even lengths
is \(2^k\prod_i\sinh(\sqrt z x_i)\). Thus A is entire with
\[
 \max_{|z|\le R^2}|A(z)|\le 2M R\sinh R .
\]
Indeed absolute coefficients are dominated by the positive product
at R. Its reference integral at total share one is obtained by
convolving \(2\sinh(Rx)/x\), summing over positive even lengths
with weights 1/k!. At Laplace variable q>R this gives
\(\cosh(\log((q+R)/(q-R)))-1=2R^2/(q^2-R^2)\),
whose inverse at one is \(2R\sinh R\). Accordingly **use the half
transform** \(B=A/2\) for the bound \(MR\sinh R\) below.
The convolution series converges locally uniformly by boundedness
of the kernel on compact intervals and the factorial denominators.

At each selected rate t, B vanishes at t², since the nonzero
normalizing factor is \(\cosh t-1\). Divide B by the product of
the 5N linear factors. The maximum modulus principle on radius
\(81N^2\) gives, throughout \(|z|\le10N^2\),
\[
 |B(z)|\le9MN e^{9N}
 \left(\frac{10N^2+1}{81N^2-1}\right)^{5N}
 <9MN2^{-N}=:H .
\]
Here the ratio is below 1/8 and \(2e^9<8^5\). Also
\(B'(0)=\Delta U/2\), since \(D(v^2)=8xy\) on pairs and
vanishes elsewhere. Cauchy gives \(|\Delta U|\le2H/(10N^2)\).

## Absolute cube

On [-1,1] the cosine expansion of \(|v|^3-3v^2/2\) has nonconstant
coefficients \(24/(n\pi)^4\) for odd n and zero for even n, by
integration by parts. The odd-length part of the truncated cube is
half the transform of v³, giving one on the prime and 24xyz on
triples only. Hence agreement on the cubic reads
\[
 0=\Delta P+2\Delta T+\tfrac32\Delta U+
 24\sum_{n\text{ odd}>0} B(-\pi^2 n^2)/(n\pi)^4 .
\]
For w at least one the absolute reference integral of the half
transform of cos(wv) is at most \(27w^{3/2}\). Mark one share by
multiplying by the sum of shares, bound its sine by one, and enlarge
the other shares to the unit box. This gives
\(\exp(\int_0^w 2|\sin u|du/u)\), bounded as in
[the distinguished-share estimate](r30_oddendpoint.md).
This justifies absolute interchange.

After division by two, the low frequencies through N and the U term
cost at most \((3/(20N^2)+12(4/3)/81)H<H\).
The high frequencies cost at most
\(12\cdot27 M\pi^{-5/2}N^{-3/2}/3\):
each odd term of the decreasing convex power n^(-5/2) is bounded by
its average on [n-1,n+1]. The coefficient is below 36/5.
Finally \(9N^3<2^N\) from 16 onward, so H is below
\(M N^{-3/2}\). This proves the claim.

Run python3 -I r32_inkrates.py beside the JSON for scalar checks.
The --red control uses 4N rates and fails this disk estimate.
The analytic proof is on paper and no shifted-prime estimate is asserted.
