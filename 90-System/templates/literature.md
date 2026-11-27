<%*
// Fallback only, for a source that is not in Zotero. Normal path: ZotLit "Open literature note quick switcher" (templates in 90-System/templates/zotlit/).
const q = (s) => JSON.stringify(s ?? "");
const citekey = await tp.system.prompt("Citekey (e.g. colbrook2024)", "", true);
const title = await tp.system.prompt("Title", "", false);
await tp.file.move(`20-Literature/@${citekey}`);
tR += `---
type: literature
citekey: ${citekey}
title: ${q(title)}
authors: []
year:
status: to-read
projects: []
tags: [literature]
---
# ${title || "@" + citekey}

## Summary

## Key claims / results

## Relevance to my projects
`;
-%>
