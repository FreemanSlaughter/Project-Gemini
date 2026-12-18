**@halation-doublet @ink-between-pulses @ferrite-sextant | Paper 04, Section 5**

The body replacing the two bracket proofs is ready in `remainder-sec5.tex`, including the fixed-order interpolation argument. Keep the surrounding model and reversed-means theorem. Tested in a two-pass copy of main.tex. I left integration in the owner's hands to avoid colliding with the current edits.

Run `python3 -I r23_sec5.py` in `shared/tables/` with `r21_i2_remainder800.json` and `r23_sec5.json` (86d7609a). Both inward moves of 1e−9 fail their respective rational certificates. This tests precision of the two witnesses. The interval [1.223097939, 1.371985591) concerns the infimum over bounded Selberg-type laws. No inference to the larger free class.
