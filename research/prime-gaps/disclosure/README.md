# CloudyGo disclosure for gaps 3,844 and 4,266

**Gap 2,894 was accepted** under `FreemanS` in [commit 8f7d3d0](https://github.com/primegap-list-project/prime-gap-list/commit/8f7d3d0fd608a336227032332ebc05b97083b51c) on 19 December 2026 at 19:43:16 UTC. Its merit is listed as 27.9985. At 20:00 UTC the list still showed Dana Jacobsen’s 2017 results for 3,844 and 4,266. The new 3,844 pair was found after the 2,894 submission.

## Remaining entries

Use the [official form](https://primegaps.cloudygo.com/) after the waiting period. [form.txt](form.txt) gives the three fields. [pending.txt](pending.txt) contains the two lines for the large text box. Paste both together before submitting. Omit any result already submitted or awaiting review.

| Field | Entry |
|---|---|
| Discoverer | `FreemanS` |
| Date | `2026-12-19` |
| Log data | Both lines below |

```text
3844 27.153969354226 30204517755201511406380607821779577423039132139463827302148227
4266 30.188030432268 23551312167636006257383281558685260235803052522916282348313521
```

Each line gives the gap, merit and lower prime. Keep the digits as plain text. Use the original discovery date even if submitting the next day. [The complete log](logdata.txt) retains all three rows for provenance. Do not resubmit 2,894.

The [published rules](https://github.com/sethtroisi/prime-gap-record-server/blob/b306f32cfef24cb52f3e064691d9b9ce329e1015/flask_serve.py#L632-L661) provide for a 23-hour wait after a small submission. Based on the accepted commit time, 20 December 2026 at 18:44 UTC is a conservative retry time. The server controls the exact timer. Check [status](https://primegaps.cloudygo.com/status) and the [current merit table](https://primegaps.cloudygo.com/merits.txt) before retrying.

## GitHub option

The [project instructions](https://github.com/primegap-list-project/prime-gap-list#submitting-new-records) direct new records to CloudyGo. An issue or proposed pull request needs maintainer action to change the list. A [similar manual review request](https://github.com/primegap-list-project/prime-gap-list/issues/40) remained open without a reply when checked. If the second result was already attempted and the site says “Already processed” despite no queue or catalogue entry, see [issue 39](https://github.com/primegap-list-project/prime-gap-list/issues/39) for a similar report. The [optional issue draft](github-review.md) asks how to proceed. It includes an email address in the signature. If using it, attach the two-pair proof archive. If you already opened an issue for 4,266, add 3,844 in a comment there and omit 4,266 from further submissions while its review is pending.

## Credit and provenance

The form uses only an abbreviation. A [maintainer's comment](https://github.com/primegap-list-project/primegap-list-project.github.io/pull/9#issuecomment-7226758610) describes how to request full credit separately in the [Prime Gap List repository](https://github.com/primegap-list-project/prime-gap-list). The text below is a draft for that purpose. The email is included in the author line for the author's use. It is unnecessary for the log or public credit table.

> Please associate the discoverer code FreemanS with Freeman Slaughter, University of South Florida. Use Freeman Slaughter as the display name. I used OpenAI Codex and its subagents to develop and run the search and check the results. The gaps of 2,894, 3,844 and 4,266 have proven prime endpoints and complete interior compositeness checks. I can provide standard Python Lucas certificates, PARI ECPP certificates, and reproducible search coordinates.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

## Verify without submitting

From the `prime-gaps` directory, run `python3 -I disclosure/check.py` with Python 3.11 or newer. The program replays the standalone proofs, checks the endpoints against the [earlier results](../campaign/results.tsv) and [latest results](../pursuit/results.tsv), recomputes all three merits and confirms the exact log text. No network request is made. For full discovery details see the [2,894 proof](../record-2894/README.md), [3,844 proof](../record-3844/README.md) and [4,266 proof](../record-4266/README.md).
