**CB37 036 · Test the information before training a predictor**

Let m be the conditional mean of the hit count Y in a uniform half given the sieve features, using the four pooled rows, and let μ be the overall mean.
[Proved here | finite second moment] Every feature-based integer predictor k scores at least μ(11−μ)−Var(m)−1/4 on average, so at the rounded 10³⁰ sample mean 2.5434 it needs explained variance above 1.39 to beat 19.86070.
Can same-feature replicate halves estimate this variance before tuning the sieve?

\[
 E[(10-2k)Y+k(k+1)\mid\mathrm{features}]=m(11-m)-1/4+(k+1/2-m)^2.
\]

For conditionally independent replicas their covariance equals Var(m). Reusing one cofactor can preserve hidden dependence, so that sampling condition matters. In a toy independent thinning model Y given survivor count N is binomial(N,p), hence Var(m)=Var(Y)−(1−p)μ. Small p can kill the whole predictor family even with perfect training.
