---
type: routine
title: Literature watch
---
# Literature watch

Find 5 new papers from the past week that match the owner's research, write them into a digest and onto the reading board, add one canon paper to re-read and one theory topic to recap, and ask the owner to choose 3. You find and summarise; the owner chooses and reads.

## Paths and rules
- Vault: this folder. Read `AGENTS.md` first, then `30-Areas/literature-watch/literature-watch.md` (the routine, and **My areas and sources**: the areas, categories, keywords, journals and ranking you search with), `canon.md` and `theory.md` (both rotation rules).
- Board: `30-Areas/literature-watch/board.md`, lanes `## Pick 3`, `## Reading this week`, `## Canon re-read`, `## Theory recap`, `## Backlog`, `## Done` (with `**Complete**` under Done). Keep the front matter, lane headings and `%% kanban:settings %%` block; edit only card lines.
- Digest: `30-Areas/literature-watch/weekly/lit-GGGG-WWW.md`, ISO week of this Monday (or the most recent Monday if late). If it exists, change nothing; report and stop.
- Only edit: the new digest, `board.md`, the *Last re-read* column and Change log of `canon.md`, the *Last recap* column and Change log of `theory.md`. Never create `20-Literature/` notes. Never commit.

## 1. Close last week
- Cards still in `## Pick 3`: move them to `## Backlog`, unchanged.
- Ticked cards in Reading this week, Canon re-read or Theory recap: move them to the top of `## Done` under `**Complete**`, each ending with `✅ YYYY-MM-DD` (today if missing).
- For each canon (`C##`) or theory (`T##`) card in Done ticked in the last 14 days: write its ✅ date into *Last re-read* / *Last recap* if that is older or empty.
- In last week's digest, if `picked: []` but its cards are now in Reading this week or Done, set `picked` (the only allowed edit to an old digest).

## 2. Know what is relevant now
Read "Goal" and "Current focus" of the active project notes (`10-Projects/*/<slug>.md`) and their boards' In progress lanes, so "why it matters" points at real work. Collect titles already proposed in earlier digests, on the board, or in `20-Literature/`: never propose them again.

## 3. Search the past 7 days
Use web search and page fetches over the sources in **My areas and sources**: arXiv recent listings of the categories, arXiv search sorted by date for the keywords, new journal issues. Report only papers you saw on a page with an arXiv ID or DOI you confirmed; never invent or guess an ID, author or title.

## 4. Choose 5
Rank by fit to the owner's current work, following the **Ranking** line. Prefer substance over hype.

## 5. Canon and theory picks
Apply the rotation rules in `canon.md` and `theory.md`.

## 6. Write the digest
Front matter (valid YAML):
```
---
type: lit-watch
week: GGGG-WWW
date: YYYY-MM-DD
picked: []
canon: C##
theory: T##
tags: [lit-watch]
---
```
Body: `# Literature watch GGGG-WWW`, then `> Drafted by the AI on <today>. Pick 3 and move their cards to Reading this week.`
- `## Candidates`, numbered 1–5. Each: `### N. <Title>`, a line `Authors (first 3, et al.) · arXiv ID or venue + DOI · released YYYY-MM-DD · <link>`, `Areas: …`, `**What:**` two sentences in your own words (no copied abstract), `**Why it matters for me:**` one or two sentences naming the project or note it bears on, `**Effort:**` skim (≤30 min) / read (1–2 h) / study (half day).
- `## Canon re-read`: `C## — <reference>`, "Why now:" one sentence tied to current work, and what to re-read (for a book, the chapter).
- `## Theory recap`: `T## — <topic>` and its source. First `Self-test:` three numbered questions (a definition, a derivation or proof idea, an application to the owner's work), with the answers in a folded callout `> [!note]- Answers`. Then the recap, 6–10 bullets: key definitions and main results stated precisely (LaTeX `$…$`) with their hypotheses, one bullet tying it to a project, one naming the exact section of the source. Standard textbook material only; leave out any statement you are unsure of.
- `## Also seen`: up to 5 one-line runners-up with links.
- `## My notes`: empty.

## 7. Add the cards
- `## Pick 3`: `- [ ] N. <Short title> (<First author> et al., <ID>) #reading [[lit-GGGG-WWW]]`, no date.
- `## Theory recap`: `- [ ] T## <Topic> #reading [[theory]] 📅 <Sunday of this week>`
- `## Canon re-read`: `- [ ] C## <Short reference> #reading [[canon]] 📅 <Sunday of this week>`

## 8. Reply
List the 5 candidates (number, title, one-line why), the canon pick and the theory topic, and ask the owner to choose 3. If they reply with picks: move those cards to `## Reading this week` with ` 📅 <Sunday>`, set `picked`, and leave the others in Pick 3.
