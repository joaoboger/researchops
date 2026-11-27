<%*
const q = (s) => JSON.stringify(s ?? "");
const project = await tp.user.pickProject(tp);
const slug = (await tp.system.prompt("Paper slug (kebab-case; = paper repo name)", "", true)).trim();
if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(slug)) throw new Error(`Invalid slug '${slug}'`);
const title = await tp.system.prompt("Working title", "", true);
const venue = await tp.system.prompt("Venue (e.g. Physica D)", "", false);
const deadline = await tp.system.prompt("Deadline (YYYY-MM-DD, blank if none)", "", false);
const overleaf = await tp.system.prompt("Overleaf URL", "", false);
const repo = await tp.system.prompt("Paper repo URL", `https://github.com/<you>/${slug}`, false);
await tp.file.move(`10-Projects/${project}/papers/${slug}`);
tR += `---
type: paper
title: ${q(title)}
project: "[[${project}]]"
venue: ${q(venue)}
deadline: ${deadline}
status: drafting
overleaf_url: ${q(overleaf)}
repo: ${q(repo)}
tags: [paper]
---
# ${title}

## Status
<!-- one line: where the draft stands, what blocks submission -->

## Sources of truth
- Prose: paper repo (Overleaf ↔ GitHub sync). Bib: Zotero auto-export. Figures/numbers: code repo \`make paper\`.

## Key claims
<!-- [[CLM-${project}-NNN]] the paper rests on -->

## Links
- Overleaf: ${overleaf || "—"}
- Repo: ${repo || "—"}
`;
-%>
