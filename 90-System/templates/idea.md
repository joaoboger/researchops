<%*
// Run only via "Templater: Create new note from template". Insert/replace mode (run_mode 1/3) would move the open note.
if ([1, 3].includes(tp.config.run_mode)) {
  const msg = 'Use "Templater: Create new note from template" for this template; inserting it would move the open note.';
  new tp.obsidian.Notice(msg, 10000);
  throw new Error(msg);
}
const q = (s) => JSON.stringify(s ?? "");
const slug = await tp.user.pickProject(tp, true);
const title = await tp.system.prompt("Idea title", "", true);
const safe = title.replace(/[\\/:*?"<>|#^\[\]]/g, "-").trim();
await tp.file.move(slug ? `10-Projects/${slug}/ideas/${safe}` : `00-Inbox/${safe}`);
tR += `---
type: idea
title: ${q(title)}
project: ${slug ? `"[[${slug}]]"` : ""}
status: raw
created: ${tp.date.now("YYYY-MM-DD")}
tags: [idea]
---
# ${title}

`;
-%>
