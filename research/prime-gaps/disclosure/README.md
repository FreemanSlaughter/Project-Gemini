# CloudyGo disclosure for gaps 2,818, 3,844 and 4,266

**Gap 2,894 was accepted** under `FreemanS` in [commit 8f7d3d0](https://github.com/primegap-list-project/prime-gap-list/commit/8f7d3d0fd608a336227032332ebc05b97083b51c) on 19 December 2026 at 19:43:16 UTC. Its listed merit is 27.9985. The [complete log](logdata.txt) includes it for provenance. Exclude it from the next upload.

## Remaining entries

After the waiting period use the [official form](https://primegaps.cloudygo.com/). The [form template](form.txt) gives all three fields. The [pending log](pending.txt) gives only the lines for the large text box. Submit all outstanding lines together, omitting any already sent or under review. Keep the original discovery date.

| Field | Entry |
|---|---|
| Discoverer | `FreemanS` |
| Date | `2026-12-19` |
| Log data | The outstanding lines below |

```text
2818 27.231342222589 875788207098494450686130736906191855537137633
3844 27.153969354226 30204517755201511406380607821779577423039132139463827302148227
4266 30.188030432268 23551312167636006257383281558685260235803052522916282348313521
```

The [published rules](https://github.com/sethtroisi/prime-gap-record-server/blob/b306f32cfef24cb52f3e064691d9b9ce329e1015/flask_serve.py#L632-L661) provide for a 23-hour wait after a small submission. Based on the accepted commit time, 20 December 2026 at 18:44 UTC is a conservative retry time. The server controls the exact timer. Check [status](https://primegaps.cloudygo.com/status) and the [current merit table](https://primegaps.cloudygo.com/merits.txt) before retrying.

## GitHub option

The [project instructions](https://github.com/primegap-list-project/prime-gap-list#submitting-new-records) direct new records to CloudyGo. An issue or proposed pull request needs maintainer action to change the list. A [similar manual review request](https://github.com/primegap-list-project/prime-gap-list/issues/40) remained open without a reply when checked. If the second result was already attempted and the site says “Already processed” despite no queue or catalogue entry, see [issue 39](https://github.com/primegap-list-project/prime-gap-list/issues/39) for a similar report. The [optional issue draft](github-review.md) asks the maintainers which route to use. It includes an email address in the signature. Attach the pending proof archive if using it. If a review is already open, follow up there and remove any duplicate entries.

## Credit and provenance

The form takes an abbreviation. A [maintainer’s comment](https://github.com/primegap-list-project/primegap-list-project.github.io/pull/9#issuecomment-7226758610) describes how to request full credit in the [Prime Gap List repository](https://github.com/primegap-list-project/prime-gap-list). The following text is a draft for that purpose.

> Please associate `FreemanS` with Freeman Slaughter, University of South Florida. Use Freeman Slaughter as the display name. I used OpenAI Codex and its subagents to develop and run the searches and check the results. The gaps of 2,818, 2,894, 3,844 and 4,266 have proven prime endpoints and complete interior compositeness checks. I can provide Lucas and PARI ECPP certificates along with the search coordinates.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

## Verify without submitting

From the `prime-gaps` directory run `python3 -I disclosure/check.py` with Python 3.11 or newer. It runs the independent checks, compares the [first](../campaign/results.tsv), [second](../pursuit/results.tsv) and [latest](../expansion/results.tsv) result files and checks the log text. No network request is made.
