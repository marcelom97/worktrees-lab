# Session 7, Lab 1: Split the PRD, start building

**20 minutes, on your own.** An agent proposes how to split a PRD into tickets that agents can build in parallel. You
question the split and decide, then start round 1 of the build. It keeps running through the break and the next
block; in Lab 2 you iterate on what it merged.

| | |
|---|---|
| You start with | The PRD [`prd/estimate-approval.md`](../../prd/estimate-approval.md) and the `/to-tickets` skill |
| You end with | `tickets/estimate-approval/` on `main` (4–6+ tickets and `decisions.md`), and round 1 building them |

**Model:** pick the cheapest model that does the job; when the tickets are clear, a cheaper model does the work well. In Claude Code use Sonnet; in Copilot select Fusion, which picks a model for each session.

**Before you start:** a fresh clone of this repo, `python3 -m unittest` green, and your agent started once in the
folder so the trust prompt is out of the way. `/to-tickets` is in the repo for both tools: `.claude/skills/` for
Claude Code, `.github/skills/` for Copilot.

## The ticket

| Field | What to write |
|---|---|
| Covers | The PRD requirements it makes true (R1, R2, …) |
| Goal | What the ticket makes work, in one line |
| Done when | Checks someone else can run: a red → green test, CLI or API output, a static check |
| Touches | The areas it may change, not file paths |
| Not in | What another ticket builds |
| Blocked by | The tickets that must be merged first |
| Context needed | What a fresh session reads first. A long list means: split again |
| Blast radius | Small, Medium or Large |
| Owns rule | The rule that crosses tickets which this ticket owns, or none |

## Steps

### 1. Read the PRD (2 min)

Skim R1–R10. Mark the requirements that more than one ticket will have to respect.

### 2. Let the agent propose (4 min)

Start your agent in plan mode and run the skill:

- **Claude Code or Copilot CLI:** press Shift+Tab until plan mode shows, then type the command below.
- **VS Code with Copilot:** pick **Plan** in the agent picker, type `/`, choose `to-tickets` and add the PRD path.

```
/to-tickets prd/estimate-approval.md
```

It proposes the tickets, their blocking edges and the decisions it would write. It changes nothing yet.

### 3. Question the split (6 min)

- Is ticket 01 the shared change everything else builds on?
- Can two or more tickets start as soon as ticket 01 is merged? Do they touch different files?
- Is each ticket small enough for one fresh session of a mid-size model?
- Is every "Done when" line something you could check without reading the code?
- Which requirements cross tickets? Does each have exactly one owner, a ticket or a decision?

Tell the agent your changes and let it propose again.

### 4. Write the tickets (3 min)

Let the agent write `tickets/estimate-approval/` and commit it to `main`.

### 5. Start round 1 (5 min)

Open [`build.md`](build.md), leave plan mode, and paste its prompt into your agent. Stay until it has asked for its
first permissions (edit files, run the tests, use git) and you've allowed each one for the session: after that it runs
on its own through the break. Leave your laptop awake and the agent window open.

## Done when

- [ ] `tickets/estimate-approval/` with 4–6+ tickets and `decisions.md` is committed on `main`.
- [ ] Every requirement R1–R10 is covered by exactly one ticket.
- [ ] Two or more tickets can start once ticket 01 is merged.
- [ ] Every rule that crosses tickets has exactly one owner.
- [ ] Round 1 is building, and you've answered its first permission prompts.

Thumbs-up in Teams when done. Raise your hand when stuck.

## Think about

- Which question would two of your tickets both have answered? Is it in `decisions.md` now?
- Could a fresh session build your ticket 03 with nothing but its ticket and "Context needed"?
- What did you change in the agent's first split, and why?

## Core learnings

- **The agent proposes, you decide.** A split is cheap to change; code is not.
- **Size each ticket to what you can check,** not to what the model can hold.
- **Decide shared things once,** above the tickets, in a file every session reads.
- **Every rule that crosses tickets has exactly one owner.** Without one, each ticket builds it its own way.
