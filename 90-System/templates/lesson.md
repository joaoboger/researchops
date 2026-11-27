<%*
// Run only via "Templater: Create new note from template". Insert/replace mode (run_mode 1/3) would move the open note.
if ([1, 3].includes(tp.config.run_mode)) {
  const msg = 'Use "Templater: Create new note from template" for this template; inserting it would move the open note.';
  new tp.obsidian.Notice(msg, 10000);
  throw new Error(msg);
}
const q = (s) => JSON.stringify(s ?? "");
const folder = "30-Areas/lessons";
let max = 0;
for (const f of app.vault.getMarkdownFiles()) {
  if (f.parent?.path !== folder) continue;
  const m = f.basename.match(/^LSN-lessons-(\d+)$/);
  if (m) max = Math.max(max, parseInt(m[1], 10));
}
const id = `LSN-lessons-${String(max + 1).padStart(3, "0")}`;
const title = await tp.system.prompt(`${id}: what went wrong, in a few words`, "", true);
const kinds = ["code", "experiment", "writing", "infra", "workflow"];
const kind = await tp.system.suggester(kinds, kinds, false, "Kind");
const source = await tp.system.prompt("Who surfaced it (me, AI, a supervisor's name, a reviewer, …)", "me", false);
const slug = await tp.user.pickProject(tp, true);
const rule = await tp.system.prompt("Rule: what to do next time, one line", "", true);
await tp.file.move(`${folder}/${id}`);
const today = tp.date.now("YYYY-MM-DD");
tR += `---
type: lesson
id: ${id}
title: ${q(title)}
kind: ${kind}
source: ${q(source)}
projects: ${slug ? `["[[${slug}]]"]` : "[]"}
rule: ${q(rule)}
status: open
encoded_in: ""
cost: medium
seen: [${today}]
created: ${today}
updated: ${today}
tags: [lesson]
---
# ${id}: ${title}

## What happened
<!-- Date, where (EXP, commit, meeting, email), what went wrong, what it cost. Link the repo's details; don't copy them. -->

## Root cause

## Prevention
<!-- What makes it hard to repeat: a test, an assert, a template guard, a script. When one exists, set status: encoded and encoded_in. A CLAUDE.md or memory line alone keeps it open. -->

## Recurrences
<!-- - YYYY-MM-DD [[EXP-…]]: why the prevention didn't catch it. Also add the date to seen. -->
`;
-%>
