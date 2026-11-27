---
type: dashboard
title: Literature watch
---
# Literature watch

Staying current without drowning, and without letting an AI read for you. Three streams:
1. **New releases.** Every Monday the routine [[literature-watch-routine|literature-watch]] searches the past week's papers in your areas, writes a digest in `weekly/` with **5 candidates**, and puts them on the [[30-Areas/literature-watch/board|board]] in *Pick 3*. You choose **3 to read**. The choice is the point: it is where your taste gets trained.
2. **Canon.** [[canon]] lists the seminal papers of each area. Each Monday one of them goes into *Canon re-read*, so foundations stay fresh.
3. **Theory recap.** [[theory]] lists fundamentals. Each Monday one topic gets a short recap and **three self-test questions with folded answers**: answer them before you open the answers (retrieval practice; see [[think-first]]).

## My areas and sources
<!-- The routine reads this section every run. Replace the examples with your own. -->
- **Areas:** e.g. machine learning for physical systems · dynamical systems · scientific computing
- **arXiv categories:** e.g. cs.LG, stat.ML, math.DS, physics.comp-ph
- **Keywords:** e.g. "neural operator", "dynamic mode decomposition", "physics-informed"
- **Journals:** e.g. JMLR, SIAM J. Appl. Dyn. Syst., Physical Review E
- **Ranking:** favour papers that cross two of my areas; at most 2 from one area; at least one widely discussed paper outside my projects.

## Monday routine (5 minutes)
1. Open the newest digest in `weekly/`. Read the five "why it matters" lines.
2. Pick 3: drag their cards from *Pick 3* to *Reading this week* and add `📅` the coming Sunday (or reply "pick 1, 3, 5" to the agent that ran the routine).
3. A pick worth keeping goes to Zotero and gets its `@citekey` note through ZotLit.
4. Theory recap: answer the three questions before opening the folded answers; fix gaps in *My notes*.
5. Tick the card when done (✅ date). Next Monday the routine moves unpicked candidates to *Backlog* and logs canon re-reads and recaps.

## This week
```tasks
not done
path includes 30-Areas/literature-watch/board
(heading includes Reading this week) OR (heading includes Canon re-read) OR (heading includes Theory recap)
group by heading
short mode
hide task count
```

## Waiting for my pick
```tasks
not done
path includes 30-Areas/literature-watch/board
heading includes Pick 3
short mode
hide task count
```

## Digests
```base
filters:
  and:
    - 'type == "lit-watch"'
views:
  - type: table
    name: Weekly digests
    order: [file.name, week, picked, canon, theory]
    sort:
      - property: week
        direction: DESC
```

## Rules
- A digest is never rewritten after its week; the next one is a new note (`weekly/lit-GGGG-WWW.md`, ISO week of the Monday).
- Candidates already proposed, or already in `20-Literature/`, are not proposed again.
- Papers that matter for a project go to Zotero → ZotLit, and to the claim's `Related literature:` line.
