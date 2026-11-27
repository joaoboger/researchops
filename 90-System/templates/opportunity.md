<%*
// Run only via "Templater: Create new note from template". Insert/replace mode (run_mode 1/3) would move the open note.
if ([1, 3].includes(tp.config.run_mode)) {
  const msg = 'Use "Templater: Create new note from template" for this template; inserting it would move the open note.';
  new tp.obsidian.Notice(msg, 10000);
  throw new Error(msg);
}
const q = (s) => JSON.stringify(s ?? "");
const folder = "30-Areas/career/opportunities";
let max = 0;
for (const f of app.vault.getMarkdownFiles()) {
  if (f.parent?.path !== folder) continue;
  const m = f.basename.match(/^OPP-career-(\d+)$/);
  if (m) max = Math.max(max, parseInt(m[1], 10));
}
const id = `OPP-career-${String(max + 1).padStart(3, "0")}`;
const title = await tp.system.prompt(`${id}: short title (e.g. "ETH AI Center postdoc fellowship")`, "", true);
const org = await tp.system.prompt("Organisation / funder", "", true);
const kind = await tp.system.suggester(["fellowship", "position", "industry", "funder"], ["fellowship", "position", "industry", "funder"], false, "Kind");
const sector = kind === "industry" ? "industry" : "academia";
const country = await tp.system.prompt("Country (two-letter code, e.g. UK, DE, US)", "", false);
const url = await tp.system.prompt("Call / job URL", "", false);
const deadline = await tp.system.prompt("Next deadline (YYYY-MM-DD, blank if unknown)", "", false);
await tp.file.move(`${folder}/${id}`);
tR += `---
type: opportunity
id: ${id}
title: ${q(title)}
org: ${q(org)}
kind: ${kind}
sector: ${sector}
country: ${q(country)}
host: ""
fit: medium
eligibility: unchecked
status: to-decide
window_opens:
deadline: ${deadline}
deadline_confirmed: false
start:
duration: ""
amount: ""
url: ${q(url)}
projects: []
created: ${tp.date.now("YYYY-MM-DD")}
updated: ${tp.date.now("YYYY-MM-DD")}
tags: [career]
---
# ${id}: ${title}

## What it is
<!-- one paragraph: scheme or role, host, duration, money, what it pays for. Cite the call page. -->

## Fit
<!-- research fit (which of my research lines it uses), career value (own fellowship? independence? group), practicalities (city, salary, visa). fit: high | medium | low -->

## Eligibility
<!-- the rules that matter for me: nationality, mobility/residence rule, years since PhD, need for a host letter. eligibility: unchecked | yes | no | unclear -->

## Plan and checklist
- [ ] Confirm eligibility on the current call page
- [ ] 

## Documents
<!-- research proposal, CV, letters; drafts in 30-Areas/career/applications/${id}/ -->

## Log
- ${tp.date.now("YYYY-MM-DD")}: created.
`;
-%>
