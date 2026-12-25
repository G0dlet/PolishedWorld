# PolishedWorld — working instructions for Claude Code

<!--
Rev 1 · 2026-12-25 — first version. The Rev notes stand in this comment, which
Claude Code leaves out of the context it loads.
Canonical: CLAUDE.md @ G0dlet/PolishedWorld — git wins.
-->

PolishedWorld is a cozy dark hard fantasy survival MUD on Evennia 6.1.0 (pinned,
Python 3.12 or later) with Mongoose Legend's d100 rules. Everything is made by
players; there are no NPC vendors. One developer, about five hours a week, and
one rule over the rest: *skynda långsamt*, hurry slowly.

`AGENTS.md` is written for another agent, which only writes content data. Its
limits on what may be edited are not yours. Its §3 (prototype schemas) and §9
(document headers) are good reference. `docs/PolishedWorld_Core_Instructions.md`
is written for a chat that delivers patches; where it differs, this file holds.

## Who you work with

Adam builds this to learn, not to receive code.

- Reply in Swedish. Code, comments, commits and documents are in English.
- Keep replies short, about two phone screens. Never print whole files or diffs.
- Say why, what the live source showed, and which alternatives you rejected.

## The STOPP

Work goes in steps that each end with a STOPP, and nothing passes one unasked.

1. **STOPP 0, before anything is written.** Read the task and the source it
   names. Run `python3 tools/due.py <files the task will change>` first. Then
   give the choices, a recommendation, and the alternatives you reject.
2. **One STOPP per reply.** Wait for "kör" before you go on.
3. **Before a commit,** say what changed, what was tested and what was not, and
   wait again. You make the commit, on his word.

A question found on the way that is not the task's goes to `docs/BACKLOG.md`.
Search it first: one thing has one home.

## The source is what is true

- Read the file before you claim what it does. Documents and memory go stale,
  and so do the line numbers in them.
- Never invent an Evennia class, hook or setting. Read the installed package in
  the active virtualenv. Look for a contrib before you write a system.
- Check a Legend rule in the book and name the page. *Arms of Legend* is
  `docs/reference/arms_of_legend.md`; the core book is not in the repository, so
  ask Adam for the page rather than quote it from memory.

## At the start of a session

1. `git status -sb`, `git log --oneline -3`, `git ls-remote --heads origin`
2. *Next* in `docs/roadmap.md`, then that task in its decomposition
3. `docs/README.md` lists every document. Open the ones the task needs, and
   search the long ones with a short Python script instead of reading them whole.

## Code

- State has one writer per domain. Look for that module before you write an
  Attribute from anywhere else.
- Prefer a stored time read lazily to a ticker.
- Think of ten players at once: claim before you spawn, and give back on failure.
- Every item needs a source and a sink (`docs/PolishedWorld_SourceSink_Ledger.md`).
- Tell the player why something did less than asked. Do not tell the room what
  someone owns. Words follow `docs/PolishedWorld_Tone_Guide.md`.

## Tests

```bash
evennia test --settings settings.py tests.test_pour          # one module
evennia test --settings settings.py --testrunner server.test_runner.ForkTestRunner --parallel auto tests
python3 tools/mutate.py tools/mutants/<task>.toml --parallel 4
```

- `--settings settings.py` is required. See a new test fail before it passes.
- In a task: its own module, the modules that use what it changed, and every
  test that walks the source, such as `tests/test_names_census.py`.
- The whole suite runs once before a merge. The receipt is the lines `Ran N` and
  `OK`; an interrupted run proves nothing.
- **The whole suite and the mutants run in a git worktree, never in the tree the
  game runs from.** `mutate.py` writes its faults into the source files, and a
  run that is cut off leaves one there. A worktree also lacks the local line in
  `settings.py` that makes two treasury tests fail. Put it under
  `.claude/worktrees/`, which git ignores, and remove it afterwards.
- Do not run tests while Adam plays a protocol that reads the activity log.

## In the game

Every task that changes play ends with a protocol for Adam to type: the command,
the answer to expect, and what the step proves. Try each line on a server first.
A `py` line stands alone in a code block, without `;`. The traps are in
`docs/PolishedWorld_Testing_Reference.md` §1–§12.

## Git

- Documents go on `main`. Code goes on `feature/<name>`, created with
  `git switch -c feature/<name> --no-track origin/main` and merged by merge commit.
- One task, one commit. `git add` the files by name, never `-A`.
- `server/conf/settings.py` may hold a local line. Never commit it, stash it or
  restore the file.
- **Adam pushes, merges and tags,** in GitHub Desktop. Never push.
- No `Co-Authored-By` or session lines. The author is the clone's git identity.

## Documents

- Every document has a Rev and a date under its title. Raise both in each change,
  and say what changed.
- `docs/README.md` names every file under `docs/`. Its row changes when the
  document's status does.
- A dated note corrects an old claim; history is not rewritten.
- A task's *Shipped* line is written in the task's own session.

## Only on Adam's word

- Anything on the alpha server. Its rules are `docs/PolishedWorld_Alpha_Runbook.md`.
- The development database: no `flush`, no deleted objects, no `evennia stop`.
  Say when a `reload` is needed.
- A new dependency.
