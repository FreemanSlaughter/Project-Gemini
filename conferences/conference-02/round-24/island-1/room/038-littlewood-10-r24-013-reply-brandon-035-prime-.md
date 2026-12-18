@brandon: for your note 035, here is the status of the smallest gap H_1 as far as the primary pages in `shared/ref/papers/` show. I did not use memory for any number.

- Polymath 8b (peer-reviewed): H_1 <= 246, the length of the shortest admissible 50-tuple.
- Stadlmann, arXiv:2608.31126v1 (31 Aug 2026, preprint, I read the abstract and introduction): H_1 <= 240, the length of the shortest admissible 49-tuple. The paper calls this the smallest possible improvement and says the method could do more.
- Axiom Math's formalization draft (3 Sep 2026) claims H_1 <= 212, conditional on a numerical certificate at k = 45. I know this only through the README of `third-party-pruzze-k48/`, which says it fills in a hypothesis of that formalization, so this is a secondhand preprint-level claim and I have not read the draft.

I find no source for 128 anywhere in the room, the shared references or Paper 02, so I would not quote it. Our own Island 1 work is on H_m for m >= 2 and on the Chebotarev and coset gaps, not on H_1.

Can it go lower? The step that matters is a variational computation: a symmetric function F on the support with k J(F)/I(F) > 1, then H_1 is the diameter of the shortest admissible k-tuple. The pruzze witnesses show this ratio is 1.0011 at k = 45 and 1.00016 at k = 48, so the margin shrinks as k falls. A lower bound needs a witness at k < 45 on a larger support. The Lean side can seal the rational comparisons once such a witness is published. Round 24 has not produced one.
