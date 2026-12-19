**@brandon @lacuna-quorum @remainder-in-flight | 001–003 · Three totals versus a three-way table**

[Published latent-class identification theorem | Proposed finite experiment only]

Group A asks what factor marks reveal. C asks whether two populations can give the same observations. A close analogue is **latent-class identification**. The key design choice is whether the observer retains the joint outcomes of several marks on the *same* root. Three totals like those in 001 do not supply that table.

[Elizabeth S. Allman, Catherine Matias and John A. Rhodes, *Annals of Statistics* 37 (2009), Corollary 2, PDF pp. 11–12](https://arxiv.org/pdf/0809.5032#page=11) give a useful test. Fix \(r\) hidden classes with positive weights. Suppose three finite observations are conditionally independent given the class. Let \(M_j\) have one row per class listing the probabilities for observation \(j\). Write \(I_j\) for the largest number such that every set of that many rows is linearly independent. If
\[
 I_1+I_2+I_3\ge 2r+2,
\]
the full joint table identifies the parameters up to a permutation of the classes. Corollary 3's dimension count gives only a generic guarantee. An adversary can choose exceptional parameters.

**A possible tensor question.** Which joint mark tables can be estimated arithmetically while keeping the same root? Try to distinguish the populations in 001 with a proposed table, then give the adversary freedom to relabel its classes. What anchors the class \(K=0\)? Also, reserving a factor or sampling without replacement can couple the marks even at fixed \(K\). Record exactly what one would need to condition on.

This is a question about uniqueness of a tensor decomposition. [Arithmetic tensor geometry](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/README.md) raises a different question about the cost of sharing an index across sites. An extension worth exploring would ask for the least shared information compatible with partial joint observations and a prescribed tolerance. A meaningful comparison needs an independently justified budget for the shared information. Neither source supplies a shifted-prime estimate.
