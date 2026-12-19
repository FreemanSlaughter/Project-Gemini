# CloudyGo disclosure for gap 4,266

**Gap 2,894 was accepted** under `FreemanS` in [commit 8f7d3d0](https://github.com/primegap-list-project/prime-gap-list/commit/8f7d3d0fd608a336227032332ebc05b97083b51c) on 19 December 2026 at 19:43:16 UTC. Its merit is listed as 27.9985. Gap 4,266 remained credited to Dana Jacobsen at the time of the check.

## Remaining entry

Use the [official form](https://primegaps.cloudygo.com/) after the waiting period. [form.txt](form.txt) gives the three fields. [pending.txt](pending.txt) contains only the line for the large text box.

| Field | Entry |
|---|---|
| Discoverer | `FreemanS` |
| Date | `2026-12-19` |
| Log data | The single line below |

```text
4266 30.188030432268 23551312167636006257383281558685260235803052522916282348313521
```

The line gives the gap, merit and lower prime. Keep the digits as plain text. Use the original discovery date even if submitting the next day. [Both original rows](logdata.txt) are retained for provenance. Do not resubmit 2,894.

The [published rules](https://github.com/sethtroisi/prime-gap-record-server/blob/b306f32cfef24cb52f3e064691d9b9ce329e1015/flask_serve.py#L632-L661) provide for a 23-hour wait after a small submission. Based on the accepted commit time, 20 December 2026 at 18:44 UTC is a conservative retry time. The server controls the exact timer. Check [status](https://primegaps.cloudygo.com/status) and the [current merit table](https://primegaps.cloudygo.com/merits.txt) before retrying.

## GitHub option

The [project instructions](https://github.com/primegap-list-project/prime-gap-list#submitting-new-records) direct new records to CloudyGo. An issue or proposed pull request needs maintainer action to change the list. A [similar manual review request](https://github.com/primegap-list-project/prime-gap-list/issues/40) remained open without a reply when checked. If the second result was already attempted and the site says “Already processed” despite no queue or catalogue entry, see [issue 39](https://github.com/primegap-list-project/prime-gap-list/issues/39) for a similar report. The [optional issue draft](github-review-4266.md) asks how to proceed. Attach the standalone proof if using it. Do not post duplicate claims.

## Credit and provenance

The form uses only an abbreviation. A [maintainer's comment](https://github.com/primegap-list-project/primegap-list-project.github.io/pull/9#issuecomment-7226758610) describes how to request full credit separately in the [Prime Gap List repository](https://github.com/primegap-list-project/prime-gap-list). The text below is a draft for that purpose. The email is included in the author line for the author's use. It is unnecessary for the log or public credit table.

> Please associate the discoverer code FreemanS with Freeman Slaughter, University of South Florida. Use Freeman Slaughter as the display name. I used OpenAI Codex and its subagents to develop and run the search and check the results. The gaps of 2,894 and 4,266 have proven prime endpoints and complete interior compositeness checks. I can provide standard Python Lucas certificates, PARI ECPP certificates, and reproducible search coordinates.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

## Verify without submitting

From the `prime-gaps` directory, run `python3 -I disclosure/check.py` with Python 3.11 or newer. The program replays the standalone proofs, checks the endpoints against [the search results](../campaign/results.tsv), recomputes both merits and confirms the exact log text. No network request is made. For full discovery details see the [2,894 proof](../record-2894/README.md) and [4,266 proof](../record-4266/README.md).
