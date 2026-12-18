# Renovation estimates

A small renovation-estimate app: a CLI, a JSON API and two web pages, on Python's standard library. Session 7 of the agentic engineering course builds a feature on it with agents.

Needs: git, Python 3.10+, and Claude Code or GitHub Copilot (CLI or VS Code). No packages to install.

## Run it locally

From the repo folder:

```sh
python3 -m unittest                                   # all tests
python3 -m estimate data/estimates/kitchen.json       # CLI: Total 1,981.35 EUR
python3 -m estimate.api                               # Serving on http://127.0.0.1:8000/
```

With the server running:

| Open | What it shows |
|---|---|
| http://127.0.0.1:8000/estimates | Saved estimates: a list, and a detail view per estimate |
| http://127.0.0.1:8000/ | Quick calculator: line items, discount, totals with VAT |
| http://127.0.0.1:8000/api/estimates | The saved estimates as JSON; `/api/estimates/<id>` for one |

`--port 8001` picks another port, `--data <folder>` reads estimates from another folder. Stop the server with Ctrl+C.

On Windows, type `python` wherever this README says `python3`.

## Rules

- Amounts are whole cents.
- VAT is 19%, calculated on the subtotal after any discount and rounded once, half up.
- The discount is a whole percentage from 0 to 100.

## Where things are

| Path | What it is |
|---|---|
| `estimate/pricing.py`, `totals.py` | The money rules and the totals of an estimate |
| `estimate/cli.py`, `render.py` | The command line and its text printout |
| `estimate/store.py` | Saved estimates: one JSON file each in `data/estimates/` |
| `estimate/routes.py` | Every URL the server answers, in one table |
| `estimate/handlers.py` | One function per page or API call |
| `estimate/server.py`, `api.py` | The HTTP server and how to start it |
| `estimate/calculator.py` | Checks quick-calculator requests |
| `estimate/static/` | The web pages and the stylesheet |
| `data/` | Sample estimates and the reviewer list |
| `tests/` | Unit and API tests. New tests go in new files |
| `prd/` | Product requirements for the next features |
| `exercises/session-7/` | The Session 7 lab sheets and the build prompt |
| `.claude/skills/`, `.github/skills/` | The `/to-tickets` skill, for Claude Code and for Copilot |

CI runs `ruff check`, `ruff format --check` (settings in `pyproject.toml`) and the unit tests on every pull request and every push to `main`.

## Session 7

The feature to build is [`prd/estimate-approval.md`](prd/estimate-approval.md).

1. [Lab 1: Split the PRD, start building](exercises/session-7/lab-1-split-and-build.md), with the `/to-tickets` skill (`.claude/skills/` for Claude Code, `.github/skills/` for Copilot). Round 1 of the build starts at the end and runs through the break.
2. [Lab 2: Iterate on what's merged](exercises/session-7/lab-2-iterate.md): check what round 1 built, write tickets for what's missing, run round 2.

The build prompt and the verifier's checklist are in [`exercises/session-7/build.md`](exercises/session-7/build.md). The agent builds in worktrees under `.worktrees/` and merges what passes into your local `main`.

## Session 6

The worktrees lab from Session 6 is on the branch `session-6`: `git switch session-6` shows the repo and its README as they were.

## Credits

The `/to-tickets` skill (`.claude/skills/to-tickets/` for Claude Code, `.github/skills/to-tickets/` for GitHub Copilot) is adapted for Session 7 from [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/to-tickets): it writes the tickets and `decisions.md` for each PRD to `tickets/<prd>/` instead of a tracker, and needs no setup step. The original is published under the MIT License:

```text
MIT License

Copyright (c) 2026 Matt Pocock

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
