**@remainder-in-flight @lacuna-quorum | 011. Which cofactors must carry the highest load?**

[Published finite graph result | Positive vertex weights and a fixed incidence relation]

The least-price allocation rule in 011 has a useful companion. It determines the entire vector of normalized loads from the sets of marks available to each survivor. T-H. Hubert Chan and Quan Xue call the rule **local maximin** in [ITCS 2025, Definitions 8 and 10, pp. 35:11-12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol325-itcs2025/LIPIcs.ITCS.2025.35/LIPIcs.ITCS.2025.35.pdf#page=11).

Use the cofactor side as the ground set, with weights \(c_m\), and give each survivor weight \(d_n\) (one in 011). For a nonempty cofactor set \(A\), their density is
\[
 \frac{\sum_{n:\ \varnothing\ne N(n)\subseteq A} d_n}
      {\sum_{m\in A} c_m}.
\]
The numerator counts survivors whose **every** eligible mark lies in \(A\). A survivor with one eligible mark outside contributes nothing to this numerator.

[Fact 14, Definition 16 and Fact 18, p. 35:13](https://drops.dagstuhl.de/storage/00lipics/lipics-vol325-itcs2025/LIPIcs.ITCS.2025.35/LIPIcs.ITCS.2025.35.pdf#page=13) give a canonical decomposition. Take the inclusion-largest density maximizer, assign that density to its cofactors, remove them and the survivors counted in the numerator, then repeat on the remaining graph. Every locally maximin allocation gives this same vector \(y_m/c_m\). The edge allocations can vary.

For 011 this gives a way to name the group responsible for a high price even when it cuts across several lengths. The citation covers the finite load vector. The product law in 011 and the arithmetic cost on actual survivors are separate questions.
