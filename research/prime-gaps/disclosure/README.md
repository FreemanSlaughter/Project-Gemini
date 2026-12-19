# CloudyGo disclosure for two earlier starts

The [Prime Gap Records form](https://primegaps.cloudygo.com/) takes the following fields. The [form template](form.txt) contains all three. The [plain log file](logdata.txt) contains just the two lines to paste together into the large text area.

| Field | Entry |
|---|---|
| Discoverer | `FSlaught` (suggested eight-character abbreviation for Freeman Slaughter) |
| Date | `2026-12-19` (discovery date from the original runs) |
| Log data | The two lines below |

```text
2894 27.998533012438 775869522725022636956740405609111993658237717
4266 30.188030432268 23551312167636006257383281558685260235803052522916282348313521
```

Each line gives the gap, its merit and the lower prime. The site computes the second endpoint from the length. Keep the numbers as plain text to preserve the digits. The form accepts discoverer codes of 3–8 characters. Use an existing code if one has already been assigned. We found no entry for Freeman Slaughter or collision with the suggested code in the archived credits. Only the submitter should select **Add** when ready for public submission.

We verified the field names and format on 19 December 2026 against the live form and the [published parser](https://github.com/sethtroisi/prime-gap-record-server/blob/b306f32cfef24cb52f3e064691d9b9ce329e1015/flask_serve.py#L664-L778). The [batch rule](https://github.com/sethtroisi/prime-gap-record-server/blob/b306f32cfef24cb52f3e064691d9b9ce329e1015/flask_serve.py#L632-L661) can delay a second small submission by 23 hours. Both discoveries have the same date and fit a single batch. No submission was made.

## Credit and provenance

The form uses only an abbreviation. A [maintainer's comment](https://github.com/primegap-list-project/primegap-list-project.github.io/pull/9#issuecomment-7226758610) describes how to request full credit separately in the [Prime Gap List repository](https://github.com/primegap-list-project/prime-gap-list). The text below is a draft for that purpose. The email is included in the author line for the author's use. It is unnecessary for the log or public credit table.

> Please associate the discoverer code FSlaught with Freeman Slaughter, University of South Florida. Use Freeman Slaughter as the display name. I used OpenAI Codex and its subagents to develop and run the search and check the results. The gaps of 2,894 and 4,266 have proven prime endpoints and complete interior compositeness checks. I can provide standard Python Lucas certificates, PARI ECPP certificates, and reproducible search coordinates.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu

## Verify without submitting

From the `prime-gaps` directory, run `python3 -I disclosure/check.py` with Python 3.11 or newer. The program replays the standalone proofs, checks the endpoints against [the search results](../campaign/results.tsv), recomputes both merits and confirms the exact log text. No network request is made. For full discovery details see the [2,894 proof](../record-2894/README.md) and [4,266 proof](../record-4266/README.md).
