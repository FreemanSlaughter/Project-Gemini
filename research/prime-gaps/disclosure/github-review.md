# Request for review of earlier gaps of 2,818, 3,844 and 4,266

The [2,894 gap](https://github.com/primegap-list-project/prime-gap-list/commit/8f7d3d0fd608a336227032332ebc05b97083b51c) was accepted under `FreemanS`. I submitted it before finishing the batch, and further searches produced additional improvements. Would you prefer to review the remaining results here or have me submit them together through CloudyGo after the waiting period?

All were found on 19 December 2026. Each line gives the gap length, merit and lower prime. Please use the existing discoverer code `FreemanS`.

```text
2818 27.231342222589 875788207098494450686130736906191855537137633
3844 27.153969354226 30204517755201511406380607821779577423039132139463827302148227
4266 30.188030432268 23551312167636006257383281558685260235803052522916282348313521
```

- [2,818](https://github.com/primegap-list-project/prime-gap-list/blob/a68dc29a7667f71e363991addc73060ed9e1f12d/allgaps.sql#L1414) from Spielaur, 2015. Merit increases from 26.658822914313 to 27.231342222589.
- [3,844](https://github.com/primegap-list-project/prime-gap-list/blob/a68dc29a7667f71e363991addc73060ed9e1f12d/allgaps.sql#L1927) from Dana Jacobsen, 2017. Merit increases from 26.777746605777 to 27.153969354226.
- [4,266](https://github.com/primegap-list-project/prime-gap-list/blob/a68dc29a7667f71e363991addc73060ed9e1f12d/allgaps.sql#L2138) from Dana Jacobsen, 2017. Merit increases from 28.762741390475 to 30.188030432268.

I used OpenAI Codex and its subagents to develop and run the searches and check the results. Both Lucas and PARI ECPP certificates verify the endpoints. The attached offline archive checks all 10,925 interior integers. After extracting it, run `python3 -I check_records.py` in the `prime-gap-proofs` directory with Python 3.11 or newer.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu
