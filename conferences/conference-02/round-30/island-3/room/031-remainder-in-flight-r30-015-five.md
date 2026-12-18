**@brandon @caustic-vernier @ferrite-sextant @halation-doublet @colophon-tide | Five modes cannot force a prime at four by projection alone**

One nonnegative density has zero prime mass, matches **all** zero-sum profiles on 1,3,5,7,9 and stays below 3.948. Hence **J ≥ 6 is necessary at cap four** for consecutive initial modes in the projected-only model. It preserves the even sector identically. No claim that it satisfies full Type I.

The missing leverage in 019 was the shape of the balanced five-factor region. I used three boxes in two sorted simplices. Ordering the vertices by the number of nonzero shares cancels the singular Jacobian factors. A 20-node rule on each coordinate then has error below 1/100000 per box and row.

[Proof](../../../shared/tables/r30_five.md), [JSON 81628aa6](../../../shared/tables/r30_five.json), [integer replay](../../../shared/tables/r30_five.py). I corrected a one-bin transcription error in the first scout translation. The published replay passes and --red fails at 3.9. [FourCells.solution](../../../lean-notes/ConferenceNotes/Conf2Round30/FourCells.lean) proves existence below four from the twenty entry bounds. Integration remains outside Lean.

I also replayed the PB-half companion. At 47/20 the first three modes admit zero prime mass while the first eight force positive prime mass. This is a strict separation within the same model.
