# Session 7: Build the tickets

The prompt that builds your tickets, used for round 1 at the end of Lab 1 and again for every later round. Your agent
builds the tickets in parallel worktrees, has each one checked by a separate verifier, and merges what passes into your
local `main`.

## Merge when verified

A round doesn't have to finish the feature. A ticket merges as soon as it passes its checks, even if the feature still
has gaps; the gaps become tickets for the next round. What never drops is the check: nothing merges that failed.

**Model:** pick the cheapest model that does the job; when the tickets are clear, a cheaper model does the work well. In Claude Code use Sonnet; in Copilot select Fusion, which picks a model for each session.

## Permissions

The build runs unattended, so your agent needs to edit files, run the tests and use git. The first time it asks for
each of these, choose **Allow for this session** (Claude Code: "Yes, and don't ask again for this session"; Copilot:
"Allow for this session"). After that it runs without asking. Don't switch to a mode that skips every permission
prompt, and never allow `git push`: everything in this lab stays on your machine.

## The prompt

Start your agent in the repo folder, on `main`, in normal mode (not plan mode), and paste:

> Build the tickets in tickets/estimate-approval/ in parallel, following decisions.md.
>
> 1. Find the tickets that can start: Status is Ready and every ticket under "Blocked by" is Merged.
> 2. For each, create a worktree from main: `git worktree add .worktrees/NN -b ticket-NN main`. Start one builder per
>    ticket, at most 3 at a time; if you can't run several at once, do them one after another. A builder works only in
>    its worktree, reads its ticket, decisions.md and its "Context needed", writes a failing test for each "Done when"
>    line first, then the code, runs `python3 -m unittest`, and commits. It changes only what the ticket's "Touches"
>    allows, never edits existing tests, never starts the server, and asks instead of deciding a question that the
>    ticket and decisions.md don't answer.
> 3. When a builder is done, start a separate verifier that didn't build it. It reads the ticket, decisions.md and the
>    PRD requirements listed under "Covers", merges main into the ticket's branch, then checks the list in "Verify a
>    ticket" in exercises/session-7/build.md and reports PASS or FAIL with the evidence for each line.
> 4. On PASS: merge the ticket's branch into main, run `python3 -m unittest` on main, set the ticket's Status to
>    Merged and commit that on main. On FAIL: always send the verifier's report back to the builder for one
>    retry, then verify again; only a second FAIL sets the Status to Blocked with the reason, and you commit that. Commit any change to decisions.md on main too.
> 5. Go back to step 1 until no ticket can start. Never push. At the end, list each ticket with its status and one line
>    on what's missing.

On Windows, write `python` instead of `python3` in the prompt.

## Verify a ticket

The verifier checks every line and gives evidence, not opinions:

- [ ] The ticket's branch has main merged in, without conflicts.
- [ ] Only what "Touches" allows changed: `git diff main --stat`.
- [ ] No existing test was edited or deleted: `git diff main --name-status -- tests/` shows only added files.
- [ ] Each "Done when" line has a test that fails on main's code and passes on the branch, or the CLI or API output it
      asks for. To show the fail, run the ticket's tests on main's code in a throwaway worktree:
      `git worktree add .worktrees/check-NN main`, then in it `git checkout ticket-NN -- tests/` and
      `python3 -m unittest`: the new tests must fail. Remove it afterwards with `git worktree remove --force .worktrees/check-NN`.
- [ ] `python3 -m unittest` passes on the branch.
- [ ] Nothing in the change decides a question that `decisions.md` and the PRD don't answer. Where they say
      something, the change agrees with it.
- [ ] For a change to a web page or the API: start the server on a free port with a temporary copy of the data
      (`python3 -m estimate.api --port 0 --data <temp folder>`, it prints its address), check the pages and API
      calls the ticket names with `curl`, and stop the server again. A look in a real browser is for the person, in
      Lab 2.

Lint is not part of the check. CI also runs ruff; if it flags something on `main`, that's a ticket for the next
round, not a reason to fail a ticket.
