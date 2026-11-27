<%*
// Run only via "Templater: Create new note from template". Insert/replace mode (run_mode 1/3) would move the open note.
if ([1, 3].includes(tp.config.run_mode)) {
  const msg = 'Use "Templater: Create new note from template" for this template; inserting it would move the open note.';
  new tp.obsidian.Notice(msg, 10000);
  throw new Error(msg);
}
const q = (s) => JSON.stringify(s ?? "");
const slug = await tp.user.pickProject(tp);
const id = await tp.user.nextId(tp, slug, "decisions");
const title = await tp.system.prompt(`${id}: decision title`, "", true);
await tp.file.move(`10-Projects/${slug}/decisions/${id}`);
tR += `---
type: decision
id: ${id}
title: ${q(title)}
project: "[[${slug}]]"
status: proposed
date: ${tp.date.now("YYYY-MM-DD")}
tags: [decision]
---
# ${id}: ${title}

## Context

## Options
1. 
2. 

## Decision

## Consequences
`;
-%>
