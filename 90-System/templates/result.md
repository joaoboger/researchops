<%*
// Run only via "Templater: Create new note from template". Insert/replace mode (run_mode 1/3) would move the open note.
if ([1, 3].includes(tp.config.run_mode)) {
  const msg = 'Use "Templater: Create new note from template" for this template; inserting it would move the open note.';
  new tp.obsidian.Notice(msg, 10000);
  throw new Error(msg);
}
const q = (s) => JSON.stringify(s ?? "");
const kinds = ["theorem", "proposition", "lemma", "corollary", "remark", "definition", "empirical", "derivation"];
const kind = await tp.system.suggester(kinds, kinds, true, "Kind");
const citekey = kind === "derivation"
  ? await tp.system.prompt("Project slug (derivations are ours)", "", true)
  : await tp.system.prompt("Citekey (Better BibTeX, e.g. korda2018convergence)", "", true);
const locator = await tp.system.prompt("Locator (Thm 2, Prop 3.1, eq. 12, Fig 4, p. 7)", "", true);
const title = await tp.system.prompt("What it says, in a few words", "", true);
const slug = locator.toLowerCase().replace(/[^a-z0-9]+/g, "").replace(/^theorem/, "thm");
const id = kind === "derivation" ? `drv-${citekey}-${slug}` : `${citekey}-${slug}`;
const folder = "40-Resources/theory/results";
if (app.vault.getAbstractFileByPath(`${folder}/${id}.md`)) throw new Error(`${id} exists already`);
await tp.file.move(`${folder}/${id}`);
const today = tp.date.now("YYYY-MM-DD");
tR += `---
type: result
id: ${id}
title: ${q(title)}
kind: ${kind}
source: ${kind === "derivation" ? '""' : `"[[@${citekey}]]"`}
citekey: ${kind === "derivation" ? '""' : citekey}
locator: ${q(locator)}
version: ""
status: U
verified: ""
uses: []
topics: []
projects: []
created: ${today}
updated: ${today}
tags: [result]
---
# ${title}

## Statement
<!-- Close paraphrase of the source, not a quote. Symbols as in the source; define each. -->

## Hypotheses
<!-- One per line, each checkable against our setting. Include the implicit ones (iid, invertible Gram…) and say where they are stated. -->
- 

## Conclusion

## What it does not say
<!-- Limits a reader could miss: topology (SOT vs norm), subsequences only, iterated limits, no rate… -->

## Verification log
<!-- - YYYY-MM-DD who (AI / subagent / me), what was read (arXiv vN LaTeX, journal PDF p. N): agrees / differs (how). status U → V only after two independent readings agree. -->
`;
-%>
