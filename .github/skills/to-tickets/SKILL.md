---
name: to-tickets
description: "Split a PRD or plan into tickets that agents build in parallel: thin end-to-end tickets with blocking edges, shared decisions written once, one owner for every rule that crosses tickets. Writes tickets/<prd>/decisions.md and tickets/<prd>/NN-slug.md. Use for /to-tickets."
argument-hint: "<PRD file, e.g. prd/estimate-approval.md>"
disable-model-invocation: true
---

# To tickets

The same skill sits in `.claude/skills/` for Claude Code and in `.github/skills/` for GitHub Copilot; keep the two copies identical.

Split a PRD into **tickets** that agents build in parallel, each in its own worktree: thin end-to-end slices, each with the tickets that **block** it, a "Done when" that can be checked, and one owner for every rule that crosses tickets.

Everything for one PRD lives in one folder, `tickets/<prd>/`, where `<prd>` is the PRD file's name without `.md` (for `prd/estimate-approval.md`: `tickets/estimate-approval/`). It holds `decisions.md` and one file per ticket. The templates for both are in this skill's `templates/` folder.

## 1. Plan mode: read, change nothing

Read the PRD you were given, its folder in `tickets/` if it exists (its `decisions.md` and tickets), and the code the PRD touches. Change no files until step 5.

## 2. Find what must be decided once

- **Shared decisions**: questions more than one ticket would otherwise answer, such as names, the data shape, an interface between tickets. Propose each as one line for `decisions.md`. Two tickets deciding the same question differently is the failure this step prevents.
- **Constraints**: copy the PRD's constraints (for example "standard library only") into `decisions.md` word for word. Builders read `decisions.md`, not the PRD.
- **Rules that cross tickets**: a requirement that more than one ticket must respect. Each gets exactly one owner: the ticket that builds it, or a decision in `decisions.md` that every affected ticket lists under "Context needed".

## 3. Draft the tickets

- **Ticket 01 is the shared change**: the model, types or contract the other tickets build on. It is merged before any other ticket starts.
- Every other ticket is a **tracer bullet**: a narrow but complete path through data, logic, interface and tests that can be checked on its own. Never a single layer.
- **One ticket fits one fresh session** of a mid-size model. A long "Context needed" list means: split again.
- **Tickets that run in parallel should touch different files** where they can. Adding a line to a shared table is fine; rewriting the same function is a conflict.
- **Read the code each requirement goes through** before you size the tickets, not only the PRD and file names. A prefactor it needs (for example getting a request header to the handlers) goes into ticket 01 or a ticket of its own.
- **Prefactor first**: make the change easy, then make the easy change.
- A PRD of about ten requirements splits into 4–6+ tickets. Nice-to-have requirements become their own tickets at the end.

Give each ticket its **blocking edges**: the tickets that must be merged before it can start. A ticket with no blockers can start immediately.

**Wide refactors are the exception.** One mechanical change that fans out across the codebase can't land as a vertical slice. Sequence it as expand, migrate in batches, contract.

## 4. Quiz the person

Show the proposed split as a numbered list. For each ticket:

- **Title** and the requirements it covers (R1, R2, …)
- **Blocked by**
- **Owns rule**: the cross-cutting rule it owns, or none
- **Blast radius**: Small, Medium or Large

Under the list, show the decisions you would write to `decisions.md`, and which tickets can run in parallel once ticket 01 is merged. Then ask:

- Is each ticket the right size for one fresh session?
- Is every blocking edge real: does it only depend on tickets that genuinely gate it?
- Should any tickets be merged or split?
- Does every rule that crosses tickets have exactly one owner?

Iterate until the person approves. An answer that settles a shared question goes to `decisions.md`, not into one ticket.

## 5. Write the folder

When the person approves:

1. Create `tickets/<prd>/decisions.md` from `templates/decisions.md`, or open it if it exists. Add the agreed decisions and the owner of every rule that crosses tickets, each once.
2. Write one file per ticket, `tickets/<prd>/NN-slug.md`, numbered from `01` in dependency order, from `templates/ticket.md`. One ticket per file.
3. Set every ticket's Status to Ready.
4. Ask before committing. When the person agrees, commit `tickets/<prd>/` to main.

Keep file paths and code out of tickets: they go stale fast. The exception is a state machine or data shape that records a decision more precisely than prose; include just that ticket.

## Working the frontier

A ticket can start when every ticket it is blocked by is merged. Its Status moves Ready → In progress → Merged, or Blocked with a one-line reason. A question that comes up while building goes to `decisions.md`, not into one ticket's code. A gap found after merging becomes a new ticket for the next round.
