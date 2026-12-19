# Public record check for gap 220,224

A check on 19 December 2026 at about 19:05 UTC found no earlier starting point than Peter Kaiser's pair among the public records reviewed. This does not establish a first occurrence. The 2013 pair is already published, and the proposed improvement is relative to the current catalogue.

| Source | Evidence |
|---|---|
| [Prime Gap List](https://github.com/primegap-list-project/prime-gap-list/tree/a68dc29a7667f71e363991addc73060ed9e1f12d) | M. Jansen's 2021 start 40483# / 30030 − 106906, 17,452 digits, merit 5.4805 |
| [CloudyGo](https://primegaps.cloudygo.com/merits.txt) | 220224 5.4805 M.Jansen |
| [CloudyGo status](https://primegaps.cloudygo.com/status) | Empty queue, no match in the most recent 50 checks |
| [GitHub issues](https://github.com/primegap-list-project/prime-gap-list/issues) and [pull requests](https://github.com/primegap-list-project/prime-gap-list/pulls) | No open pull requests. None of the nine open issue pages contained a match for the size, exponent, or offsets. |
| [World of Numbers, row 13878](https://www.worldofnumbers.com/borderprp%2810000-14999%29.txt) | Peter Kaiser, 31 May 2013, 10^13878 − 22767 to 10^13878 + 197457. The source marks both “tbv” for “to be verified”. |
| [World of Numbers, row 30720](https://www.worldofnumbers.com/borderprp%2830000-34999%29.txt) | A later occurrence at 10^30720 − 216167 to 10^30720 + 4057 attributed to Patrick De Geest |
| [OEIS A033873](https://oeis.org/A033873/b033873.txt) | Term 13878 is 197457. [A033874](https://oeis.org/A033874/b033874.txt) and [A038804](https://oeis.org/A038804/b038804.txt) stop at 8000. |

The 2018 [lower](https://www.worldofnumbers.com/Largest-n-digit-prp.pdf) and [upper](https://www.worldofnumbers.com/Smallest-n-digit-prp.pdf) tables compiled by Norman Luhn confirm the offsets. They recompile the World of Numbers data and do not constitute independent computational verification. The [import script](https://github.com/primegap-list-project/prime-gap-list/blob/a68dc29a7667f71e363991addc73060ed9e1f12d/script/borderprp_importer.py) has the code PK commented out in the credit mapping. Kaiser's pair would therefore be omitted by that version of the importer. No evidence of a mathematical rejection was found.

## Historical checks

The [October 2020 snapshot](https://github.com/primegap-list-project/prime-gap-list/tree/40aae456253350a6f9e8cff58ac9887cb29c86ef) contained no entry for this size. Year-end snapshots for [2021](https://github.com/primegap-list-project/prime-gap-list/tree/9d22d329fa870faacb9ba14f31291bab1b9fdff3), [2022](https://github.com/primegap-list-project/prime-gap-list/tree/d343b3db92c890ea933f4f507d73a84e45cb778d), [2023](https://github.com/primegap-list-project/prime-gap-list/tree/081bb74a4089ea3ffcf5d8900d14fcde403127d1), [2024](https://github.com/primegap-list-project/prime-gap-list/tree/a759b23283c5c069fe5f4747ed83000ffd44f030) and [2025](https://github.com/primegap-list-project/prime-gap-list/tree/ed956e79adab2318a0450cb4ca62a91f49dc170f) all list the same M. Jansen pair. The [October 2026 reversion](https://github.com/primegap-list-project/prime-gap-list/commit/d6d3341442fe1193c57adf321731d669bbbbb1b5) did not remove this candidate.

No submissions were made.
