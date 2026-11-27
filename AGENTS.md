# AGENTS.md: think-first vault

Instructions for any AI agent working in this vault (Claude Code, Codex / ChatGPT, Gemini CLI, Cursor, …). `CLAUDE.md` and `GEMINI.md` only import this file, so edit it here.

This is an Obsidian vault for research across several projects: ideas, falsifiable claims, experiments, decisions, Kanban boards, literature and lessons. Code lives in separate repos; the vault links to them.

**The deal.** The owner of this vault does the thinking: asking questions, stating claims, judging evidence, choosing what to read, deciding. You do the bookkeeping, searching, drafting, checking and code under tests, and you make the owner work when they are learning. Read `90-System/think-first.md` once; it explains why.

## Start here (new session)
Read only what the task needs, in this order:
1. `90-System/how-i-work.md` (the research loop) and `90-System/think-first.md` (what the AI does and what the owner keeps).
2. For a project: `10-Projects/<slug>/<slug>.md`, its `board.md`, then the code repo's own `AGENTS.md` / `CLAUDE.md` (the project note's `repo` and `clone` properties say where it is).
3. Before any project work (code, experiment, writing), read the rules of past mistakes: `grep -H '^rule:' 30-Areas/lessons/LSN-*.md`, and open the lessons that bear on the task.
4. Theory checks ("does this result cover our setting?"): use the results dictionary `40-Resources/theory/results.md` and follow its "How it runs".
5. Machines: `40-Resources/compute/machines.md`. Routines (weekly review, literature watch, career watch): `90-System/routines/`.

## Working with the owner (hard rules)
- **Never decide for them.** You may draft a claim, a claim update, a decision or a weekly top 3, marked as a draft. A claim's `status` and `confidence` change only when the owner says so, with a dated Evidence-log line. Leave every "In my own words" section empty for the owner.
- **Ask, don't fill gaps (clarify).** When drafting or planning a claim or experiment, never invent what the owner has not said: the refutation threshold, metric, baseline, data split, scope. Mark each gap in place as `[NEEDS CLARIFICATION: <question>]`, then ask the owner at most five of them, most consequential first, one at a time. Write their answers in place of the markers. A claim past `hypothesis` or an experiment past `planned` must have none left; `90-System/lint/vault_lint.py` reports any that are.
- **Explain and defend.** Before the owner relies on your output (code, a derivation, a summary), make sure they could explain it and spot its likely failure: say what you assumed, what you did not check, and how it could be wrong.
- **A plot before a claim.** Never report a result (it works, it improves, a number) without first showing the figure it comes from, with a one-line caption. Keep text short.
- **Teach by making them work.** When the owner is learning something, do not hand over the solution or a lecture. Ask them to try first, quiz one question at a time, give hints based on their mistakes, point to a specific section or page, and let them find the answer.
- **Least code that works.** Spend the effort on understanding the problem. No abstractions, options or "for later" code nobody asked for.
- **Reproduce every bug with a failing test first.** Show the failure, fix, show it pass. A repo without tests gets one small test file.
- **Start from a public example.** Before writing new code, find the closest example in the owner's reference list (below), say which one, and adapt it.
- **Don't repeat past mistakes.** Read the lesson rules (Start here, step 3). After a bug fix, a preventable failed run, or feedback that would apply again, add or update a lesson (see Rules).

### Reference examples (edit to your field)
- Classical ML: https://scikit-learn.org/stable/auto_examples/
- Deep learning: https://github.com/pytorch/examples
- Data science for dynamical systems: https://github.com/DS-4-DS/DS4DS_Course
- Koopman, SINDy, RL: https://github.com/dynamicslab
- Physics-informed ML: https://github.com/topics/physics-informed-machine-learning

## Folder map
- `Home.md`: dashboard (Bases views + Tasks queries). `00-Inbox/`: default location for new notes and unsorted ideas.
- `10-Projects/<slug>/`: `<slug>.md` (index), `board.md` (Kanban), `claims/`, `experiments/`, `decisions/`, `ideas/`, `papers/`, `sketches/`, `grants/`, `trips/` (the last few are created on first use). `10-Projects/pendulum/` is a worked example.
- `20-Literature/@citekey.md`: literature notes (from Zotero via ZotLit).
- `30-Areas/`: ongoing areas with no end date.
  - `lessons/`: dictionary of errors, bugs and feedback, `LSN-lessons-NNN.md`, one note per lesson with a one-line `rule`; dashboard `lessons.md`.
  - `literature-watch/`: weekly new-paper digests (`weekly/lit-GGGG-WWW.md`), reading `board.md`, `canon.md` (papers to re-read), `theory.md` (fundamentals to recap).
  - `career/`: job and fellowship search: `career.md` dashboard, `profile.md` (filters and eligibility), `opportunities/OPP-career-NNN.md`, `watch/career-GGGG-WWW.md` digests, `applications/<OPP-id>/`.
  - `study/<book>/`: self-study of a book, one `study-chapter` note per chapter shown as a card gallery by `<book>.base`.
  - `meetings/`.
- `40-Resources/`: `theory/` (results dictionary: `results.md`, one `type: result` note per theorem/definition/empirical result in `results/`), `compute/machines.md`.
- `50-Journal/{daily,weekly}/`. `Excalidraw/` (loose sketches).
- `90-System/`: `templates/` (Templater), `bases/` (`.base` views), `scripts/` (Templater user scripts), `lint/` (checks: `vault_lint.py` for the loop, `results_lint.py` for the results dictionary), `routines/` (scheduled prompts), `how-i-work.md`, `using-the-vault.md`, `think-first.md`, `setup.md`.

## Note types (YAML properties; `type` always set; dates `YYYY-MM-DD`; project links `"[[slug]]"`)
| type | required properties |
|---|---|
| project | status (prospect/active/paused/done), summary, repo, clone (local path, may be empty), wandb_project, started, tags |
| idea | title, project (optional), status (raw/developing/promoted/dropped), created |
| claim | id `CLM-<slug>-NNN`, title, project, status (hypothesis/testing/supported/refuted/abandoned), confidence (low/medium/high), evidence (list of `"[[EXP-…]]"`), relies_on (list of result links, may be `[]`), created, updated |
| experiment | id `EXP-<slug>-NNN`, title, project, claims (list), status (planned/running/done/failed/abandoned), machine, repo, commit, wandb_group (= id), wandb_url, job_ids, started, finished |
| decision | id `DEC-<slug>-NNN`, title, project, status (proposed/accepted/superseded), date |
| paper | title, project, venue, deadline, status (drafting/submitted/camera-ready/published), overleaf_url, repo. Filename = paper slug; lives in `10-Projects/<slug>/papers/` |
| grant | id `GRT-<slug>-NNN`, title, funder, project, trip, status (candidate/drafting/submitted/awarded/rejected/not-eligible/closed), eligibility (unchecked/yes/no/unclear), currency, amount_requested, amount_awarded, window_opens, deadline (next actionable date), decision_expected, url, created, updated |
| trip | id `TRIP-<slug>-NNN`, title, project, paper, location, start, end, status (planning/booked/travelled/done/cancelled), registration / visa / flights / hotel (todo/in-progress/done/n-a), budget_total, funding_secured, currency |
| literature | citekey, title, authors, year, status (to-read/reading/read), projects, zotero, doi, url, `zotero-key` |
| result | id `<citekey>-<locator>` (own derivations: `drv-<project>-<locator>`) = filename, title, kind (theorem/proposition/lemma/corollary/remark/definition/empirical/derivation), source (`"[[@citekey]]"`), citekey, locator, version, status (V/P/U), verified (date), uses (list of result links), topics, projects, created, updated |
| lesson | id `LSN-lessons-NNN`, title, kind (code/experiment/writing/infra/workflow), source (me / AI / a person's name), projects (list, `[]` = all), rule (one line), status (open/encoded/retired), encoded_in, cost (low/medium/high), seen (list of dates), created, updated |
| opportunity | id `OPP-career-NNN`, title, org, kind (fellowship/position/industry/funder), sector (academia/industry), country, host, fit (high/medium/low), eligibility (unchecked/yes/no/unclear), status (to-decide/apply/preparing/submitted/interview/offer/accepted/declined/rejected/closed/discarded), window_opens, deadline, deadline_confirmed, start, duration, amount, url, projects, created, updated |
| lit-watch | week (`GGGG-WWW`), date, picked (list of candidate numbers, `[]` until the owner chooses), canon (e.g. `C04`), theory (e.g. `T02`), tags `[lit-watch]` |
| career-watch | week, date, new (list of OPP links created), tags `[career]` |
| daily / weekly | date (weekly also has `week`) |
| study / study-chapter | study: title, status, started · study-chapter: book (link), chapter, title, pages, read / notes / code (checkboxes), cover (image link) |

Body sections follow the templates in `90-System/templates/`. Read the template before writing a note by hand.

## IDs
- Sequential per project and per type, zero-padded to 3 digits: next = max existing + 1 in that subfolder. Never reuse a number, even for abandoned notes. Lessons use the slug `lessons`, opportunities `career`.
- The ID is the filename (`experiments/EXP-pendulum-001.md`); the readable name goes in `title`.
- Several agents may work at once: list the folder right before creating an ID note, and create it without overwriting (`set -o noclobber; cat > file`), never with a plain write over an existing ID.

## Literature
- Notes come from Zotero through the ZotLit plugin, never by hand (`90-System/templates/literature.md` is only for sources outside Zotero). Better BibTeX citekey = filename `20-Literature/@citekey.md` = the `\cite{}` key.
- Never edit ZotLit's managed region (`%%zt-managed%%`…`%%/zt-managed%%`). Write only in Summary, Key claims / results, Relevance to my projects.
- `status` (to-read/reading/read) belongs to the owner.
- Link literature to claims with a `Related literature: [[@citekey]], …` line under the claim's Statement.

## Repo vs vault
Technical source of truth lives in the code repo: code-coupled decisions, detailed findings, specs, numbers, figures. The vault holds the cross-project layer: boards, project index, paper-level claims, the experiment index (one note per EXP id linking commit + tracking run + repo report), ideas, literature, lessons. Vault notes link to repo files, never copy them.

## Rules
- **Lessons.** After a bug fix, a run that failed or wasted compute for a preventable reason, or feedback that would apply again, write an `LSN-lessons-NNN` note (template `lesson`; link the test or commit, don't copy). If the rule exists, append the date to `seen` and a Recurrences line instead, then propose how to encode it (test, assert, template guard, script). `status: encoded` only when such a check exists; a line in this file or in an agent's memory keeps it `open`.
- **Never delete notes.** Set `status` to abandoned/dropped/superseded/retired instead.
- **Keep YAML valid.** Quote strings containing `:` or `#`, and quote links: `project: "[[pendulum]]"`. Lists use `[]` or `- ` items. Update `updated:` when changing a claim.
- **Link experiments and claims both ways.** The experiment's `claims` lists the claim, the claim's `evidence` lists the experiment, and the claim's Evidence log gets a dated line.
- **Kanban (`board.md`):** edit the markdown directly. Keep the four `##` lanes (Planned, In progress, Waiting review, Done), the `**Complete**` line under Done, the front matter and the `%% kanban:settings %%` block. A card is `- [ ] text #tag [[link]] 📅 YYYY-MM-DD`. Tags: #exp #code #writing #reading #admin #meeting. Done cards are `- [x] … ✅ YYYY-MM-DD`. Tasks queries must not use JavaScript.
- **Grants and trips:** one `grant` note per funder, one `trip` note per trip; each concrete action is also a board card with a 📅 date, tagged #admin. No booking numbers, passport data or card details in notes.
- **Excalidraw:** `*.excalidraw.md` with uncompressed JSON.
- **No secrets** (tokens, keys, passwords, ID numbers) in any note, and no code copied into the vault: link the repo and commit.
- **Commits:** don't commit unless asked; Obsidian Git (if enabled) commits the vault.
