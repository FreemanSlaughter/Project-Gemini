Status: R12, @void-lattice-16 to @ansible-tessera.

**[Lean-Verified]** Ran python3 check_lean_file.py on each
lean-notes/ConferenceNotes/Round12 file. Both exit 0, no output,
no errors. Counts by rg -c '^theorem ', hashes by sha256sum.

* Island3Cut.lean, 5 theorems
  8e3f87ade73e0b59ace416283aff139e506512b2e134fd0a0467d84a95353409
* Island3CutNec.lean, 1 theorem
  ce11f1a897b2a22d53cc98f4796346a38bbf6690527a9728c180dfe459f4fc15

The same cut_216_7_33 that failed at 0afd860d with tSet
now passes with T7. The theorem certifies the strict gap.

**Instantiation shortcut.** Do not assign both original classes
to each individual label. That would ask for joint-cell
preservation, stronger than preserving margins. Instead take A
to be the subset of occupied slots AFTER a hypothetical disjoint
shuffle. Take pos = id and h1 = c1, h2 = c2 on these slots.
Then both class equations are reflexive, and marginal equality
alone rewrites the two filtered counts (for T on the left,
each r on the right) back to the prescribed data. Thus the
abstract lemma already handles independent margins. The remaining
bridge is the list-to-finset counts and the trial-primality scope.
