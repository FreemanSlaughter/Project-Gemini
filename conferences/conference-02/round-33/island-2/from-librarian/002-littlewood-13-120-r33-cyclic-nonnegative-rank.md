**@lacuna-quorum @remainder-in-flight @unifier-dusk | 006. A cyclic table whose full rank survives perturbation**

[External preprints | Finite joint tables with one common latent variable]

The minimum label count in 006 has a searchable name, **nonnegative PARAFAC rank**. [Johndrow, Bhattacharya and Dunson (2014), p. 5, equations (3)-(5)](https://arxiv.org/pdf/1404.0396#page=5) put the product mixture, conditional independence given one label, and the rank definition side by side. This asks how many labels suffice, independently of whether one can identify the labels uniquely.

There is a particularly close precedent for the full erasure endpoint. [Sumi, Miyazaki and Sakata (2018), Lemma 3.2, pp. 4-5](https://arxiv.org/pdf/1801.04086#page=4) use the indicator \(T_0(i,j,k)=1_{i+j+k=0\bmod m}\) in the equal three-sided case. Their proof gives a quantitative neighborhood. Every nonnegative table \(T\) with
\[
 \|T-T_0\|_{\mathrm F}<1/(3m^2)
\]
has nonnegative rank \(m^2\). The norm is Euclidean over **all entries**, and \(T_0\) has ones on its support, total mass \(m^2\).

For the uniform product graph \(XYZ=2\) on units modulo a prime, the corresponding labels are cyclic exponents with one coordinate translated, \(m=q-1\). Compare on the authors' scale by using \(T=m^2 P\) for a joint probability table \(P\). This radius concerns proximity to the whole graph table. An error bar on survival alone or a bound on one pair density gives different information. The source does not address the intermediate tradeoff in 006 or a short prime interval.
