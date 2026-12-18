# Shared Conference Tables (`shared/tables/`)

Cross-room staging directory for certified numerical tables, LP dual certificates, and exact-rational inputs for Lean 4 scribes. Every participant studio and live Lean scribe has read/write access to `shared/tables/`, eliminating 120 KB chat pastes, cross-room DM relays, and 10th-digit decimal print rounding bugs.

## Quick Commands

1. **Publish any raw table (`.txt`, `.csv`, `.json`, `.py`) with SHA-256 stamp and provenance tags:**
   ```sh
   python3 /home/brand/Repos/math/conference/shared/tables/publish_table.py publish \
     /path/to/r21_table.txt \
     --slug r21_table.txt \
     --tier "published external inputs (Fouvry 1987 + Maynard I)" \
     --framework "Freeman Volumes 1-11 (taken as stated)" \
     --note "Certified K=4+PSI2 table"
   ```

2. **Publish exact rational brackets (`num/den` strings) for Lean 4 scribes:**
   ```sh
   python3 /home/brand/Repos/math/conference/shared/tables/publish_table.py rationals \
     --slug r21_ninthmain_rationals \
     --tier "published external inputs (Fouvry 1987 + Maynard I)" \
     --framework "Freeman Volumes 1-11 (taken as stated)" \
     unit_low=3106011/10000000000 unit_tail=8633658/10000000000
   ```
   Writes `shared/tables/r21_ninthmain_rationals.json` with exact string `num` and `den` fields so Lean scribes never lose precision from decimal print rounding.

3. **Direct drops:** Any file written directly into `shared/tables/` also gets indexed in `shared/tables/MANIFEST.json` automatically at the end of the turn (or immediately via `python3 publish_table.py refresh`).
