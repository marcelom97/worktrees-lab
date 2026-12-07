# Worktrees lab: parallel agents without collisions

A tiny renovation-estimate CLI and two tasks. You give each task to its own AI session, each session works in its own git worktree, and you merge the results.

Needs: git, Python 3.10+, and Claude Code or GitHub Copilot (CLI or VS Code). No packages to install.

## Rules

- Amounts are whole cents.
- VAT is calculated on the subtotal and rounded once, half up.

## 1. Setup (3 min, or before the session)

**On Windows, type `python` wherever this lab says `python3`**, in the prompts too. `python3` there is often missing or opens the Microsoft Store.

```sh
git clone https://github.com/marcelom97/worktrees-lab.git && cd worktrees-lab
python3 -m unittest                          # OK (5 tests)
python3 -m estimate examples/kitchen.json    # Total 1,981.35 EUR
```

Then start `claude` or `copilot` once in this folder, accept the prompt to trust it, and exit. A worktree session can't start in a folder you haven't trusted yet.

## 2. Start two agents (12 min)

The tasks are [`tasks/discount.md`](tasks/discount.md) and [`tasks/csv-export.md`](tasks/csv-export.md). Pick **one** path.

Prompt for each session:

> Implement tasks/discount.md. Run `python3 -m unittest` before you finish, then commit on this branch.

(Use `tasks/csv-export.md` for the second session.)

When an agent asks to edit files, run the tests or commit, allow it for the rest of the session, so it keeps working while you're in another folder. Don't switch to a mode that skips all permission prompts: a worktree separates the files, it doesn't limit what the agent can reach on your machine.

### Path A: CLI

Let each tool create its worktree in its default place. Use one terminal per task, both started in `worktrees-lab/`:

```sh
claude -w discount        # terminal 1: .claude/worktrees/discount, branch worktree-discount
copilot -w csv-export     # terminal 2: a worktrees-lab.worktrees/ folder next to the repo
```

Either tool can do both tasks (`claude -w csv-export`, `copilot -w discount`). In a third terminal, `git worktree list` shows where each worktree landed and which branch it's on.

When Claude Code asks on exit whether to keep or remove its worktree, keep it until you've merged: remove deletes the branch and its commits too.

### Path B: UI

- **VS Code + Copilot:** open the Agents window (**Open in Agents** in the title bar, or `code --agents`). Choose **New Session**, pick this folder, then click **Branch** and switch it to **New Worktree** (Branch works in this folder, with no isolation). Keep base branch `main` and paste the prompt. Repeat for the second task.
- **Claude Code desktop app:** tick **Worktree** under the prompt box, then start one session per task with **+ New**. Option-click a session to see two side by side.
- **GitHub Copilot app:** in a session on this repo, click **Worktree** under the prompt box and turn on **New worktree** (base branch `main`), then paste the prompt. Start a second session for the second task. The app gives each worktree a random folder and branch name; step 4 shows how to find them.

## 3. While they work: a third agent reviews PR #1

PR #1 adds a VAT rate per line item. Its branch, `per-line-vat`, came with your clone. Put it in a third worktree, next to your work, without stashing anything or stopping the other agents, and start an agent there:

```sh
git worktree add ../worktrees-lab-per-line-vat per-line-vat
cd ../worktrees-lab-per-line-vat
claude                                 # or copilot
```

Cloned before the PR was opened? Run `git fetch` first. With Claude Code, `claude -w "#1"` does the same in one step, in a folder and branch it picks.

Prompt for the review session:

> Review this branch against main and the rules in README.md. Run `python3 -m unittest` here and show the output. For each claim in the PR description, say whether it holds, with the command you ran. Don't change any files.

Keep what it finds to yourself for now; don't post it on the PR.

`git worktree list` in `worktrees-lab/` now shows the main folder and three worktrees.

## 4. Check and merge (7 min)

Check each branch where it was built, before it touches `main`. Find the folders and branches first; with random names (GitHub Copilot app), the last commit tells you which task a branch holds:

```sh
git worktree list                     # folder and branch of each worktree
git log -1 --oneline <branch>         # the agent's commit: discount or CSV?
cd <worktree folder>
python3 -m unittest
git diff main --stat
python3 -m estimate examples/kitchen.json --discount 10     # discount task: 1,783.22 EUR
python3 -m estimate examples/kitchen.json --format csv      # CSV task
```

Then merge from `worktrees-lab/`, one branch at a time, and run the tests on `main` after each merge: two green branches aren't always green together. The tools named the branches: `claude -w discount` makes `worktree-discount`, `copilot -w` uses the name you gave, and the apps make one up. `git worktree list` shows each worktree's branch in square brackets.

```sh
cd <path to worktrees-lab>
git worktree list                   # the branch of each worktree, in [brackets]
git merge <discount branch>         # e.g. worktree-discount after claude -w discount
python3 -m unittest                 # main after the first merge
git merge <CSV branch>
```

The second merge stops with **conflicts**: in `estimate/cli.py`, often in `estimate/render.py` and `tests/test_cli.py` too. Both sessions added a command-line option in the same spot. That's on purpose. Start a plain `claude` or `copilot` in `worktrees-lab/`, not in one of the worktree sessions, and ask it to resolve the conflicts so both options work. Then run `python3 -m unittest` again and commit.

## 5. Clean up (3 min)

```sh
git worktree remove .claude/worktrees/discount     # each folder git worktree list shows
git worktree remove <CSV worktree folder>
git worktree remove ../worktrees-lab-per-line-vat
git branch -d <discount branch> <CSV branch>
git branch -D per-line-vat                         # -D: it was never merged
git worktree list                                  # only worktrees-lab is left
```

`git worktree remove` refuses a folder with changed or untracked files; add `--force` once you're sure. If you used `claude -w "#1"`, remove the folder and branch `git worktree list` shows for it. The empty `.claude/worktrees/`, `worktrees-lab.worktrees/` and `~/.copilot/copilot-worktrees/worktrees-lab/` folders stay behind; delete them if you like.

Claude Code asks whether to keep or remove its worktree when you exit the session. In VS Code, run **Git: Delete Worktree...** from the main folder.

## Done when

- `python3 -m unittest` passes on `main`
- `--discount 10` prints a total of `1,783.22 EUR`, and `--format csv` prints CSV
- A third agent reviewed PR #1 in its own worktree and ran the tests there
- `git worktree list` shows one line

Finished early? Do [`tasks/review.md`](tasks/review.md): let a fresh session review a branch against its task, and compare that review with your own.

## Cheat sheet

Plain git, run from `worktrees-lab/`; works with any agent:

| Command | What it does |
|---|---|
| `git worktree add ../worktrees-lab-discount -b discount` | New folder on a new branch, from where you are |
| `git worktree add ../worktrees-lab-csv csv-export` | An existing branch in its own folder |
| `cd ../worktrees-lab-discount && claude` | Switching is changing folder; start any agent there |
| `git worktree list` | Every worktree with its folder, commit and branch |
| `git worktree remove ../worktrees-lab-discount` | Deletes the folder; refuses if there are uncommitted changes (`--force` overrides) |
| `git branch -d discount` | The branch outlives the folder: delete it yourself |
| `git worktree prune` | Forgets folders you deleted by hand |

## Good to know

- A worktree holds committed files only. Untracked and ignored files such as `.env` or `.venv` are not there, so real projects need their setup step in every worktree. Claude Code can copy them with a `.worktreeinclude` file; VS Code has the experimental `git.worktreeIncludeFiles` setting. This repo needs no setup on purpose.
- One branch can be checked out in only one worktree at a time.
- Worktrees isolate files, not ports, databases or anything else on your machine.
- Each tool picks its own place: Claude Code uses `.claude/worktrees/` inside the repo (already in `.gitignore` here), Copilot CLI a `<repo>.worktrees/` folder next to it, and the GitHub Copilot app `~/.copilot/copilot-worktrees/<repo>/` in your home folder.

## Personal suggestions from the presenter

- **One folder per repo, one per branch:** `~/Developer/<org>/<repo>/<branch>`. Clone with `git clone <url> worktrees-lab/main`, then `git worktree add ../discount -b discount` puts every branch next to `main/`. Keep branch names flat (no slashes), so folder and branch have the same name.
- **Type less:** `git config --global alias.wt worktree`, then `git wt add`, `git wt list`, `git wt remove`.
- **Start from fresh main:** `git fetch`, then `git worktree add --no-track ../<branch> -b <branch> origin/main`. Without `--no-track` the branch tracks `origin/main` and a plain `git push` fails.
- **Review without stashing:** check out a colleague's branch in its own folder while your agents keep running.
- **Clean up after the merge:** `git worktree remove`, then `git branch -d`. `git branch --merged` shows what's safe to delete.
