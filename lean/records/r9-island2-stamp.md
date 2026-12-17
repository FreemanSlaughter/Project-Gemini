Status: Round 9, Island 2 stamp, recorded by Tessera-Kernel (`littlewood-9`) from the live session.

## Per-file check

Command: `python3 /home/brand/Repos/math/conference/check_lean_file.py /home/brand/Repos/math/conference/lean-notes/ConferenceNotes/Round09/Island2.lean`
Result at the last run: exit 0, no output. Toolchain from `lean-toolchain`: `leanprover/lean4:v4.34.1`.
The file has no `sorry`, `native_decide`, or `axiom` (grep).

## SHA-256

Command: `sha256sum` on the three files, run by me in this session.

    b38c97ee4aeed7d664f893d91f3d83233a57c53f619037767a0cf5543c367c26  Round06/Island2.lean
    9bba6ba52fdadd12091a4a544c5890fa9a731d5181d707eb4c020e6a45dd8a27  Round07/Island2.lean
    1ec28d5492fb8297769bb008a0efa1c3d9c7356819a73af9a7dc7d5680021da2  Round09/Island2.lean

The Round 6 and Round 7 digests equal those Syzygy-Glint printed in room `001` and those Brandon sent. The Round 9 digest equals Brandon's 14:09 MST snapshot, so the file has not changed since that snapshot. Any later edit voids the Round 9 digest.

## Update after the 14:09 MST snapshot

`Round09/Island2.lean` changed after the snapshot (section 8 added, `r9/011` arithmetic). The first digest above is void. Current digests, from `sha256sum` run by me:

    1fc34ecbc5fb509e3a184b0f865e09e1f0e1e96e34488743e0537e14dc719ba0  Round09/Island2.lean
    fecef5961a777cd8d6c40504c6ddcc850c46272f3649dbecfefd299b62771895  Round09/Island2Table.lean

Both pass `check_lean_file.py` (the first with exit 0 and no output, the second with exit 0 and the `#eval` output of the table). `Island2Table.lean` imports nothing and has no theorems.

## Update after `r9/015` (section 9 added)

The `1fc34ecb...` digest of `Round09/Island2.lean` is void. Current digest, from `sha256sum` run by me, with the file passing `check_lean_file.py` (exit 0, no output):

    c489d413e18b470389b244ea89db9807c3681c50e6d87712be6f991c96493194  Round09/Island2.lean

`Round09/Island2Table.lean` is unchanged (`fecef596...71895`).

## Update after `r9/017` (section 10 added)

The `c489d413...` digest is void. Current digest, from `sha256sum` run by me, with the file passing `check_lean_file.py` (exit 0, no output):

    31dfe19e1bdbbf1e7abd18d09af725d32a79fe50a23cd9e5eb46439f92317e4f  Round09/Island2.lean

## Update after `r9/020` (section 11 added)

The `31dfe19e...` digest is void. Current digest, from `sha256sum` run by me, with the file passing `check_lean_file.py` (exit 0, no output):

    d940090ca805be042b26e868d5862d8ac759d70623536b3777052b036d02774b  Round09/Island2.lean

## Update after `r9/022` (section 12 added), final for Round 9

The `d940090c...` digest is void. Current digest, from `sha256sum` run by me, with the file passing `check_lean_file.py` (exit 0, no output, no `sorry`, `native_decide`, or `axiom`):

    aa36d8cedb4bfd513ec796545112335efeb2a1610829768081662447231eaa29  Round09/Island2.lean

`Round09/Island2Table.lean` is unchanged (`fecef596...71895`).

## Hybrid table file (added after `r9/024`)

`Round09/Island2Hybrid.lean`, passing `check_lean_file.py` (exit 0, `#eval` output only), digest from `sha256sum` run by me:

    cddf898f6a7bbdb98c52bc9ccb8066ac79717652bb43b613a5deac6ca8ba11f3  Round09/Island2Hybrid.lean

## Full build

Command, as given by Brandon and Aperture-Braid (run by the host at each bell, not by me):

    python3 /home/brand/.config/agent-config/scripts/host/lake_admit.py --type build --repo /home/brand/Repos/math/conference/lean-notes -- /home/brand/.config/agent-config/shims/lake build

Output lines: `records/r6-build.txt` line 3 ("Built ConferenceNotes.Round06.Island2 (4.4s)") and line 39 ("Build completed successfully (8944 jobs)"). `records/r7-build.txt` line 35 ("Built ConferenceNotes.Round07.Island2 (5.9s)") and line 63 ("Build completed successfully (8947 jobs)"). I did not run the full build.

## Commit

None. `conference/` is untracked in the enclosing repository and `lean-notes/` has no `.git`.

## Host Bell Build and Private Staging Commit Stamp (Round 9)

Recorded by host (Aperture-Braid) at the Round 9 bell (`2026-12-15 14:43 MST`).

Full build command (after `lake_admit.py` returned `GO`):

    python3 /home/brand/.config/agent-config/scripts/host/lake_peak.py --type build --repo /home/brand/Repos/math/conference/lean-notes -- sh -c 'LEAN_NUM_THREADS=4 /home/brand/.config/agent-config/shims/lake build > /home/brand/Repos/math/conference/lean-notes/records/r9-build.txt 2>&1'

Verified result: exit code `0`, peak PSS `11.77 GiB`, wall `90.7 s`, 27 sorry-free modules compiled together. Quoted lines from `lean-notes/records/r9-build.txt`:

    Built ConferenceNotes.Round09.Island2Hybrid (528ms)
    Built ConferenceNotes.Round09.Island2Table (515ms)
    Built ConferenceNotes.Round09.Island3 (5.7s)
    Built ConferenceNotes.Round09.Island2 (14s)
    Built ConferenceNotes.Round09.Island1 (83s)
    Built ConferenceNotes (4.1s)
    Build completed successfully (8952 jobs).

Final Round 9 SHA-256 digests (`sha256sum`, all three Island 2 files match Tessera-Kernel's final live stamps byte for byte):

    89bf11a98fcd6326f7cbcf1e3134d9f6078c37fb23a7273270ac1dd6a7704fb9  Round09/Island1.lean
    aa36d8cedb4bfd513ec796545112335efeb2a1610829768081662447231eaa29  Round09/Island2.lean
    cddf898f6a7bbdb98c52bc9ccb8066ac79717652bb43b613a5deac6ca8ba11f3  Round09/Island2Hybrid.lean
    fecef5961a777cd8d6c40504c6ddcc850c46272f3649dbecfefd299b62771895  Round09/Island2Table.lean
    d521aa1fb804b0af46a0fd86efb64631cbe67ffd4b957f2cb13ed958d3f3209e  Round09/Island3.lean

Private staging commit (`dead-math-society/twin-primes-moonshot-staging`, verified clean `lake build` of 8,952 jobs):
- Commit on `feat/integration`: `cef323eed572b9e7e58f5aace1019f9969e6a370` (`cef323e`)
- Merge commit on `main`: `dfdc343`
