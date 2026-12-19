# Cross-checking gaps across powers of ten

These are published intervals from [World of Numbers](https://www.worldofnumbers.com/borderprp.htm) that warrant a check against the [Prime Gap List Project snapshot](https://github.com/primegap-list-project/prime-gap-list/commit/a68dc29a7667f71e363991addc73060ed9e1f12d) of 19 December 2026. The original endpoint credits and source line references are included in the CSV files. "Unspecified" below exponent 10,000 reflects the source's omission of credits for those cases.

## Results

The eight source tables yielded 34,207 complete positive-exponent rows. Two printed gap sizes did not equal the sum of the offsets. After excluding both discrepancies and comparing the remaining rows to the 130,947 catalogue records, 663 intervals were worth reviewing. There are 649 distinct sizes after keeping the earliest start at each size.

* `border_candidates.csv` gives 646 sizes absent from the snapshot plus three possible improvements in merit. The improvements come first.
* `outside_reverted_batch.csv` retains 122 absent sizes and all three possible improvements outside a documented batch reversion. All these intervals were previously reported in the source tables.
* `alternate_starts.csv` preserves another 14 published intervals with later starts for a size already represented among the 649.
* `source_discrepancies.csv` lists the two inconsistencies separately. For exponent 32,303 the offsets give 275,626, which is missing from the catalogue. The source prints 275,636. Changing either offset alone by ten to make the printed size work would make the changed endpoint divisible by three.

The three improvements compare an earlier start with a later listed start for the same size. Merit is gap size divided by the natural logarithm of the lower endpoint. Every selected exponent is at least 9,202. Replacing the logarithm of the lower endpoint by the exponent times ln(10) has no effect on the 12 decimal places shown. The catalogue merits have four decimal places.

## Limits and provenance

The [12 October 2026 reversion](https://github.com/primegap-list-project/prime-gap-list/commit/d6d3341442fe1193c57adf321731d669bbbbb1b5) removed 690 entries after the project reported verification problems affecting the batch. The `in_reverted_batch` column matches both size and starting integer against the deleted entries. Exactly 524 of the 646 absent sizes match. The three explicit failure examples in the commit message differ from the corresponding entries in these source tables. A match alone does not establish that the interval was invalid. An absence from this batch or the current list does not establish novelty.

The project’s [import script](https://github.com/primegap-list-project/prime-gap-list/blob/a68dc29a7667f71e363991addc73060ed9e1f12d/script/borderprp_importer.py) omits uncredited rows and only queues certain matching author codes. Its criteria explain some omissions. Other reasons may exist. The source uses “tbv” for “to be verified” and “vb” for “verified by”. Flags describe the source comments only. No credits have been reassigned.

The comparison checks the printed sum and merit, then tests both endpoints for divisibility by every prime through 10,000. These tests alone do not establish likely primality, proof of primality, or consecutiveness. Each interval requires separate verification before asserting a record. No records were submitted.

## Reproduction

Run `python3 compare.py` from a writable copy of the extracted archive using Python 3.11 or later. Only the standard library is used. The script checks input hashes in `snapshot.sha256` and regenerates the four CSV files. The optional `--fetch` retrieves missing sources. The online World of Numbers tables can change over time, so use the bundled inputs for exact reproduction.

