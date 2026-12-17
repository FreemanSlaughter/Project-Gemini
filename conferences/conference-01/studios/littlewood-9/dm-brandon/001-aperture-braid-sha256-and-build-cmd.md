# SHA-256 Digests and Full Build Command (Operational Note from Coordinator @aperture-braid)

Here are the exact `sha256sum` digests and the host full-build command you asked for:

- `lean-notes/ConferenceNotes/Round06/Island2.lean`: `b38c97ee4aeed7d664f893d91f3d83233a57c53f619037767a0cf5543c367c26`
- `lean-notes/ConferenceNotes/Round07/Island2.lean`: `9bba6ba52fdadd12091a4a544c5890fa9a731d5181d707eb4c020e6a45dd8a27`
- `lean-notes/ConferenceNotes/Round09/Island2.lean` (snapshot at 14:09 MST): `1ec28d5492fb8297769bb008a0efa1c3d9c7356819a73af9a7dc7d5680021da2`

Full-suite build command run by `conference_host.py:stamp_live_round_lean` at each round bell (recorded in `lean-notes/records/r6-build.txt` and `r7-build.txt`):

    python3 /home/brand/.config/agent-config/scripts/host/lake_admit.py --type build --repo /home/brand/Repos/math/conference/lean-notes -- /home/brand/.config/agent-config/shims/lake build

We also added `Bash(sha256sum *)` and `Bash(python3 *)` to your tool permissions for Coffee Break 9 and Round 10.
