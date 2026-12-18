# Session 7, Lab 2: Iterate on what's merged

**25 minutes, on your own.** Round 1 has been building since the end of Lab 1. Now you look at what got merged, find
what's missing or wrong, write tickets for it, and run round 2 on top.

| | |
|---|---|
| You start with | The tickets merged in round 1, and the ones that are still Ready or Blocked |
| You end with | Round 2 merged on top of round 1, tests green on `main` |

## Iterate, don't wait for perfect

Round 1 doesn't have to be complete or bug-free. What's on `main` passed its checks; what's missing becomes the next
round's tickets.

LiteLLM worked this way. It published 387 versions in the 110 days before its 1.0.0 (July to November 2023), each a
small step on top of the last. As more teams depended on it, it added gates: release candidates that must pass QA
before they become the weekly stable release. The steps stayed small; the checks grew.

## Steps

### 1. See what round 1 built (5 min)

- Read the agent's summary: each ticket's status and what's missing.
- `git log --oneline main` shows what was merged.
- Read one verifier report in full: is the evidence real, or did it take the builder's word?
- Try one thing yourself, for example `python3 -m estimate.review submit bathroom --as alex`, if round 1 built it.
- If round 1 built the web page, start `python3 -m estimate.api` and look at http://127.0.0.1:8000/estimates in your
  browser: that's the one check the verifiers can't do.

If round 1 is still running, let it finish the ticket it's on, then stop it.

### 2. Check across the tickets (5 min)

No single ticket checks the rules that cross tickets. Ask your agent, in a fresh session:

> Without changing any files: where in the code on main is R3 (only a reviewer approves or rejects, never their own
> estimate) enforced, and where is R8 (customers never see notes, reviewer names or history)? List every place with
> file:line. Do they agree? Which ticket owned each rule?

### 3. Write the next round's tickets (5 min)

Ask your agent to add tickets to `tickets/estimate-approval/` for:

- requirements nothing has built yet
- gaps and disagreements the cross-check found
- Blocked tickets, split smaller
- lint and formatting findings: `pipx run ruff check .` and `pipx run ruff format --check .`, which CI runs on
  `main`

New tickets get the next numbers, Status Ready, and "Blocked by" pointing at merged tickets where they build on them.
Commit them to `main`.

### 4. Run round 2 (10 min)

Paste the prompt from [`build.md`](build.md) again. It picks up the new Ready tickets and builds on top of what's on
`main`.

## Done when

- [ ] Round 2 merged at least one ticket on top of round 1, and `python3 -m unittest` passes on `main`.
- [ ] You know where R3 and R8 are enforced, and whether they agree now.
- [ ] Whatever is still missing is written down as tickets, not in your head.

Thumbs-up in Teams when done. Raise your hand when stuck.

## Think about

- Which ticket from round 1 needed a fix in round 2, and could its "Done when" have caught that?
- Did a verifier ever pass something you wouldn't have? What was missing from its check?
- Is the feature done? What would round 3 be?

## Core learnings

- **Merge when verified, not when finished.** Each round adds a working piece; the next round builds on it.
- **The builder doesn't check itself.** A separate verifier with a fixed list catches what the builder glossed over.
- **Rules that cross tickets need a cross-check.** Every ticket can pass while the feature still breaks a rule.
- **Gaps become tickets.** The next round starts from what's on `main`, not from a chat history.
