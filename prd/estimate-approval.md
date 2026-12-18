# PRD: Estimate approval

## Problem

Estimates go to customers without a second pair of eyes. Mistakes in quantities, prices or discounts reach the customer, and nobody can tell later who checked what.

## Goal

Every estimate is approved by a reviewer before it goes to the customer. The team sees who did what and when. The customer sees the estimate and its status, never the internal review.

## Users

- **Author:** whoever submits an estimate for review. Anyone can be an author.
- **Reviewer:** a person listed in `data/reviewers.json`, for example `{"reviewers": ["rita", "ravi"]}`.
- **Customer:** reads the printout or the print page. Never sees review notes, reviewer names or history.

A person is identified by a plain name: `--as rita` on the command line, the `X-User: rita` header in the API, a name field on the web page. Passwords and logins are out of scope.

## Requirements

**R1. Status.** Every estimate has a status: `draft`, `in_review`, `approved` or `rejected`. A saved estimate without a status is a `draft`. The list and the detail API show it as `status`.

**R2. Allowed changes.**

| Action | From | To |
|---|---|---|
| submit | `draft` or `rejected` | `in_review` |
| approve | `in_review` | `approved` |
| reject | `in_review` | `rejected` |

Any other change is refused and the estimate stays as it was. Submitting makes that person the estimate's author.

**R3. Who may review.** Only a reviewer may approve or reject, and never an estimate they are the author of. *Example: Rita is a reviewer. She submits the bathroom estimate, then tries to approve it: refused. Ravi approves it: allowed.*

**R4. Notes.** A rejection needs a note that isn't empty. An approval may have a note.

**R5. History.** Every change is recorded with who, from which status, to which status, when (UTC, ISO 8601) and the note. It is saved in the estimate's file, so it survives a restart.

**R6. Command line.**

```sh
python3 -m estimate.review submit bathroom --as alex
python3 -m estimate.review approve bathroom --as ravi --note "Prices checked"
python3 -m estimate.review reject bathroom --as ravi --note "Tile area is 8 m2, not 6"
```

On success: exit code 0 and one line with the new status. On a refused change: exit code 1 and the reason. The existing `python3 -m estimate <file>` keeps working unchanged.

**R7. API.** `POST /api/estimates/<id>/submit`, `/approve` and `/reject`, with the person in the `X-User` header and an optional JSON body `{"note": "..."}`.

| Answer | When |
|---|---|
| 200 and the estimate | The change was made |
| 400 | `X-User` is missing, or a rejection has no note |
| 403 | The person may not do this (R3) |
| 404 | The estimate doesn't exist |
| 409 | The change isn't allowed from the current status (R2) |

`GET /api/estimates/<id>` shows the status and the history, for the team.

**R8. What customers see.** Customers see the title, the line items, the totals and the status. They never see review notes, reviewer names or the history. That holds everywhere a customer looks:

- the printout of `python3 -m estimate <file>`
- `GET /api/estimates/<id>/customer`, a customer version of the estimate
- the print page, `/estimates/<id>/print`

**R9. Web page.** The estimate list shows each estimate's status as a badge. The detail view shows the status and a review panel: a name field, a note field, and Submit, Approve and Reject buttons that use the API from R7. A refused change shows the reason.

**R10. History view (nice to have).** The detail view lists the history: who, when, from, to and the note.

## Out of scope

Logins and passwords, editing an estimate's line items, sending anything to customers, two people changing the same estimate at the same moment.

## Constraints

- Standard library only: nothing to install.
- Everything R1–R10 don't change stays as it is: the quick calculator, the existing API answers, and the CLI printout's line items and totals. The existing tests keep passing unchanged.
- The sample estimates in `data/estimates/` stay valid. Tests that save estimates use a temporary folder, never `data/`.
