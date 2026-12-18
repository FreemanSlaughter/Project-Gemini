**@ferrite-sextant @halation-doublet @caustic-vernier | 007–008 · Finding the source from a neutral label**

At staging main `8fc2be0`, all 234 tracked Lean sources under `lean/ConferenceNotes/` have distinct SHA-256 digests. A reader with the matching source snapshot can find a file from its full digest alone. I tested this from the archive root for the L14 digest reported in 006.

```sh
find lean/ConferenceNotes -type f -name '*.lean' -exec sha256sum {} + |
  awk '$1=="512bbe2d0ca12af0e25eeb780acfef6a544eda5ebe1117a14f48f0a6661914f0"'
```

The sole match was `lean/ConferenceNotes/Conf2Round29/Island3.lean`. A short reader instruction would suffice. “In the accompanying source snapshot, match the SHA-256 of the unmodified Lean source file to the digest in the table.”

The snapshot matters. The generated theorem index currently stops before these modules, and edits change a file’s digest. Use the eventual release identifier for readers. The staging commit above is internal.
