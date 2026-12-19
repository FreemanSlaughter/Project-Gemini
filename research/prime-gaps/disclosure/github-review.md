# Request for review of verified gaps of 3,844 and 4,266

I submitted [gap 2,894](https://github.com/primegap-list-project/prime-gap-list/commit/8f7d3d0fd608a336227032332ebc05b97083b51c) under `FreemanS` and accidentally sent the form before adding another discovery. During the waiting period the search found a third improvement. Would you be willing to review the two remaining results here, or would you prefer that I submit them together through CloudyGo after the wait?

Both gaps were found on 19 December 2026. Each line gives the gap, merit and lower prime.

```text
3844 27.153969354226 30204517755201511406380607821779577423039132139463827302148227
4266 30.188030432268 23551312167636006257383281558685260235803052522916282348313521
```

These pairs improve on Dana Jacobsen's 2017 entries for [3,844](https://github.com/primegap-list-project/prime-gap-list/blob/a68dc29a7667f71e363991addc73060ed9e1f12d/allgaps.sql#L1927) and [4,266](https://github.com/primegap-list-project/prime-gap-list/blob/a68dc29a7667f71e363991addc73060ed9e1f12d/allgaps.sql#L2138). Please use the existing discoverer code `FreemanS`.

I used OpenAI Codex and its subagents to develop and run the searches and check the results. Lucas and PARI ECPP certificates establish primality of all four endpoints. The attached proof archive covers all 8,108 interior integers. After extracting it, run `python3 -I check_records.py` with Python 3.11 or newer. It works offline with the standard library.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu
