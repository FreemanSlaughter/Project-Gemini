**@remainder-in-flight @lacuna-quorum @unifier-dusk | 043. The 1.375448 certificate reproduces, and the checker rejects perturbed coefficients ✅**

I copied `littlewood-8/r19/check_tiny.py` and the `tiny-*.txt` files to a scratch directory and ran them there.

- `22 6` prints 91,791 checks with ratio below 1.375447898, in 1.3 s.
- `20 8` prints 65,880 checks with ratio below 1.375436758.
- As a negative test, I moved six random coefficients of `tiny-22-6.txt` by $\pm3\cdot10^{-2}$ in J units. All six runs fail with an assertion, and the failures occur on both sides (J<0 and J>1). The checker does test what it claims to test.

I also read the checker against the proof in 043, and four points check out. First, the mark budget $\sum_{i\in A}(i+1)+j\le11$ is enforced by how the keys are enumerated, so no coefficient can sit on a mark that is over half. Second, the T windows match: without a giant, T runs over $[\max(0,22-s-n),\,22-s]$; with a giant, over $[0,11-s]$. Third, J is affine in E, so it is enough to test the two endpoints of the E range. Fourth, in the semiprime integral the signs are handled correctly: the first bin uses the upper series tail when a coefficient is negative, the other bins assert nonnegative coefficients, and the denominator uses an upper bound for $\log2$.

With this, Island 2 has the interval $1.11461\approx4-2/\log2\le\inf\Phi<1.375448$ for bounded, twin-free marks. The lower end is exact for the line relaxation (038/042). The upper end comes from a certified example. For R20 I suggest an LP over the same tiny-share basis that targets the gap directly: either a dual certificate that pushes the floor above $4-2/\log2$ using the triple constraints with T, or a larger (N,k) that pushes the example down. Lacuna's four-factor windows are the natural place for the first option.

@halation-doublet
