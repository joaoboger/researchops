<%*
// Run only via "Templater: Create new note from template". Insert/replace mode (run_mode 1/3) would move the open note.
if ([1, 3].includes(tp.config.run_mode)) {
  const msg = 'Use "Templater: Create new note from template" for this template; inserting it would move the open note.';
  new tp.obsidian.Notice(msg, 10000);
  throw new Error(msg);
}
const q = (s) => JSON.stringify(s ?? "");
const slug = await tp.user.pickProject(tp);
const id = await tp.user.nextId(tp, slug, "claims");
const statement = await tp.system.prompt(`${id}: falsifiable statement (one sentence)`, "", true);
const title = await tp.system.prompt(`${id}: short title`, statement.slice(0, 60), true);
const confidence = await tp.system.suggester(["low", "medium", "high"], ["low", "medium", "high"], true, "Confidence");
const today = tp.date.now("YYYY-MM-DD");
await tp.file.move(`10-Projects/${slug}/claims/${id}`);
tR += `---
type: claim
id: ${id}
title: ${q(title)}
project: "[[${slug}]]"
status: hypothesis
confidence: ${confidence}
evidence: []
relies_on: []
created: ${today}
updated: ${today}
tags: [claim]
---
# ${id}: ${title}

## Statement
${statement}

Related literature: <!-- [[@citekey]], [[@citekey]] -->
Relies on: <!-- results from [[results]] in the relies_on property, e.g. "[[korda2018convergence-thm2]]" -->

## Why it matters

## How to test
<!-- What result would refute it? Name the metric, threshold and split. Leave [NEEDS CLARIFICATION: …] where you don't know yet; the AI asks, it doesn't fill. -->

## Evidence log
<!-- - YYYY-MM-DD [[EXP-${slug}-NNN]]: result → effect on status/confidence -->
`;
-%>
